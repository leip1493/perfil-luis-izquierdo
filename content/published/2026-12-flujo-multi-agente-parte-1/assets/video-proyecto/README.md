# Video — Flujo multi-agente sin vendor lock-in (Parte 1)

Motion graphics + voice-off, 4:5 (`1080×1350`, 30 fps), pensado para el feed
móvil de LinkedIn.

- **Toma de voz:** `raw-audio-parte-1-v4.aifc` (112.49 s), única y definitiva:
  los 6 bloques vienen de la misma toma y conserva la despedida final.
- **Duración final:** `105.640 s` (1:45.6). El audio real manda el timing.
- **Voz:** `-16 LUFS` integrados, `TP -1.5 dBTP` en la pista normalizada.
- **Mezcla final del MP4:** `-16.0 LUFS`, true peak `-4.2 dBFS`, sin clipping.
- **Subtítulos:** 59 cues progresivos palabra por palabra + `.srt` sincronizado.
- **Miniatura:** diagrama de Herdr en `63.6 s`, con logos oficiales y sin subtítulos.

## Estructura

```
index.html                     composición raíz (generada por build-index.py)
compositions/
  s1-hook.html                 gancho: Claude Code → bloqueo → punto único de fallo
  s2-decouple.html             orquestación vs. ejecución (desacopladas)
  s3-brain.html                Antigravity CLI + Neon (Gemini) + Hydrogen/Carbon/Argon
  s4-hands.html                OpenCode + Junie
  s5-glue.html                 Herdr conectando todo
  s6-close.html                cierre + cuota 0% + teaser Parte 2
  captions-01.html … -20.html  subtítulos progresivos (máx. 3 cues por sub-composición)
scripts/
  build-voiceover.py           silencedetect, cortes por bloque, loudnorm 2 pasadas
  build-music-sfx.py           música ambiental, SFX y fade-out final de 1.8 s
  build-captions.py            whisper sobre vo-full.wav + reveal palabra por palabra
  build-index.py               ensambla escenas, captions, voz, música y SFX
  build-thumbnail.py           miniatura limpia sin subtítulos
assets/
  vo-01.wav … vo-06.wav        voz por escena
  vo-full.wav                  pista continua normalizada
  transcript.json              palabras con tiempos exactos (whisper sobre vo-full.wav)
  voice-timing.json            tiempos exactos de escenas, cortes y tramos de habla
  captions-timing.json         tiempos finales de cada cue y de cada palabra
  music-bed.wav / sfx-*.wav    audio sintetizado
  logos/                       logos oficiales + manifest.json
```

## Regenerar

Desde `video-proyecto/`:

```bash
python3 scripts/build-voiceover.py
python3 scripts/build-music-sfx.py
python3 scripts/build-captions.py
python3 scripts/build-index.py
npx --yes hyperframes@0.10.6 check . --json
npx --yes hyperframes@0.10.6 render . \
  -o "../video-flujo-multi-agente-parte-1.mp4" \
  --quality delivery --keyframe-interval 1
python3 scripts/build-thumbnail.py 63.6
```

Importante: `build-index.py` también sincroniza la duración de los clips de
cada escena y publica `data-scene-duration` / `data-exit-fade` en su `#root`.
Si cambia el audio, corre siempre la cadena completa en ese orden.

## Timing de escenas

| Escena | Inicio | Duración | Bruto en la toma v4 |
| --- | ---: | ---: | --- |
| 1 | 0.150 s | 9.016 s | 1.27–10.29 |
| 2 | 9.816 s | 13.107 s | 11.52–24.62 |
| 3 | 23.573 s | 15.175 s | 25.70–42.05 |
| 4 | 39.398 s | 15.587 s | 43.36–60.04 |
| 5 | 55.635 s | 10.715 s | 61.10–71.81 |
| 6 | 67.000 s | 36.440 s | 73.31–111.12 |

