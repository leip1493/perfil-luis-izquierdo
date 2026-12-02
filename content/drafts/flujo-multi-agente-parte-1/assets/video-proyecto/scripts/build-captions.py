#!/usr/bin/env python3
"""Genera subtítulos progresivos palabra por palabra desde la pista ya montada.

Uso:
    python3 scripts/build-captions.py

Corre `whisper-cli` sobre `assets/vo-full.wav` (no sobre la toma bruta) con
`-oj -sow -ml 1`, así que cada palabra trae su propio inicio y fin en la línea
de tiempo final. Los subtítulos revelan cada palabra en el instante exacto en
que se pronuncia: la frase completa se ve tenue y las palabras se encienden.

Escribe:
    assets/transcript.json        palabras con tiempos (salida de whisper)
    compositions/captions-NN.html una sub-composición por grupo (máx. 3 cues)
    assets/captions-timing.json   tiempos finales de cada cue
    ../video-flujo-multi-agente-parte-1.srt
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
OUT_COMP = ROOT / "compositions"
VO_FULL = ASSETS / "vo-full.wav"
TRANSCRIPT = ASSETS / "transcript.json"
TIMING = ASSETS / "voice-timing.json"
SRT_OUT = ROOT.parent / "video-flujo-multi-agente-parte-1.srt"
WORK = ROOT / ".audio-work"

WHISPER_MODEL = Path.home() / "models" / "ggml-large-v3-turbo.bin"
MAX_CUES_PER_COMP = 3
MAX_WORDS = 6
MAX_CHARS = 36
MIN_WORDS = 2
PAUSE_BREAK = 0.30
MIN_CUE = 0.55
LEAD = 0.06
HOLD = 0.10
OVERLAP_GUARD = 0.01

# Muletillas que no aportan a la lectura. Al quitar palabras no se desfasa nada:
# cada palabra conserva su tiempo absoluto.
DROP_SEQUENCES = [
    ["que", "es", "que,", "bueno,"],
    ["y,", "bueno,", "nada,"],
]
DROP_WORDS: set[str] = set()

# Correcciones sobre lo que oye whisper (sin cambiar el orden ni el instante).
REWRITES = {
    "cloudcode": ["Claude", "Code"],
    "cloud": ["Claude"],
    "antropic": ["Anthropic"],
    "neón": ["Neon"],
    "caída-precio": ["calidad-precio"],
    "juni": ["Junie"],
    "herder": ["Herdr"],
    "flux": ["flujo"],
    "enviarle": ["envidiarle"],
    "cera": ["cero"],
    "renie": ["reinicio"],
    "tienen": ["tiene"],
    "opencodego": ["OpenCode", "Go"],
    "multiagente": ["multi-agente"],
    "parte": ["Parte"],
}

HI_WORDS = {
    "claude", "code", "anthropic", "opus", "antigravity", "neon", "cli",
    "google", "ai", "pro", "opencode", "go", "junie", "jetbrains", "herdr",
    "mcp", "cerebro", "manos", "desacoplado", "multi-agente",
    "calidad-precio", "cero", "retención", "cuota", "semanal", "parte", "2",
}

PUNCT_END = (".", "!", "?")
PUNCT_SOFT = (",", ";", ":")
STOPWORDS = {
    "de", "del", "el", "la", "los", "las", "un", "una", "unos", "unas",
    "y", "o", "a", "en", "por", "con", "sin", "que", "mi", "su", "se",
    "te", "me", "al", "es", "son", "no", "más", "para",
    # no cortar marcas ni "Parte 2" / "OpenCode Go"
    "parte", "google", "ai", "opencode",
}


def run(cmd: list[str], capture: bool = True) -> subprocess.CompletedProcess:
    proc = subprocess.run(cmd, capture_output=capture, text=True)
    if proc.returncode != 0:
        if proc.stderr:
            sys.stderr.write(proc.stderr[-4000:])
        raise SystemExit(f"falló: {' '.join(cmd[:5])}…")
    return proc


def ts(value: str) -> float:
    h, m, rest = value.split(":")
    s, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


def fmt_srt(t: float) -> str:
    ms = int(round(t * 1000))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def core(text: str) -> str:
    return re.sub(r"[^\wÁÉÍÓÚÜÑáéíóúüñ-]", "", text).lower()


def trailing(text: str) -> str:
    m = re.search(r"[.,;:!?…]+$", text)
    return m.group(0) if m else ""


def transcribe() -> list[dict]:
    if shutil.which("whisper-cli") is None:
        raise SystemExit("whisper-cli no está instalado")
    if not WHISPER_MODEL.exists():
        raise SystemExit(f"no existe el modelo: {WHISPER_MODEL}")
    WORK.mkdir(exist_ok=True)
    src = WORK / "vo-full-16k.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(VO_FULL),
         "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", str(src)])
    out = WORK / "vo-full-words"
    run(["whisper-cli", "-m", str(WHISPER_MODEL), "-l", "es", "-f", str(src),
         "-oj", "-sow", "-ml", "1", "-of", str(out)])
    raw = json.loads(Path(f"{out}.json").read_text(encoding="utf-8"))
    words = []
    for seg in raw["transcription"]:
        text = seg["text"].strip()
        if not text or not re.search(r"[0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ]", text):
            continue
        words.append({
            "text": text,
            "start": round(ts(seg["timestamps"]["from"]), 3),
            "end": round(ts(seg["timestamps"]["to"]), 3),
        })
    TRANSCRIPT.write_text(
        json.dumps({"source": VO_FULL.name, "words": words}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return words


def drop_fillers(words: list[dict]) -> list[dict]:
    texts = [w["text"].lower() for w in words]
    drop = [False] * len(words)
    for seq in DROP_SEQUENCES:
        n = len(seq)
        for i in range(len(texts) - n + 1):
            if texts[i:i + n] == seq:
                for j in range(i, i + n):
                    drop[j] = True
    out = []
    for w, d in zip(words, drop):
        if d or core(w["text"]) in DROP_WORDS:
            continue
        out.append(w)
    return out


def merge_open_code(words: list[dict]) -> list[dict]:
    """Whisper parte "OpenCode" en dos tokens; se vuelven a unir."""
    out = []
    i = 0
    while i < len(words):
        if (
            i + 1 < len(words)
            and core(words[i]["text"]) == "open"
            and core(words[i + 1]["text"]) == "code"
        ):
            nxt = words[i + 1]
            out.append({
                "text": "OpenCode" + trailing(nxt["text"]),
                "start": words[i]["start"],
                "end": nxt["end"],
            })
            i += 2
            continue
        out.append(words[i])
        i += 1
    return out


def fix_phrases(words: list[dict]) -> list[dict]:
    """Correcciones de frase que dependen del contexto (no solo de la palabra)."""
    for i, w in enumerate(words):
        c = core(w["text"])
        nxt = core(words[i + 1]["text"]) if i + 1 < len(words) else ""
        nxt2 = core(words[i + 2]["text"]) if i + 2 < len(words) else ""
        if c == "sistema" and nxt == "de" and nxt2 == "anthropic":
            w["text"] = "ecosistema"
        elif c == "inmediato" and nxt == "y":
            w["text"] = "inmediato."
            words[i + 1]["text"] = "Y"
        elif c == "opencode" and nxt == "modelos" and not w["text"].endswith(":"):
            w["text"] = "OpenCode:"
        elif c == "básicamente" and not trailing(w["text"]):
            w["text"] = "Básicamente,"
    return words


def rewrite(words: list[dict]) -> list[dict]:
    out = []
    for w in words:
        key = core(w["text"])
        punct = trailing(w["text"])
        replacement = REWRITES.get(key)
        if not replacement:
            out.append(w)
            continue
        span = max(0.06, w["end"] - w["start"])
        weights = [len(part) for part in replacement]
        total = sum(weights)
        cursor = w["start"]
        for i, part in enumerate(replacement):
            dur = span * weights[i] / total
            out.append({
                "text": part + (punct if i == len(replacement) - 1 else ""),
                "start": round(cursor, 3),
                "end": round(cursor + dur, 3),
            })
            cursor += dur
    return out


def snapped(words: list[dict], timing: dict) -> list[dict]:
    """Ajusta palabras que whisper coloca dentro de un silencio al inicio real."""
    speech = []
    for scene in timing["scenes"]:
        base = float(scene["start"])
        for a, b in scene["speech_runs"]:
            speech.append((base + float(a), base + float(b)))
    speech.sort()
    out = []
    for w in words:
        start, end = float(w["start"]), float(w["end"])
        inside = any(a - 0.02 <= start <= b + 0.02 for a, b in speech)
        if not inside:
            nxt = next((a for a, _ in speech if a > start), None)
            if nxt is not None:
                start = nxt
                end = max(start + 0.12, min(end, start + 0.9))
        out.append({"text": w["text"], "start": round(start, 3), "end": round(end, 3)})
    return out


def group_words(words: list[dict]) -> list[list[dict]]:
    groups: list[list[dict]] = []
    cur: list[dict] = []

    def flush() -> None:
        nonlocal cur
        if not cur:
            return
        if (
            groups and len(cur) == 1
            and core(cur[0]["text"]) != "básicamente"
            and len(groups[-1]) + 1 <= MAX_WORDS
        ):
            groups[-1].extend(cur)
        else:
            groups.append(cur)
        cur = []

    for w in words:
        if cur:
            gap = w["start"] - cur[-1]["end"]
            width = sum(len(x["text"]) + 1 for x in cur)
            last_is_stop = core(cur[-1]["text"]) in STOPWORDS
            if gap >= PAUSE_BREAK and len(cur) >= MIN_WORDS:
                flush()
            elif len(cur) >= MAX_WORDS and not last_is_stop:
                flush()
            elif width + len(w["text"]) > MAX_CHARS and len(cur) >= 2 and not last_is_stop:
                flush()
        cur.append(w)
        if w["text"].endswith(PUNCT_END):
            flush()
        elif w["text"].endswith(PUNCT_SOFT) and (len(cur) >= 3 or core(w["text"]) == "básicamente"):
            flush()
    flush()
    return groups


def html_word(text: str, wid: str) -> str:
    cls = "w hi" if core(text) in HI_WORDS else "w"
    safe = (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
    return f'<span id="{wid}" class="w">{safe}</span>'


def main() -> None:
    if not VO_FULL.exists():
        raise SystemExit("falta assets/vo-full.wav; corre build-voiceover.py primero")
    timing = json.loads(TIMING.read_text(encoding="utf-8"))
    total = float(timing["total"])

    words = snapped(fix_phrases(rewrite(merge_open_code(drop_fillers(transcribe())))), timing)
    groups = group_words(words)

    starts = [max(0.0, g[0]["start"] - LEAD) for g in groups]
    cues = []
    for i, group in enumerate(groups):
        start = starts[i]
        end = group[-1]["end"] + HOLD
        if i + 1 < len(groups):
            end = min(end, starts[i + 1] - OVERLAP_GUARD)
        if end - start < MIN_CUE and i + 1 < len(groups):
            start = max(0.0, min(start, end - MIN_CUE))
        cues.append({"words": group, "start": round(start, 3), "end": round(end, 3)})

    # SRT
    lines = []
    for i, cue in enumerate(cues, start=1):
        text = " ".join(w["text"] for w in cue["words"])
        lines.extend([str(i), f"{fmt_srt(cue['start'])} --> {fmt_srt(cue['end'])}", text, ""])
    SRT_OUT.write_text("\n".join(lines), encoding="utf-8")

    OUT_COMP.mkdir(exist_ok=True)
    for old in OUT_COMP.glob("captions-*.html"):
        old.unlink()

    hosts = []
    for n, first in enumerate(range(0, len(cues), MAX_CUES_PER_COMP), start=1):
        chunk = cues[first:first + MAX_CUES_PER_COMP]
        gid = f"captions-{n:02d}"
        comp_start = round(chunk[0]["start"] - 0.04, 3)
        comp_end = round(chunk[-1]["end"] + 0.06, 3)
        hosts.append({"id": gid, "start": comp_start, "duration": round(comp_end - comp_start, 3)})

        clips, tweens = [], []
        for j, cue in enumerate(chunk):
            letter = "abc"[j]
            clip_id = f"cap-{n:02d}-{letter}-clip"
            box_id = f"cap-{n:02d}-{letter}"
            local_start = round(cue["start"] - comp_start, 3)
            local_end = round(cue["end"] - comp_start, 3)
            spans = " ".join(
                html_word(w["text"], f"w-{n:02d}-{letter}-{k}")
                for k, w in enumerate(cue["words"])
            )
            clips.append(
                f'    <div id="{clip_id}" class="clip cap-wrap" '
                f'data-start="{local_start}" data-duration="{round(local_end - local_start, 3)}" '
                f'data-layout-allow-occlusion data-layout-allow-caption-zone>\n'
                f'      <div id="{box_id}" class="cap-text">{spans}</div>\n'
                f'    </div>'
            )
            for k, w in enumerate(cue["words"]):
                at = round(max(0.0, w["start"] - comp_start), 3)
                tweens.append(
                    f'    tl.to("#w-{n:02d}-{letter}-{k}", '
                    f'{{ opacity: 1, y: 0, duration: 0.14, ease: "power2.out" }}, {at:.3f});'
                )
            out_at = max(local_start + 0.12, local_end - 0.10)
            tweens.append(
                f'    tl.to("#{box_id}", {{ opacity: 0, duration: 0.10, ease: "power2.in" }}, {out_at:.3f});'
            )
            tweens.append(
                f'    tl.set("#{box_id}", {{ opacity: 0 }}, {local_end:.3f});'
            )

        html = f"""<template>
  <style>
    #root {{
      position: absolute;
      inset: 0;
      font-family: "Inter", sans-serif;
    }}
    .cap-wrap {{
      position: absolute;
      left: 0;
      right: 0;
      bottom: 150px;
      display: flex;
      justify-content: center;
      padding: 0 96px;
      text-align: center;
    }}
    .cap-text {{
      display: inline-block;
      max-width: 880px;
      padding: 16px 26px 18px;
      border-radius: 18px;
      background: rgba(8, 11, 10, 0.90);
      border: 1px solid rgba(141, 184, 154, 0.30);
      box-shadow:
        0 18px 46px rgba(0, 0, 0, 0.50),
        inset 0 1px 0 rgba(255, 255, 255, 0.06);
      font-size: 45px;
      font-weight: 600;
      line-height: 1.20;
      letter-spacing: -0.012em;
      color: #f3f7f4;
      text-wrap: balance;
    }}
    .w {{
      display: inline-block;
      opacity: 0.20;
      transform: translateY(3px);
      margin: 0 0.11em;
      white-space: nowrap;
    }}
    .w.hi {{
      color: #a8cfb5;
      font-weight: 700;
    }}
  </style>

  <div id="root" data-composition-id="{gid}" data-width="1080" data-height="1350">
{chr(10).join(clips)}
  </div>

  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(tweens)}

    window.__timelines["{gid}"] = tl;
  </script>
</template>
"""
        (OUT_COMP / f"{gid}.html").write_text(html, encoding="utf-8")

    payload = {
        "cues": [
            {
                "text": " ".join(w["text"] for w in cue["words"]),
                "start": cue["start"],
                "end": cue["end"],
                "words": cue["words"],
            }
            for cue in cues
        ],
        "groups": hosts,
        "srt": str(SRT_OUT.relative_to(ROOT.parent.parent)),
    }
    (ASSETS / "captions-timing.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    print(f"{len(cues)} cues en {len(hosts)} sub-composiciones (palabra por palabra)")
    print(f"primera: {cues[0]['start']:.2f} s · última: {cues[-1]['end']:.2f} s · video: {total:.2f} s")
    print(f"escrito: {SRT_OUT.relative_to(ROOT.parent.parent)}")


if __name__ == "__main__":
    main()
