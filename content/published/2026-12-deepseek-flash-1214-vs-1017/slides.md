---
title: "DeepSeek 1214 vs 1017: mi regalo de cumpleaños, explicado en simple"
series: "Análisis de modelos de IA"
status: published
format: "presentacion-interactiva-html + linkedin-carousel + post"
style: "verde-grafito"
style_tokens: "content/styles/verde-grafito.css"
style_variant: "deck-interactivo-16-9 / carrusel-4-5"
author: "Luis Izquierdo"
role: "Senior Software Engineer"
created_at: "2026-12-14"
updated_at: "2026-12-15"
published_at: "2026-12-15"
linkedin_url: "https://lnkd.in/p/eNNWjcin"
presentation_url: "https://leip1493.github.io/perfil-luis-izquierdo/deepseek-1214/"
assets: "assets/slides.html"
carousel_html: "assets/carrusel.html"
carousel_pdf: "assets/carrusel.pdf"
post_md: "post.md"
thumbnail: "assets/og-preview.png"
tags:
  - DeepSeek
  - DeepSeekFlash
  - AgenticAI
  - Benchmarks
  - ComputerUse
  - OpenSource
  - Thinking
  - IA
sources:
  - "https://api-docs.deepseek.com/updates/"
  - "https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214"
  - "https://api-docs.deepseek.com/guides/thinking_mode/"
  - "https://api-docs.deepseek.com/quick_start/pricing/"
  - "https://www.deepseek.com/en/news/deepseek-v4-1-flash/"
  - "https://felloai.com/deepseek-v4-1-flash/"
  - "https://the-decoder.com/deepseeks-v4-1-flash-1214-update-speeds-up-agents-with-parallel-tool-calls-and-expanded-computer-control/"
  - "https://kingy.ai/blog/deepseek-v4-1-flash-1214-benchmarks/"
  - "https://leip1493.github.io/tamagotchi-3d/"
  - "https://github.com/leip1493/tamagotchi-3d"
---

# DeepSeek 1214 vs 1017: mi regalo de cumpleaños, explicado en simple

Pieza editorial sobre la build **DeepSeek-V4.1-Flash-1214** (14 dic 2026) frente a **1017** (17 oct 2026), contada desde el flujo real de Luis con **OpenCode Go** y **Herdr**, donde DeepSeek actúa como **implementador, tester e investigador** a bajo costo.

Abre con un contexto personal real, sin poses de gurú: la build anterior (1017) le abrió los ojos sobre el potencial de los modelos de **pesos abiertos**, y como DeepSeek lanzó la **1214** justo en su cumpleaños (14 de diciembre), le dedica esta presentación a contar qué cambia de verdad en su flujo diario. Invita a quienes hoy solo usan Claude (Sonnet/Opus), Gemini o GPT/Codex a probar herramientas accesibles de gran valor y bajo costo.

## Piezas entregables

- **Presentación interactiva 16:9:** [`assets/slides.html`](assets/slides.html) — 11 diapositivas ágiles, mobile-first, con CSS y JS embebidos e imágenes WebP locales en `assets/`. Incluye gancho inicial hacia la demo final, diagrama interactivo del flujo real, glosario de 30 términos (incluyendo herramientas, suscripciones y tecnologías con enlaces oficiales) con tooltip al hover/focus y panel buscador, control de tamaño de texto 100–130 % proporcional y aprovechando el ancho en escritorio sin scroll interno, boletín unificado (1017 vs 1214 + ranking vs Opus 5.5 y GPT-6.2 Sol), simulador en paralelo, perilla de thinking con toggle de API, semáforo de criterio práctico + checklist antes de delegar, selector de punto de partida y **Slide 11 dedicada a la prueba real: Tamagotchi 3D jugable** (visor comparativo de 3 vistas, 3 pestañas técnicas/de sesión y redirect directo a GitHub Pages + repo).
- **Carrusel LinkedIn 4:5:** [`assets/carrusel.html`](assets/carrusel.html) y su PDF [`assets/carrusel.pdf`](assets/carrusel.pdf) — 10 slides de 1080×1350 px, estilo verde grafito, tipografía grande, mucho aire, gráficos CSS y la captura del Tamagotchi 3D en la slide 09. Exportable con `@page`; el PDF se genera con impresión a tamaño exacto de página.
- **Post de LinkedIn y primer comentario:** [`post.md`](post.md).
- **URL corta en GitHub Pages:** `https://leip1493.github.io/perfil-luis-izquierdo/deepseek-1214/` (`deepseek-1214/index.html` con metadatos Open Graph + `assets/og-preview.png`).
- **Estilo:** verde grafito (`content/styles/verde-grafito.css`), variantes `deck-interactivo-16-9` y `carrusel-4-5`.
- **Estado:** publicado en LinkedIn (`https://lnkd.in/p/eNNWjcin`) y sincronizado con el portfolio (`activity-21`).