Los SFX y las entradas/salidas se anclan a estos tiempos: en `build-index.py`
los SFX van por escena + desplazamiento y los whooshes por cruce visual.

## Transiciones

Cada escena pinta su propio `#backdrop` idéntico (`.scene-bg`) y envuelve su
contenido en `.scene-content`. La escena saliente hace fade + `y: -14` +
`scale: 0.982` en `0.20 s`; la entrante aparece desde `y: 26` con
`power2.out` en `0.30 s`, empezando `0.30 s` antes de su voz. Como el fondo es
el mismo y continuo, no hay velo, ni hueco, ni flash: el cambio se lee como un
fundido suave sobre el degradado verde.

## Notas de audio

`build-voiceover.py` detecta silencios con `ffmpeg silencedetect` (`-32 dB`,
`0.25 s`). La v4 arranca en frío: no hay saludo que recortar. Separa los 6
bloques por sus pausas (> `1.00 s`), recorta las pausas internas de más de
`0.65 s` sustituyéndolas por `0.40 s` y conserva la despedida final
(`SCRIPT_END = 111.20`). Encadena los bloques con `0.65 s` y deja `2.20 s` de
cola. Normaliza con `highpass=f=70` + `loudnorm` de dos pasadas a
`-16 LUFS / -1.5 dBTP`.

El renderizador de HyperFrames aplica aproximadamente `+3 dB` al mezclar los
elementos `<audio>`. Para que la mezcla final quede en `-16 LUFS`, `build-index.py`
usa `MIX_GAIN = 0.708` en voz, música y SFX.

La música se sintetiza a `-43 LUFS` (unos 27 dB por debajo de la voz), con
fade-out de `1.8 s` al final, y los SFX quedan con pico alrededor de `-9 dBFS`.
No hay archivos de audio externos.

## Notas de subtítulos

`build-captions.py` corre `whisper-cli` (`large-v3-turbo`) directamente sobre
`assets/vo-full.wav` con `-oj -sow -ml 1`, así que cada palabra trae su inicio y
fin en la línea de tiempo final. Las palabras que whisper coloca dentro de un
silencio se reajustan al inicio real de habla usando `voice-timing.json`.

Cada grupo muestra la frase completa en tenue (`opacity 0.20`) y enciende cada
palabra en su instante exacto (`0.14 s`, `power2.out`). Los grupos se cortan por
puntuación, pausa de `0.30 s`, 6 palabras o 36 caracteres, sin terminar en
preposición/artículo. El `.srt` usa exactamente los mismos tiempos.

## Logos

`assets/logos/manifest.json` documenta los seis SVG oficiales. Se usan en:
Claude (S1), Antigravity y OpenCode (S2), Antigravity + Gemini (S3),
OpenCode + Junie (S4), Antigravity + Herdr + OpenCode + Junie (S5) y el
mini-flujo de S6.

## Terminología visual

S2, S3 y S4 usan **Orquestación / Ejecución** (ya no "cerebro / manos"). En S2
la capa superior se rotula `ORQUESTACIÓN` (Antigravity) y la inferior
`EJECUCIÓN` (OpenCode). En S3 el badge principal pasa a "Orquestador
intercambiable" en `11.6 s`, cuando la voz lo dice.

## Cierre (Escena 6, toma v4)

Ventana visual de `38.94 s`: cuota a las `5.90 s`, bajada a 0% `9.60–10.80 s`,
retiro del bloque `22.20 s`, tarjeta de Parte 2 desde `23.40 s` y pulso de
flecha en `27.90 s`. La tarjeta se mantiene durante la despedida
("Realmente agradecido…") y el fade final va de `38.09` a `38.94 s`.

## Seguridad y límites

- Todos los `<audio>` tienen `id` y ninguno usa `crossorigin`.
- `hyperframes check . --json` termina con `ok: true`, `0` errores y `0`
  advertencias.
- La miniatura se captura ocultando temporalmente los hosts de subtítulos y
  restaurando `index.html` al terminar.
