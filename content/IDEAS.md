# Ideas de contenido

Backlog rápido de temas, series y ganchos para LinkedIn y artículos. Cuando una idea pasa a trabajarse, se mueve a una carpeta en `content/drafts/<slug>/`.

## En progreso (`content/drafts/`)

- **App del súper con Google Sheets + IA — Parte 3** (`content/drafts/app-super-sheets-parte-3/`)
  - Qué pasa cuando copiar y pegar código en Apps Script deja de escalar.
  - Flujo dev-friendly sin perder lo de Google ($0, Sheets, auth): `clasp`, módulos (`src/` + `dev/`), vista previa local, TDD (`node:test`), Husky/CI, entornos `/dev` → `/exec` sin cambiar URL y agente con reglas definidas.
  - Enfoque inclusivo para perfiles no-dev + repositorio plantilla como CTA.

- **Flujo multi-agente sin vendor lock-in — Parte 2** (`content/drafts/flujo-multi-agente-parte-2/` · *continúa la Parte 1 ya publicada*)
  - Video demo híbrido (65–80 s) + post: al agotarse la cuota semanal de Antigravity CLI, construir un servidor MCP local para **Herdr** (con OpenCode + **DeepSeek 4.1**) y conectarlo a la **app de escritorio de Gemini** (cuota independiente con Neon, Hydrogen, Argon y Carbon) para duplicar la cuota manteniendo el mismo workflow.

- **ClayForge 3D: cómo nace un personaje 3D por $0** (`content/drafts/clayforge-3d/`)
  - Presentación interactiva (`pipeline-3d-guide.html`) y visor WebGL PBR (`viewer-3d.html`) ya listos en `https://github.com/leip1493/clayforge-3d` (GitHub Pages: `https://leip1493.github.io/clayforge-3d/`).
  - Pipeline local por etapas con herramientas intercambiables y sin Blender para convertir referencias 2D en assets `.glb` PBR con proyección multivista *clay-locked*, `xatlas`, auto-rigging, clips de animación y retargeting Mixamo.
  - Pendiente editorial: revisar/publicar `post.md`, evaluar carrusel 4:5 (PDF) y grabar un clip/demo si aplica.

## Publicados (`content/published/`)

- **DeepSeek 1214 vs 1017: mi regalo de cumpleaños, explicado en simple** (`content/published/2026-12-deepseek-flash-1214-vs-1017/` · publicado `2026-12-15`)
  - **Presentación interactiva** (`assets/slides.html`, 11 diapositivas, mobile-first) + URL corta `https://leip1493.github.io/perfil-luis-izquierdo/deepseek-1214/`: flujo real con **OpenCode Go** y **Herdr**, simulador en paralelo, perilla de thinking, glosario de 30 términos y **Slide 11** con el **Tamagotchi 3D jugable** construido desde 1 imagen de Nano Banana 2.
  - **Carrusel LinkedIn 4:5** (`assets/carrusel.html` + `assets/carrusel.pdf`, 10 slides de 1080×1350) + **post y primer comentario** (`post.md`).
  - Demo Tamagotchi 3D: https://leip1493.github.io/tamagotchi-3d/
  - Enlace: https://lnkd.in/p/eNNWjcin

- **Hasta “el árabe” se pasa a Rust: mi historia con Laravel** (`content/published/2026-12-laravel-rust-nostalgia/` · publicado `2026-12-03`)
  - Post + GIF animado: del Laravel 5 LTS en Sublime Text al anuncio de Laravel Rust, con el cubo saltando de PHP a Rust.
  - Enlace: https://lnkd.in/p/em_iXPia

- **Flujo multi-agente sin vendor lock-in — Parte 1** (`content/published/2026-12-flujo-multi-agente-parte-1/` · publicado `2026-12-02`)
  - Video de motion graphics + voice-off (`1:45`): cómo separé la *orquestación* de la *ejecución* tras el bloqueo de Claude Code en Venezuela — **Antigravity CLI + Neon** como orquestador, **OpenCode** + **Junie** como ejecutores y **Herdr** como coordinador.
  - Enlace: https://lnkd.in/p/e-cT96Wh

## Backlog

- **Crossover Arena (`Naluffy vs Zorosuke`)** (`C:\Users\User\Documents\Repositorios\crossover-arena` · repo `https://github.com/leip1493/crossover-arena`)
  - Juego de pelea 2D a 960×540 con workflow *playground-first* + desarrollo por vertical slices (`S1–S12`), extracción de assets HD y suite de tests automatizada.
  - Estado actual: cerrado hasta **Slice S6** (especiales y dash con VFX); pendientes **S7–S12** (props destructibles, rondas/KO, audio, build único, limpieza y deploy en PhoneBox).
  - Gancho editorial: cómo llevar un experimento creativo de juego 2D con IA usando ingeniería real (vertical slices, harness visual/funcional y reglas en `AGENTS.md`).
