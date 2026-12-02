#!/usr/bin/env python3
"""Ensambla index.html con las escenas, subtítulos y audio ya generados.

Uso:
    python3 scripts/build-index.py

Lee assets/voice-timing.json y assets/captions-timing.json. Si cambia el audio,
vuelve a correr build-voiceover.py y build-captions.py, y después este script.

Las escenas visuales se solapan 0.28 s para hacer un cross-dissolve continuo
sobre el #backdrop (sin velos ni huecos), mientras la voz se mantiene en el
tiempo exacto de voice-timing.json.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

MIX_GAIN = 0.708  # compensa el +3 dB que aplica el motor de audio al mezclar

LEAD = 0.30          # la escena visual entra 0.30 s antes de su voz
EXIT = 0.20          # fade + slide del contenido saliente
END_FADE = 0.85      # desvanecimiento final, sobre la tarjeta de cierre

SCENE_FILES = {
    1: "compositions/s1-hook.html",
    2: "compositions/s2-decouple.html",
    3: "compositions/s3-brain.html",
    4: "compositions/s4-hands.html",
    5: "compositions/s5-glue.html",
    6: "compositions/s6-close.html",
}

# Clips de cada escena que deben cubrir toda la ventana visual (top, head, stage).
PERSISTENT_CLIPS = {
    1: ["s1-top-clip", "s1-stage-clip"],
    2: ["s2-top-clip", "s2-title-clip", "s2-stage-clip"],
    3: ["s3-top-clip", "s3-head-clip", "s3-stage-clip"],
    4: ["s4-top-clip", "s4-head-clip", "s4-stage-clip"],
    5: ["s5-top-clip", "s5-head-clip", "s5-stage-clip"],
    6: ["s6-top-clip", "s6-stage-clip", "s6-final-clip"],
}

# (escena, desplazamiento interno, archivo, duración, volumen)
SFX = [
    (3, 4.92, "sfx-pop.wav", 0.16, 0.22),
    (4, 10.70, "sfx-pop.wav", 0.16, 0.22),
    (4, 14.05, "sfx-pop.wav", 0.16, 0.24),
    (5, 3.30, "sfx-pop.wav", 0.16, 0.24),
    (6, 5.60, "sfx-pop.wav", 0.16, 0.20),
    (6, 10.50, "sfx-pop.wav", 0.16, 0.22),
    (6, 23.10, "sfx-whoosh-2.wav", 0.65, 0.26),
    (6, 27.60, "sfx-tick.wav", 0.06, 0.16),
]


def visual_windows(scenes: list[dict], total: float) -> list[dict]:
    """Cada escena ocupa hasta 0.30 s antes de la voz siguiente; sin huecos."""
    starts = [0.0 if i == 0 else round(sc["start"] - LEAD, 3) for i, sc in enumerate(scenes)]
    out = []
    for i, sc in enumerate(scenes):
        end = total if i + 1 == len(scenes) else starts[i + 1]
        out.append({
            "index": int(sc["index"]),
            "start": starts[i],
            "duration": round(end - starts[i], 3),
            "end": round(end, 3),
        })
    return out


def sync_scene_clips(windows: list[dict]) -> None:
    """Extiende los clips persistentes y publica la duración en el root."""
    last = windows[-1]["index"]
    for win in windows:
        idx = win["index"]
        path = ROOT / SCENE_FILES[idx]
        text = path.read_text(encoding="utf-8")
        exit_fade = END_FADE if idx == last else EXIT
        root_match = re.search(r'<div id="root"[^>]*>', text)
        root_tag = root_match.group(0)
        new_root = re.sub(r'\s+data-scene-duration="[\d.]+"', "", root_tag)
        new_root = re.sub(r'\s+data-exit-fade="[\d.]+"', "", new_root)
        new_root = new_root[:-1] + f' data-scene-duration="{win["duration"]}" data-exit-fade="{exit_fade}">'
        text = text.replace(root_tag, new_root, 1)
        for clip_id in PERSISTENT_CLIPS[idx]:
            match = re.search(rf'<div id="{re.escape(clip_id)}"[^>]*>', text)
            if not match:
                raise SystemExit(f"{path.name}: no existe #{clip_id}")
            tag = match.group(0)
            start = float(re.search(r'data-start="([\d.]+)"', tag).group(1))
            duration = round(win["duration"] - start, 3)
            if duration <= 0:
                raise SystemExit(f"{path.name}: duración inválida para #{clip_id}")
            new_tag = re.sub(r'data-duration="[\d.]+"', f'data-duration="{duration}"', tag)
            text = text.replace(tag, new_tag, 1)
        path.write_text(text, encoding="utf-8")


def main() -> None:
    voice = json.loads((ASSETS / "voice-timing.json").read_text(encoding="utf-8"))
    caps = json.loads((ASSETS / "captions-timing.json").read_text(encoding="utf-8"))
    total = float(voice["total"])
    scenes = voice["scenes"]
    windows = visual_windows(scenes, total)
    sync_scene_clips(windows)

    scenes_html = []
    for win in windows:
        idx = win["index"]
        scenes_html.append(
            f'    <div id="s{idx}" class="scene-host" data-composition-id="s{idx}" '
            f'data-composition-src="{SCENE_FILES[idx]}" data-start="{win["start"]}" '
            f'data-duration="{win["duration"]}" data-track-index="2" '
            f'data-track-kind="graphics" data-layout-allow-overlap '
            f'data-width="1080" data-height="1350"></div>'
        )

    captions_html = []
    for group in caps["groups"]:
        captions_html.append(
            f'    <div id="{group["id"]}" class="caption-host" data-composition-id="{group["id"]}" '
            f'data-composition-src="compositions/{group["id"]}.html" '
            f'data-start="{group["start"]}" data-duration="{group["duration"]}" '
            f'data-track-index="3" data-track-kind="captions" '
            f'data-width="1080" data-height="1350"></div>'
        )

    voice_html = []
    for scene in scenes:
        idx = int(scene["index"])
        voice_html.append(
            f'    <audio id="vo-{idx:02d}" class="clip" src="assets/vo-{idx:02d}.wav" '
            f'data-start="{scene["start"]}" data-duration="{scene["duration"]}" '
            f'data-track-index="5" data-volume="{MIX_GAIN}" preload="auto"></audio>'
        )

    sfx_html = []
    starts = {int(sc["index"]): float(sc["start"]) for sc in scenes}
    entries = []
    # Un whoosh sutil y consistente en cada cambio de escena (al cruce visual).
    for win in windows[1:]:
        entries.append((round(win["start"] - 0.10, 3), "sfx-whoosh-1.wav", 0.55, 0.26))
    for scene_idx, offset, name, dur, vol in SFX:
        entries.append((round(starts[scene_idx] + offset, 3), name, dur, vol))
    for i, (start, name, dur, vol) in enumerate(sorted(entries), start=1):
        sfx_html.append(
            f'    <audio id="sfx-{i:02d}" class="clip" src="assets/{name}" '
            f'data-start="{max(0.0, start)}" data-duration="{dur}" '
            f'data-track-index="6" data-volume="{vol * MIX_GAIN:.3f}" preload="auto"></audio>'
        )

    # La entrada/salida de cada escena vive en su propia composición (.scene-content).
    scene_tweens = []

    html = f"""<!DOCTYPE html>
