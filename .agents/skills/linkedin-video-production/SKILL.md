---
name: linkedin-video-production
description: >-
  Use this skill when producing, editing, voicing, rendering, or publishing a
  technical demo video for Luis Izquierdo's LinkedIn series using HyperFrames,
  including screen recording setup, audio normalization, thumbnail extraction,
  SRT captions, and portfolio Activity sync.
---

# Producción y publicación de videos técnicos (HyperFrames + LinkedIn)

Runbook reutilizable y agnóstico al agente para producir videos técnicos de la serie.
Usa como plantilla y referencia base el proyecto ya validado en:
`content/published/2026-11-app-super-sheets-parte-2/assets/video-proyecto/`

## 1. Grabación y proporción de lienzo
- Graba una pestaña limpia del navegador sin barras innecesarias y guarda las tomas brutas en `assets/recordings/` (ignorado por Git).
- Define el lienzo de HyperFrames con la **misma relación de aspecto exacta** que la grabación (formato *full-bleed*, sin marcos ni padding artificial) para maximizar la legibilidad en teléfono.
- Si el video principal es didáctico, conserva también un corte rápido opcional (45–60 s) para Reels/Shorts desde la misma grabación.
- Valida la terminología técnica del guion **antes de grabar**: para arquitectura multi-agente di *orquestación / ejecución*, no metáforas ambiguas como *cerebro / manos*. Cambiarla después obliga a rehacer títulos, badges y subtítulos.
- Graba **un solo archivo por bloques**, con pausas claras de `1.5–2 s` y sin saludo inicial (entra directo con el gancho). Así el bloque 1 arranca en el segundo 0 y puedes regrabar una escena suelta sin rehacer el video.

## 2. Ritmo, foco visual y scripts reproducibles
- Prioriza ritmo pausado y didáctico con **lupas (`lupa-*.png`)** en los puntos clave y badges oscuros semitransparentes (*dark-glass*), manteniendo la paleta **verde grafito** del portfolio (`#0f1211`, `#214a36`, `#6d987b`, `#8db89a`, `#d8b374`).
- Codifica siempre `assets/base.mp4` con keyframes cada 1 segundo (`-g 30` a `30 fps`) para scrubbing y renders limpios.
- Usa **SVG oficiales desde el inicio** y regístralos en `assets/logos/manifest.json` (fuente, `viewBox`, color, contraste). Valida que cada archivo sea SVG real (HTTP 200, raíz `<svg>`, sin `currentColor`) y que supere `4.5:1` sobre `#0f1211` y `#161c19`.
- Si el mismo logo aparece dos veces en una composición, diferencia el `src` (ej. `herdr.svg?v=final`) para evitar la advertencia `duplicate_media_discovery_risk`.
- Mantén el ensamblado en scripts reproducibles (`scripts/build-base.py`, `scripts/build-voiceover.py`, `scripts/build-intro-outro.py`) para poder regenerar el video si cambia un texto o una toma.

## 3. Voz y mezcla de audio
- **Gate obligatorio antes de renderizar:** no toques composiciones ni renderices hasta auditar el bruto con `ffmpeg silencedetect` y `whisper-cli` (modelo local `ggml-large-v3-turbo.bin`) y dejar un reporte `vN-review.md` en `.audio-work/` con: bloques detectados, pausas reales frente a `SCENE_GAP_MIN` (usar `1.00 s` en tomas sin saludo), repeticiones descartables y diccionario de correcciones (nombres propios y falsos amigos de Whisper: `enviarle → envidiarle`, `CloudCode → Claude Code`, `Herder → Herdr`, `cera → cero`).
  ```bash
  ffmpeg -i <toma>.aifc -af silencedetect=noise=-32dB:d=0.25 -f null -
  ```
- Divide el voiceover en clips por bloque y normalízalos con `ffmpeg` a `-16 LUFS` aplicando filtro pasa-altos a `70 Hz` (`highpass=f=70`).
- Encadena los bloques con `INTER_SCENE_GAP ≈ 0.65 s` y deja `TAIL ≈ 2.20 s`: la tarjeta de cierre debe quedar quieta al menos `1.4 s` después de la última palabra.
- El renderizador de HyperFrames suma ~`+3 dB` al mezclar la timeline: aplica `MIX_GAIN = 0.708` en la mezcla raíz y verifica el MP4 con `npx hyperframes audio <video>.mp4 --json`. Así clavas `-16.0 LUFS` (`TP <= -1.5 dBFS`) sin doble render.
- Todo elemento `<audio>` en HyperFrames debe tener atributo `id` y **nunca** `crossorigin`.

