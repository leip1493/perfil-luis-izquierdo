#!/usr/bin/env python3
"""Sintetiza la música ambiental y los SFX del video, sin archivos externos.

Uso:
    python3 scripts/build-music-sfx.py

Genera en assets/:
    music-bed.wav    colchón ambiental minimalista (muy por debajo de la voz)
    sfx-whoosh-1.wav, sfx-whoosh-2.wav
    sfx-tick.wav, sfx-pop.wav
    sfx-riser.wav, sfx-impact.wav

La música se mide con ffmpeg/ebur128 y se ajusta a -43 LUFS (27 dB por debajo
de la voz a -16 LUFS). Los SFX quedan con pico alrededor de -9 dBFS para que
entren suaves con data-volume bajo.
"""

from __future__ import annotations

import array
import json
import math
import random
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
TIMING = ASSETS / "voice-timing.json"

MUSIC_SR = 24000
SFX_SR = 48000
MUSIC_TARGET_LUFS = -43.0
SFX_PEAK = 0.355  # ≈ -9 dBFS


def clamp(x: float) -> float:
    return -1.0 if x < -1.0 else 1.0 if x > 1.0 else x


def write_wav(path: Path, samples: array.array, sr: int) -> None:
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(samples.tobytes())


def read_wav(path: Path) -> tuple[array.array, int]:
    with wave.open(str(path), "rb") as w:
        a = array.array("h")
        a.frombytes(w.readframes(w.getnframes()))
        return a, w.getframerate()


def measure_lufs(path: Path) -> float:
    proc = subprocess.run([
        "ffmpeg", "-hide_banner", "-i", str(path),
        "-af", "ebur128", "-f", "null", "-",
    ], capture_output=True, text=True)
    matches = re.findall(r"I:\s*(-?[\d.]+)\s*LUFS", proc.stderr)
    if matches:
        return float(matches[-1])
    raise SystemExit(f"no se pudo medir la sonoridad de {path.name}")


def apply_gain(src: Path, dest: Path, gain_db: float) -> None:
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(src),
        "-af", f"volume={gain_db:.2f}dB",
        "-ar", str(MUSIC_SR), "-ac", "1", "-c:a", "pcm_s16le", str(dest),
    ], check=True)


def normalize_peak(samples: array.array, peak: float) -> array.array:
    m = max(1, max(abs(x) for x in samples))
    scale = (peak * 32767.0) / m
    return array.array("h", (int(clamp(x * scale / 32767.0) * 32767) for x in samples))


def music(duration: float) -> array.array:
    """Pad lento en La menor → Fa → Do → Sol, con aire y trémolo lento."""
    sr = MUSIC_SR
    n = int(duration * sr)
    out = array.array("h", [0]) * n
    chords = [
        (110.00, 164.81, 220.00),   # A2 · E3 · A3
        (87.31, 130.81, 174.61),    # F2 · C3 · F3
        (130.81, 196.00, 261.63),   # C3 · G3 · C4
        (98.00, 146.83, 196.00),    # G2 · D3 · G3
    ]
    chord_len = duration / 4.0
    rng = random.Random(20261201)
    # Ruido de aire filtrado (one-pole) para dar textura, no para sonar.
    air = 0.0
    for i in range(n):
        t = i / sr
        # Índice de acorde y posición dentro del acorde.
        idx = min(3, int(t / chord_len))
        local = t - idx * chord_len
        # Crossfade de 2.5 s entre acordes.
        fade = 1.0
        if idx > 0:
            fade = min(1.0, local / 2.5)
        vals = []
        for k, f in enumerate(chords[idx]):
            det = 1.0 + (0.0012 if k == 2 else -0.0009)
            # Trémolo independiente y muy lento por parcial.
            trem = 0.72 + 0.28 * math.sin(2 * math.pi * (0.045 + 0.013 * k) * t + k)
            vals.append(math.sin(2 * math.pi * f * det * t) * trem / (k + 1.6))
        # Acorde anterior durante el crossfade.
        if idx > 0 and fade < 1.0:
            prev = idx - 1
            prev_vals = []
            for k, f in enumerate(chords[prev]):
                det = 1.0 + (0.0012 if k == 2 else -0.0009)
                trem = 0.72 + 0.28 * math.sin(2 * math.pi * (0.045 + 0.013 * k) * t + k)
                prev_vals.append(math.sin(2 * math.pi * f * det * t) * trem / (k + 1.6))
            vals = [fade * v + (1 - fade) * p for v, p in zip(vals, prev_vals)]
        # Aire: ruido blanco suavizado.
        air = 0.995 * air + 0.005 * (rng.random() * 2 - 1)
        s = 0.024 * sum(vals) + 0.012 * air
        # Fades de entrada/salida.
        env = 1.0
        if t < 2.5:
            env = t / 2.5
        if t > duration - 4.0:
            env = min(env, max(0.0, (duration - t) / 4.0))
        out[i] = int(clamp(s * env) * 32767)
    return out