<!-- Generado por scripts/build-index.py. No edites a mano: cambia los scripts. -->
<html
  lang="es"
  data-composition-variables='[
    {{"id":"seriesTag","type":"string","label":"Etiqueta de serie","default":"Flujo multi-agente · Parte 1"}},
    {{"id":"brandColor","type":"color","label":"Color acento","default":"#6d987b"}},
    {{"id":"tipColor","type":"color","label":"Color tip","default":"#d8b374"}}
  ]'
>
<head>
  <meta charset="UTF-8" />
  <title>Flujo multi-agente sin vendor lock-in — Parte 1</title>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      width: 1080px;
      height: 1350px;
      overflow: hidden;
      background: #0f1211;
      font-family: "Inter", sans-serif;
      -webkit-font-smoothing: antialiased;
    }}
    #root {{
      position: relative;
      width: 1080px;
      height: 1350px;
      overflow: hidden;
      background: #0f1211;
    }}
    #backdrop {{
      position: absolute;
      inset: 0;
      z-index: 0;
      background:
        radial-gradient(760px 560px at 50% 16%, rgba(33, 74, 54, 0.52), transparent 72%),
        radial-gradient(520px 420px at 88% 86%, rgba(109, 152, 123, 0.14), transparent 72%),
        radial-gradient(480px 380px at 8% 70%, rgba(33, 74, 54, 0.26), transparent 72%),
        linear-gradient(165deg, #0f1211 0%, #0b0f0d 58%, #121814 100%);
    }}
    #backdrop .grid {{
      position: absolute;
      inset: 0;
      background-image:
        linear-gradient(rgba(141, 184, 154, 0.075) 1px, transparent 1px),
        linear-gradient(90deg, rgba(141, 184, 154, 0.075) 1px, transparent 1px);
      background-size: 90px 90px;
      mask-image: radial-gradient(720px 760px at 50% 44%, rgba(0,0,0,0.9), transparent 78%);
      -webkit-mask-image: radial-gradient(720px 760px at 50% 44%, rgba(0,0,0,0.9), transparent 78%);
    }}
    #backdrop .vignette {{
      position: absolute;
      inset: 0;
      background: radial-gradient(760px 820px at 50% 46%, transparent 40%, rgba(5, 8, 6, 0.72) 100%);
    }}
    .scene-host {{
      position: absolute;
      inset: 0;
      z-index: 20;
      pointer-events: none;
    }}
    .caption-host {{
      position: absolute;
      inset: 0;
      z-index: 30;
      pointer-events: none;
    }}
  </style>
</head>
<body>
  <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1350" data-fps="30">
    <div id="backdrop">
      <div class="grid"></div>
      <div class="vignette"></div>
    </div>

    <!-- Escenas (una sub-composición por escena, con cross-dissolve) -->
{chr(10).join(scenes_html)}

    <!-- Subtítulos quemados (data-track-kind="captions") -->
{chr(10).join(captions_html)}

    <!-- Voz en off normalizada a -16 LUFS (ver scripts/build-voiceover.py) -->
{chr(10).join(voice_html)}

    <!-- Música ambiental y SFX sintetizados (ver scripts/build-music-sfx.py) -->
    <audio id="music-bed" class="clip" src="assets/music-bed.wav" data-start="0" data-duration="{total}" data-track-index="7" data-volume="{MIX_GAIN}" preload="auto"></audio>
{chr(10).join(sfx_html)}
  </div>

  <script>
    window.__timelines = window.__timelines || {{}};
    const mainTl = gsap.timeline({{ paused: true }});
{chr(10).join(scene_tweens)}
    mainTl.set({{}}, {{}}, {total});
    window.__timelines["main"] = mainTl;
  </script>
</body>
</html>
"""
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print(f"index.html: {total:.3f} s · {len(scenes_html)} escenas · "
          f"{len(captions_html)} grupos de subtítulos · {len(sfx_html)} SFX · "
          f"fade {EXIT:.2f} s · entrada {LEAD:.2f} s antes de la voz")


if __name__ == "__main__":
    main()
