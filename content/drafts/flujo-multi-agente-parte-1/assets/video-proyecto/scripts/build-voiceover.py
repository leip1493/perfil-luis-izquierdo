#!/usr/bin/env python3
"""Construye la pista de voz limpia de la Parte 1 y fija el timing de las escenas.

Uso:
    python3 scripts/build-voiceover.py

Qué hace:
1. Convierte la toma definitiva `../recordings/raw-audio-parte-1-v4.aifc` a WAV
   48 kHz mono y la inspecciona con `ffmpeg silencedetect` (-32 dB, 0.25 s).
2. Separa los 6 bloques del guion por sus pausas (> 1.00 s). La toma v4 arranca
   en frío: no hay saludo que recortar.
3. Dentro de cada bloque conserva las pausas naturales y recorta solo las
   internas mayores a 0.65 s, reemplazándolas por 0.40 s.
4. Encadena los 6 bloques con 0.65 s y deja 2.20 s de cola. Conserva la
   despedida final ("Realmente agradecido… nos leemos").
5. Normaliza la pista completa con pasa-altos a 70 Hz y loudnorm de dos pasadas
   a -16 LUFS / -1.5 dBTP, y exporta:
        assets/vo-full.wav        pista continua limpia
        assets/vo-01.wav …        un clip por escena
        assets/voice-timing.json  tiempos exactos de escenas y habla
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SRC = ROOT.parent / "recordings" / "raw-audio-parte-1-v4.aifc"
WORK = ROOT / ".audio-work"

SR = 48000
CHANNELS = 1
SAMPLE_WIDTH = 2  # pcm_s16le

SILENCE_NOISE = "-32dB"
SILENCE_MIN = 0.25
SCENE_GAP_MIN = 1.00       # pausa que separa dos bloques del guion en la v4
MAX_INTERNAL_PAUSE = 0.65  # pausas internas más largas se recortan
SHORT_PAUSE = 0.40         # pausa que se deja en su lugar
INTER_SCENE_GAP = 0.65     # respiro entre bloques en el montaje
LEAD = 0.15
TAIL = 2.20

# La v4 conserva la despedida final; el guion termina en "…nos leemos." (~111.12 s).
SCRIPT_END = 111.20

TARGET_I = -16.0
TARGET_TP = -1.5
TARGET_LRA = 11.0


def run(cmd: list[str], capture: bool = True) -> subprocess.CompletedProcess:
    proc = subprocess.run(cmd, capture_output=capture, text=True)
    if proc.returncode != 0:
        if proc.stderr:
            sys.stderr.write(proc.stderr[-4000:])
        raise SystemExit(f"falló: {' '.join(cmd[:6])}…")
    return proc


def detect_silences(wav: Path) -> list[tuple[float, float | None]]:
    proc = run([
        "ffmpeg", "-hide_banner", "-i", str(wav),
        "-af", f"silencedetect=noise={SILENCE_NOISE}:d={SILENCE_MIN}",
        "-f", "null", "-",
    ])
    starts: list[float] = []
    ends: list[float | None] = []
    for line in proc.stderr.splitlines():
        m = re.search(r"silence_start:\s*(-?[\d.]+)", line)
        if m:
            starts.append(float(m.group(1)))
            continue
        m = re.search(r"silence_end:\s*(-?[\d.]+)", line)
        if m:
            ends.append(float(m.group(1)))
    while len(ends) < len(starts):
        ends.append(None)
    return list(zip(starts, ends))


def speech_intervals(silences: list[tuple[float, float | None]], total: float):
    intervals: list[tuple[float, float]] = []
    prev = 0.0
    for s, e in silences:
        if s > prev + 1e-4:
            intervals.append((prev, s))
        prev = total if e is None else e
    if prev < total - 1e-4:
        intervals.append((prev, total))
    return intervals


def silence_duration(pair: tuple[float, float | None], total: float) -> float:
    s, e = pair
    return (total if e is None else e) - s


def write_wav(path: Path, frames: bytes, sr: int = SR) -> None:
    with wave.open(str(path), "wb") as w:
        w.setnchannels(CHANNELS)
        w.setsampwidth(SAMPLE_WIDTH)
        w.setframerate(sr)
        w.writeframes(frames)


def read_pcm(wav: Path) -> bytes:
    with wave.open(str(wav), "rb") as w:
        if w.getnchannels() != CHANNELS or w.getsampwidth() != SAMPLE_WIDTH:
            raise SystemExit(f"{wav.name}: se esperaba mono s16le")
        return w.readframes(w.getnframes())


def pcm_slice(raw: bytes, start: float, end: float) -> bytes:
    a = max(0, int(round(start * SR)))
    b = max(a, int(round(end * SR)))
    return raw[a * SAMPLE_WIDTH:b * SAMPLE_WIDTH]


def silence_pcm(seconds: float) -> bytes:
    return b"\x00\x00" * int(round(seconds * SR))


def parse_loudnorm(stderr: str) -> dict:
    blocks = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", stderr, re.S)
    if not blocks:
        raise SystemExit("loudnorm no devolvió mediciones")
    return json.loads(blocks[-1])


def merge_chunks(intervals: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Une tramos de habla separados por pausas naturales (<= MAX_INTERNAL_PAUSE)."""
    chunks: list[tuple[float, float]] = []
    for a, b in intervals:
        if chunks and a - chunks[-1][1] <= MAX_INTERNAL_PAUSE:
            chunks[-1] = (chunks[-1][0], b)
        else:
            chunks.append((a, b))
    return chunks