## Carrusel LinkedIn (10 slides · 1080×1350)

| # | Slide | Idea visual |
| --- | --- | --- |
| 01 | Portada: «DeepSeek me regaló una build por mi cumpleaños» | Tarjetas 1017 → 1214 + tres cifras clave + pastel de cumpleaños + gancho del Tamagotchi 3D |
| 02 | «Mismo cerebro. Mismo precio. Más mañas.» | Cuatro piezas ilustradas: cerebro, manos (barras en paralelo), cuerpo (OpenCode Go + Herdr) y bolsillo |
| 03 | «Cinco exámenes, cinco saltos» | Panel destacado ×4.1 + cuatro filas con barras 1017 vs 1214 y deltas |
| 04 | «Antes: una cola. Ahora: en paralelo.» | Diagrama de bloques de dos carriles + resultado 3 → 1 esperas / ≈ igual de largo |
| 05 | «Ahora sí maneja la computadora» | 74.9 → 83.3, línea de posiciones 65–90, 4 pasos y aviso de permisos |
| 06 | «El botón de pensar más o menos» | Perilla 0–100 con high destacado + cuatro tarjetas apagado / low / high / max + regla de oro |
| 07 | «¿Dónde rinde y dónde no?» | Semáforo en tres bandas (Rinde / Depende / Aquí no) + banner de donde mejor rinde |
| 08 | «Mismo bolsillo, misma llave» | Precios grandes $0.30 / $1.20, valle −50 %, API `deepseek-flash`, chips de ahorro y specs |
| 09 | «Le pedí un Tamagotchi 3D jugable» | Captura `tamagotchi-front.webp` sobre fondo estudio + 4 métricas reales (`BUILD-LOG.md`) + CTA a comentarios |
| 10 | «¿Vale la pena? En una servilleta.» | Tres veredictos + CTA hacia presentación interactiva y Tamagotchi 3D en el primer comentario + cierre |

Reglas aplicadas al carrusel: pie mínimo `Luis Izquierdo · Senior Software Engineer` + numeración `01/10`…`10/10`; cuerpo y tarjetas de 24–32 px sobre el lienzo de 1080×1350; etiquetas de 18–22 px; sin bloques apretados (cada slide deja 46–143 px libres antes del pie). El PDF tiene 10 páginas de 1080×1350 px.

## Guion de la presentación interactiva (11 diapositivas)