## 4. Guardrails técnicos de HyperFrames
- **Nunca uses CSS `filter` sobre `<video>`:** si necesitas un fondo difuminado para intro/outro, genera un PNG estático pre-difuminado con `ffmpeg`.
- **Nunca uses un velo de salida (`.end-veil`) opaco sobre fondos con grilla o glow:** al desmontarse la escena aparecen flashes del fondo. Cada escena pinta su propio `.scene-bg` idéntico y anima solo `.scene-content` (entrada/salida suave).
- Ancla los SFX de transición a offsets calculados desde `voice-timing.json`, nunca a timestamps hardcodeados: así sobreviven a recortes de pausas y regrabaciones.
- Mantén **≤ 3 elementos con tiempo por sub-composición** para evitar la advertencia `timeline_track_too_dense`.
- Levanta la vista previa siempre en primer plano en una terminal o panel visible (`npx hyperframes preview <dir> --port=<puerto> --foreground`), nunca como proceso oculto en segundo plano.
- Antes de renderizar, valida siempre con:
  ```bash
  npx hyperframes check . --json
  ```
  El resultado debe ser `ok: true` con `0` errores y `0` advertencias.

## 5. Entregables para LinkedIn
1. Render final (`assets/video-<slug>.mp4`, ignorado en Git).
2. **Thumbnail limpio** (`assets/video-<slug>-thumbnail.jpg`, versionado en Git): extrae un frame donde la tarjeta principal ya sea visible y **entre cues de subtítulos** (sin barra de subtítulos encima).
3. **Subtítulos sincronizados** (`assets/video-<slug>.srt`, versionado en Git):
   - Corre `whisper-cli` **sobre `assets/vo-full.wav` ya ensamblado** (no sobre el bruto) con `-oj -sow -ml 1` y re-ancla las palabras contra `voice-timing.json` para eliminar el derrame de Whisper hacia los silencios.
   - Mantén `<= 3` cues temporizadas por sub-composición y no partas frases clave (ej. "Parte 2") entre cues.
4. **Copy dedicado** (`video-post.md`): texto plano corto enfocado al demo (sin sintaxis Markdown dentro del bloque copiable), hashtags y enlaces del primer comentario (carrusel, demo en vivo, entregas previas).

## 6. Cierre editorial y sincronización del portfolio
1. Marca `status: published` y `published_at: "YYYY-MM-DD"` en `video-script.md` y `video-post.md`.
2. Agrega la entrada en `data/activity.json` con `url`, `publishedAt` (`YYYY-MM-DD`), `thumbnail` (ruta relativa al JPG) y `mediaBadge` (ej. `"Video demo"`).
3. Ejecuta la validación y el build del portfolio:
   ```bash
   node --check assets/panel.js && node --check assets/app.js && python3 scripts/build_standalone.py
   ```
4. Verifica visualmente el portfolio en un servidor local en primer plano antes de pedir confirmación para commit y push.

## 7. Limpieza post-aprobación (antes de publicar/commitear)
- Elimina las tomas descartadas de `assets/recordings/`: conserva solo la toma definitiva si quieres poder re-renderizar; las versiones intermedias se borran en cuanto el MP4 esté aprobado.
- Borra restos temporales no versionables: `.audio-work/` (en `video-proyecto/` **y** en la raíz del draft, donde el `.gitignore` del proyecto no llega), `scripts/__pycache__/`, `.hyperframes/` y cualquier `.DS_Store`.
- Elimina artefactos huérfanos sin referencias en `index.html` ni en los scripts (JSONs de iteraciones previas, SFX generados que ninguna escena usa).
- Verifica antes de commitear:
  ```bash
  git status --short
  du -sh content/drafts/<slug>
  ```
  Debe quedar listo para Git solo el proyecto fuente ligero, la miniatura, el `.srt` y las copias editoriales; los `.mp4`, `.aifc` y `.wav` siguen ignorados.