def whoosh(duration: float, reverse: bool = False) -> array.array:
    sr = SFX_SR
    n = int(duration * sr)
    rng = random.Random(7 if reverse else 3)
    out = array.array("h", [0]) * n
    low = 0.0
    for i in range(n):
        t = i / sr
        p = 1.0 - t / duration if reverse else t / duration
        # Corte de ruido que sube y baja: un whoosh suave, sin silbido.
        cutoff = 0.02 + 0.10 * math.sin(math.pi * p)
        low = (1 - cutoff) * low + cutoff * (rng.random() * 2 - 1)
        env = math.sin(math.pi * p) ** 2
        out[i] = int(clamp(low * env * 2.6) * 32767)
    return normalize_peak(out, SFX_PEAK)


def tick(duration: float = 0.055) -> array.array:
    sr = SFX_SR
    n = int(duration * sr)
    out = array.array("h", [0]) * n
    for i in range(n):
        t = i / sr
        env = math.exp(-t * 90)
        s = math.sin(2 * math.pi * 1350 * t) * env
        out[i] = int(clamp(s * 0.6) * 32767)
    return normalize_peak(out, SFX_PEAK * 0.7)


def pop(duration: float = 0.16) -> array.array:
    sr = SFX_SR
    n = int(duration * sr)
    out = array.array("h", [0]) * n
    phase = 0.0
    for i in range(n):
        t = i / sr
        f = 430 * math.exp(-t * 8) + 165
        phase += 2 * math.pi * f / sr
        env = math.exp(-t * 26)
        s = math.sin(phase) * env
        out[i] = int(clamp(s * 0.55) * 32767)
    return normalize_peak(out, SFX_PEAK * 0.8)


def riser(duration: float = 1.25) -> array.array:
    sr = SFX_SR
    n = int(duration * sr)
    rng = random.Random(11)
    out = array.array("h", [0]) * n
    low = 0.0
    phase = 0.0
    for i in range(n):
        t = i / sr
        p = t / duration
        cutoff = 0.01 + 0.09 * p
        low = (1 - cutoff) * low + cutoff * (rng.random() * 2 - 1)
        f = 180 + 520 * p * p
        phase += 2 * math.pi * f / sr
        env = (p ** 2.2) * (1.0 - max(0.0, (p - 0.96) / 0.04))
        s = 0.55 * math.sin(phase) + 1.2 * low
        out[i] = int(clamp(s * env * 0.55) * 32767)
    return normalize_peak(out, SFX_PEAK)


def impact(duration: float = 0.55) -> array.array:
    sr = SFX_SR
    n = int(duration * sr)
    rng = random.Random(13)
    out = array.array("h", [0]) * n
    for i in range(n):
        t = i / sr
        env = math.exp(-t * 9)
        s = math.sin(2 * math.pi * 72 * t) * env
        s += (rng.random() * 2 - 1) * math.exp(-t * 55) * 0.25
        out[i] = int(clamp(s * 0.65) * 32767)
    return normalize_peak(out, SFX_PEAK)


def main() -> None:
    if shutil.which("ffmpeg") is None:
        raise SystemExit("ffmpeg no está instalado")
    if not TIMING.exists():
        raise SystemExit("falta assets/voice-timing.json; corre build-voiceover.py primero")

    timing = json.loads(TIMING.read_text(encoding="utf-8"))
    duration = float(timing["total"])
    print(f"música: {duration:.2f} s")

    raw_music = ASSETS / "music-bed-raw.wav"
    write_wav(raw_music, music(duration), MUSIC_SR)
    measured = measure_lufs(raw_music)
    gain = MUSIC_TARGET_LUFS - measured
    final_music = ASSETS / "music-bed.wav"
    apply_gain(raw_music, final_music, gain)
    raw_music.unlink()
    # Fade-out limpio de los últimos 1.8 s (acompaña el cierre de la escena 6).
    fade = 1.8
    faded = ASSETS / "music-bed-faded.wav"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(final_music),
        "-af", f"afade=t=out:st={max(0.0, duration - fade):.3f}:d={fade}",
        "-ar", str(MUSIC_SR), "-ac", "1", "-c:a", "pcm_s16le", str(faded),
    ], check=True)
    faded.replace(final_music)
    print(f"  {measured:.1f} LUFS → {MUSIC_TARGET_LUFS:.1f} LUFS ({gain:+.1f} dB) · fade-out {fade:.1f} s")

    sfx = {
        "sfx-whoosh-1.wav": whoosh(0.55, reverse=False),
        "sfx-whoosh-2.wav": whoosh(0.65, reverse=True),
        "sfx-tick.wav": tick(),
        "sfx-pop.wav": pop(),
        "sfx-riser.wav": riser(),
        "sfx-impact.wav": impact(),
    }
    for name, samples in sfx.items():
        write_wav(ASSETS / name, samples, SFX_SR)
        print(f"  {name}: {len(samples)/SFX_SR:.2f} s")


if __name__ == "__main__":
    main()