1. **Portada — cumpleaños + pesos abiertos + gancho** — «DeepSeek lanzó la build 1214 justo en mi cumpleaños»; contexto personal real sin tono vendedor; 1017 en OpenCode Go ya me abrió los ojos; cifras clave (+21.9 pts en terminal, ×4.1 ciencia, 83.3 OSWorld, $0 subida de precio) y teaser al pie («Quédate hasta el final: puse a prueba la 1214 con algo nostálgico y jugable, construido desde una sola imagen»).
2. **Mi flujo real (interactivo)** — selector clickable de los 4 roles: Tú / Orquestador (planifica y revisa) → OpenCode Go + Herdr (conexión sin lock-in y cero retención) → DeepSeek 1214 (implementador, tester e investigador) → Tests y criterio humano. En celular (`< 700 px`) funciona como acordeón expandible/colapsable bajo cada paso para evitar desplazarse al fondo; en tablet/escritorio (`≥ 700 px`) mantiene las tarjetas y el panel de detalle inferior.
3. **Chuleta rápida** — seis términos con analogía corta: token, contexto, KV cache, thinking, harness y tool call. Pensada para que perfiles no técnicos también sigan la presentación sin fricción. Hover/tap muestra la definición completa.
4. **Lo que me abrió los ojos** — pestañas: En mi flujo (implementar sobre spec, correr tests, mapear bases de código nuevas, scripts/MCPs locales), Con Sonnet / Opus / Gemini / GPT (complemento y ahorro de cuota) y Si aún no lo pruebas (invitación a OpenCode Go, MIT y cero retención).
5. **Los números vs competencia (unificado)** — 1017 vs 1214 en 5 pruebas (con toggle Puntos / %) + ranking compacto de 6 modelos en la misma vista (Opus 5.5, GPT-6.2 Sol, Kimi K3.1 Pro, MiniMax M4). Nota transparente de que no incluye Sonnet ni Gemini y son cifras del fabricante.
6. **Herramientas en paralelo** — simulador ilustrativo con ejemplo de implementador/tester (`Leer repo`, `Tests`, `Docs`): 3 esperas → 1 espera.
7. **Computer use** — OSWorld V2.1 de 74.9 a 83.3 (2.º de 6, a 3.9 pts de Opus 5.5); 4 pasos + harnesses/backends + advertencia de permisos y revisión humana.
8. **Thinking y recetas** — perilla interactiva 0–100 (apagado / low / high / max) + toggle «Cuándo usarlo» (con reglas de cuándo NO abusar) y «Si usas la API» (código sincronizado con la perilla).
9. **Criterio práctico y checklist** — semáforo interactivo de 7 tareas reales (desde implementar/testear en OpenCode Go hasta matemática dura) + ficha corta (552B MoE MIT, 1M contexto, OpenCode Go) + checklist clickable de 4 filtros antes de delegar (spec, tests, cero retención, revisión humana) + enlaces de referencia a precios oficiales y model card.
10. **Veredicto y fuentes (puente a la demo)** — selector «¿Cuál es tu punto de partida?» (Solo uso modelos cerrados / Ya uso OpenCode / Lo que voy a probar hoy) + veredicto en 3 columnas + botón directo «Ver el Tamagotchi 3D →» + fuentes enlazadas.
11. **La prueba real — Tamagotchi 3D jugable (cierre con payoff)** — apertura cercana y nostálgica sobre videojuegos: una sola imagen de referencia (6 vistas hecha con Nano Banana 2) y todo el resto construido por DeepSeek 1214 en OpenCode Go. Visor interactivo de 3 vistas (`3D Frente`, `3D Trasera`, `Referencia (6 vistas)`), 3 pestañas (`Qué hace`, `100 % código`, `La sesión real` con métricas reales de `docs/BUILD-LOG.md`: 9 turnos, 4 h 30 min, 325 pasos, 473 herramientas, 68.7 M tokens con 96.6 % cache hit, $0.00 extra en OpenCode Go, 21/21 tests + CI/CD), CTA directo a la app en vivo (`https://leip1493.github.io/tamagotchi-3d/`) + enlace al repo/BUILD-LOG (`https://github.com/leip1493/tamagotchi-3d`), dedicatoria de cumpleaños y pregunta abierta.

## Interacciones y accesibilidad (presentación)

