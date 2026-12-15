# Ideas de contenido

Backlog rápido de temas, series y ganchos para LinkedIn y artículos. Cuando una idea pasa a trabajarse, se mueve a una carpeta en `content/drafts/<slug>/`.

## En progreso (`content/drafts/`)

- **App del súper con Google Sheets + IA — Parte 3** (`content/drafts/app-super-sheets-parte-3/`)
  - Qué pasa cuando copiar y pegar código en Apps Script deja de escalar.
  - Flujo dev-friendly sin perder lo de Google ($0, Sheets, auth): `clasp`, módulos (`src/` + `dev/`), vista previa local, TDD (`node:test`), Husky/CI, entornos `/dev` → `/exec` sin cambiar URL y agente con reglas definidas.
  - Enfoque inclusivo para perfiles no-dev + repositorio plantilla como CTA.

- **Flujo multi-agente sin vendor lock-in — Parte 2** (`content/drafts/flujo-multi-agente-parte-2/` · *continúa la Parte 1 ya publicada*)
  - Video demo híbrido (65–80 s) + post: al agotarse la cuota semanal de Antigravity CLI, construir un servidor MCP local para **Herdr** (con OpenCode + **DeepSeek 4.1**) y conectarlo a la **app de escritorio de Gemini** (cuota independiente con Neon, Hydrogen, Argon y Carbon) para duplicar la cuota manteniendo el mismo workflow.

- **DeepSeek 1214 vs 1017: mi regalo de cumpleaños, explicado en simple** (`content/drafts/deepseek-flash-1214-vs-1017/` · *estilo verde grafito, variantes deck interactivo 16:9 y carrusel 4:5*)
  - **Presentación interactiva** (`assets/slides.html`, 13 diapositivas, mobile-first): arranca con el chiste de que DeepSeek liberó la build 1214 por el cumpleaños de Luis (14 dic) y explica el modelo en lenguaje simple: cerebro/manos/cuerpo/bolsillo, chuleta ilustrada, usos reales en programación y vida diaria, boletín 1017 vs 1214, simulador de herramientas en paralelo, computer use, thinking y precio.
  - **Carrusel LinkedIn 4:5** (`assets/carrusel.html` + `assets/carrusel.pdf`, 9 slides de 1080×1350): versión visual y aireada para publicar, con barras, diagrama de carriles, perilla de thinking, semáforo de «¿Renta o no?» y sweet spot. Pie con autoría y numeración `01/09`.
  - La interactiva incluye perilla de **thinking** (apagado / low / high / max), recetas de código para la API, selector de tareas, glosario de 30 términos con **tooltip al hover/focus** y control de tamaño de texto 100–130 % sin scroll interno en escritorio.
  - Estilo registrado en `content/styles/verde-grafito.css` y `content/styles/README.md`; guion, tabla del carrusel y metadatos en `slides.md`.

## Publicados (`content/published/`)

- **Hasta “el árabe” se pasa a Rust: mi historia con Laravel** (`content/published/2026-12-laravel-rust-nostalgia/` · publicado `2026-12-03`)
  - Post + GIF animado: del Laravel 5 LTS en Sublime Text al anuncio de Laravel Rust, con el cubo saltando de PHP a Rust.
  - Enlace: https://lnkd.in/p/em_iXPia

- **Flujo multi-agente sin vendor lock-in — Parte 1** (`content/published/2026-12-flujo-multi-agente-parte-1/` · publicado `2026-12-02`)
  - Video de motion graphics + voice-off (`1:45`): cómo separé la *orquestación* de la *ejecución* tras el bloqueo de Claude Code en Venezuela — **Antigravity CLI + Neon** como orquestador, **OpenCode** + **Junie** como ejecutores y **Herdr** como coordinador.
  - Enlace: https://lnkd.in/p/e-cT96Wh

## Backlog

- _Agrega aquí nuevas ideas con 1–2 líneas de contexto y el gancho principal._