def main() -> None:
    if shutil.which("ffmpeg") is None:
        raise SystemExit("ffmpeg no está instalado")
    if not SRC.exists():
        raise SystemExit(f"no existe la toma bruta: {SRC}")

    ASSETS.mkdir(exist_ok=True)
    WORK.mkdir(exist_ok=True)
    work_wav = WORK / "raw-48k.wav"
    run([
        "ffmpeg", "-y", "-v", "error", "-i", str(SRC),
        "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", str(work_wav),
    ])

    with wave.open(str(work_wav), "rb") as w:
        total = w.getnframes() / w.getframerate()
    raw = read_pcm(work_wav)

    silences = detect_silences(work_wav)
    if not silences:
        raise SystemExit("silencedetect no encontró pausas; revisa el audio")

    intervals = speech_intervals(silences, total)
    if not intervals:
        raise SystemExit("no se encontró habla en la toma")
    start = intervals[0][0]

    # Pausas que separan los bloques del guion.
    boundaries = [
        p for p in silences
        if silence_duration(p, total) >= SCENE_GAP_MIN
        and p[0] > start + 0.2
        and p[0] < SCRIPT_END
        and (p[1] is None or p[1] < SCRIPT_END)
    ]
    if len(boundaries) != 5:
        raise SystemExit(
            f"se esperaban 5 pausas de escena, se encontraron {len(boundaries)}: {boundaries}"
        )

    block_bounds: list[tuple[float, float]] = []
    prev_end = start
    for s, e in boundaries:
        block_bounds.append((prev_end, s))
        prev_end = e if e is not None else total
    block_bounds.append((prev_end, SCRIPT_END))

    scenes = []
    for i, (a, b) in enumerate(block_bounds, start=1):
        runs = [(max(a, x), min(b, y)) for x, y in intervals if y > a + 1e-4 and x < b - 1e-4]
        runs = [(x, y) for x, y in runs if y - x > 0.02]
        if not runs:
            raise SystemExit(f"escena {i}: no se encontró habla")

        chunks = merge_chunks(runs)
        raw_start, raw_end = chunks[0][0], chunks[-1][1]
        duration = round(sum(y - x for x, y in chunks) + SHORT_PAUSE * (len(chunks) - 1), 3)

        # Tramos de habla en coordenadas de la escena ya recortada.
        speech_runs = []
        cursor = 0.0
        for x, y in chunks:
            speech_runs.append([round(cursor, 3), round(cursor + (y - x), 3)])
            cursor += (y - x) + SHORT_PAUSE

        scenes.append({
            "id": f"s{i}",
            "index": i,
            "raw_start": round(raw_start, 3),
            "raw_end": round(raw_end, 3),
            "duration": duration,
            "chunks": [[round(x, 3), round(y, 3)] for x, y in chunks],
            "speech_runs": speech_runs,
        })

    # Ensambla: lead + escena 1 + gap + escena 2 + … + cola.
    pieces = [silence_pcm(LEAD)]
    cursor = LEAD
    for i, sc in enumerate(scenes):
        sc["start"] = round(cursor, 3)
        for j, (x, y) in enumerate(sc["chunks"]):
            pieces.append(pcm_slice(raw, x, y))
            if j < len(sc["chunks"]) - 1:
                pieces.append(silence_pcm(SHORT_PAUSE))
        cursor += sc["duration"]
        if i < len(scenes) - 1:
            pieces.append(silence_pcm(INTER_SCENE_GAP))
            cursor += INTER_SCENE_GAP
    pieces.append(silence_pcm(TAIL))
    cursor += TAIL
    total_clean = round(cursor, 3)

    assembled = WORK / "voice-assembled.wav"
    write_wav(assembled, b"".join(pieces))

    # loudnorm de dos pasadas.
    measure = run([
        "ffmpeg", "-hide_banner", "-i", str(assembled),
        "-af", f"highpass=f=70,loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA={TARGET_LRA}:print_format=json",
        "-f", "null", "-",
    ])
    stats = parse_loudnorm(measure.stderr)
    filt = (
        "highpass=f=70,"
        f"loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA={TARGET_LRA}:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true,"
        "alimiter=limit=0.841:level=false"
    )
    full = ASSETS / "vo-full.wav"
    run([
        "ffmpeg", "-y", "-v", "error", "-i", str(assembled),
        "-af", filt, "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", str(full),
    ])

    # Un clip por escena, cortado de la pista ya normalizada.
    for sc in scenes:
        dest = ASSETS / f"vo-{sc['index']:02d}.wav"
        run([
            "ffmpeg", "-y", "-v", "error",
            "-ss", f"{sc['start']:.3f}", "-t", f"{sc['duration']:.3f}",
            "-i", str(full), "-c:a", "pcm_s16le", str(dest),
        ])

    timing = {
        "source": str(SRC.name),
        "total": total_clean,
        "lead": LEAD,
        "tail": TAIL,
        "inter_scene_gap": INTER_SCENE_GAP,
        "short_pause": SHORT_PAUSE,
        "max_internal_pause": MAX_INTERNAL_PAUSE,
        "loudness": {
            "target_i": TARGET_I,
            "target_tp": TARGET_TP,
            "measured_input_i": stats.get("input_i"),
            "measured_input_tp": stats.get("input_tp"),
            "measured_input_lra": stats.get("input_lra"),
        },
        "scenes": scenes,
    }
    timing_path = ASSETS / "voice-timing.json"
    timing_path.write_text(
        json.dumps(timing, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    print(f"voz bruta: {total:.2f} s → montaje limpio: {total_clean:.2f} s")
    print(f"primer habla: {start:.2f} s · guion hasta {SCRIPT_END:.2f} s")
    for sc in scenes:
        cuts = len(sc["chunks"]) - 1
        print(
            f"  {sc['id']}: {sc['start']:6.2f} s  +{sc['duration']:5.2f} s  "
            f"(bruto {sc['raw_start']:.2f}–{sc['raw_end']:.2f}, {cuts} pausa(s) recortada(s))"
        )
    print(f"loudnorm: {stats['input_i']} LUFS de entrada → {TARGET_I} LUFS")
    print(f"escrito: {full.relative_to(ROOT)}, vo-01..vo-06.wav, {timing_path.name}")


if __name__ == "__main__":
    main()