- **Mobile-first:** base de una columna, scroll vertical natural, botones táctiles amplios y sin scroll horizontal; mejoras progresivas en tablet (≥ 700 px) y escritorio (≥ 1024 px).
- **Tamaño de texto:** control `A−` / `A+` o teclas `+` / `−`; niveles 100 %, 110 %, 120 % y **130 % por defecto** (pensado para aprovechar escritorios amplios y mantener buena legibilidad en celular). Escala proporcionalmente encabezados, tarjetas y ancho de contenedor; en escritorio las 11 diapositivas caben sin scroll interno en todos los niveles.
- **Glosario con hover y tooltip táctil:** en escritorio, pasar el mouse o enfocar con teclado sobre términos subrayados y tarjetas muestra el tooltip `#termTip` (y clic/`Enter` abre el glosario completo). En celular/táctil, el **1er tap** abre el tooltip flotante anclado entre la barra superior y el HUD con botón **`Abrir en glosario →`** (`#termTipGo`) y cierre **`✕`** (`#termTipClose`); un 2.º tap sobre el mismo término o tocar `Abrir en glosario →` abre el drawer completo (30 términos, incluyendo herramientas, suscripciones y tecnologías con enlaces oficiales, buscador, filtros y «Ver en contexto»), mientras que tocar fuera o hacer scroll lo cierra. Atajo `G`.
- **Navegación y atajos visibles:** barra inferior permanente en escritorio con los atajos (`←`/`→`/`Espacio`, `1`–`0`, `G`, `O`, `+`/`−`, `F`, `Esc`), además de botones, puntos, `Inicio`/`Fin` y swipe táctil en celular.
- **Animaciones:** conteo de métricas, barras animadas, transiciones suaves y respeto a `prefers-reduced-motion`.

## Thinking: resumen para el guion

- **Apagado** (`extra_body={"thinking": {"type": "disabled"}}`): clasificar, extraer datos, JSON, chat corto, volumen y prisa.
- **low** (`reasoning_effort="low"`): explicar un error simple, resumir, función corta.
- **high** (por defecto): bugs con tests, herramientas, computer use, tareas de varios pasos. Es el sweet spot para programar.
- **max** (`reasoning_effort="max"`): migraciones grandes, bugs difíciles, matemática dura; más tiempo y tokens de salida, no para todo.
- **Cuándo no:** tareas de una línea, prisa/latencia, cuando necesitas temperatura o penalizaciones (se ignoran en thinking), max para todo, o no devolver `reasoning_content` en turnos con herramientas (error 400). Tip: mantener el esfuerzo estable preserva el cache hit.
- Fuente principal: guía oficial *Thinking Mode* de DeepSeek (`https://api-docs.deepseek.com/guides/thinking_mode/`).

## Datos y matices

- Cifras de benchmarks tomadas de la model card de `DeepSeek-V4.1-Flash-1214` (14 dic 2026) y del changelog de la API. Son **autoevaluadas por el fabricante**, sin reproducción independiente al cierre.
- Coding agéntico evaluado con el harness de Claude Code; THU-ResearchMath es un set privado de 65 problemas; en OSWorld V2.1 los puntajes con `*` usan el subconjunto offline oficial de 82 tareas sin internet.
- No mezclar versiones: 1017 reportó Terminal-Bench 4.0 (42.3) y 1214 reporta 4.1 (61.1); el +21.9 pts surge de 4.1: 39.2 → 61.1 en la model card de 1214. La gráfica de lanzamiento en X muestra 38.9 para 1017 en 4.1; se usa el 39.2 de la model card.
- Precios: pico $0.30 entrada (cache miss) / $1.20 salida por 1M tokens; valle 50 % ($0.15 / $0.60); cache hit $0.006 pico / $0.003 valle. Sin cambios frente a 1017.
- El semáforo de «¿Renta o no?» y el sweet spot son una recomendación práctica a partir de las cifras públicas y la guía de precios, no una promesa del fabricante.

## Estilos usados

- Tokens y reglas: `content/styles/verde-grafito.css` y `content/styles/README.md`.
- Paleta: superficies `#0f1211` / `#191e1c`, tinta `#edf1ee`, musgo `#6d987b`, liquen `#8db89a`, ámbar `#d8b374` para la versión anterior y alertas.
- Tipografía: títulos en serif (Palatino / Georgia) con itálica liquen; cuerpo en sans del sistema; etiquetas, kickers y código en mono.
- Ambas piezas son autocontenidas: los tokens están copiados en el `<style>` de cada HTML para abrirse sin servidor.
