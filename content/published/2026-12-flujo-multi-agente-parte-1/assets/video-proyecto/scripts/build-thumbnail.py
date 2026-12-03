#!/usr/bin/env python3
"""Extrae la miniatura limpia (sin subtítulos) del video.

Uso:
    python3 scripts/build-thumbnail.py [segundo]

Por defecto toma el segundo 69.5: el diagrama de Herdr ya está completo.
Oculta temporalmente los hosts de subtítulos, captura el frame con
`hyperframes snapshot`, restaura index.html y convierte el PNG a JPG en
../video-flujo-multi-agente-parte-1-thumbnail.jpg.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
SNAP_DIR = ROOT / ".thumb-snap"
OUT = ROOT.parent / "video-flujo-multi-agente-parte-1-thumbnail.jpg"
TIME = float(sys.argv[1]) if len(sys.argv) > 1 else 69.5


def main() -> None:
    if shutil.which("npx") is None:
        raise SystemExit("npx no está disponible")
    if shutil.which("ffmpeg") is None:
        raise SystemExit("ffmpeg no está instalado")

    original = INDEX.read_text(encoding="utf-8")
    hidden = original.replace('class="caption-host"', 'class="caption-host" data-hidden="true"')
    if hidden.count('data-hidden="true"') == 0:
        raise SystemExit("no se encontraron hosts de subtítulos en index.html")

    SNAP_DIR.mkdir(exist_ok=True)
    try:
        INDEX.write_text(hidden, encoding="utf-8")
        subprocess.run([
            "npx", "--yes", "hyperframes@0.10.6", "snapshot", ".",
            "--at", f"{TIME}", "--no-end", "--output", str(SNAP_DIR),
        ], cwd=ROOT, check=True)
    finally:
        INDEX.write_text(original, encoding="utf-8")

    png = SNAP_DIR / f"frame-00-at-{TIME:g}s.png"
    if not png.exists():
        candidates = sorted(SNAP_DIR.glob("frame-*.png"))
        if not candidates:
            raise SystemExit("snapshot no generó ningún PNG")
        png = candidates[0]

    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(png),
        "-q:v", "2", str(OUT),
    ], check=True)
    shutil.rmtree(SNAP_DIR, ignore_errors=True)
    print(f"miniatura: {OUT} ({TIME:g} s, sin subtítulos)")


if __name__ == "__main__":
    main()
