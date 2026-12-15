---
title: "DeepSeek 1214 vs 1017: mi regalo de cumpleaños, explicado en simple"
series: "Análisis de modelos de IA"
status: draft
format: "presentacion-interactiva-html + linkedin-carousel"
style: "verde-grafito"
style_tokens: "content/styles/verde-grafito.css"
style_variant: "deck-interactivo-16-9 / carrusel-4-5"
author: "Luis Izquierdo"
role: "Senior Software Engineer"
created_at: "2026-12-14"
updated_at: "2026-12-14"
assets: "assets/slides.html"
carousel_html: "assets/carrusel.html"
carousel_pdf: "assets/carrusel.pdf"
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
---

# DeepSeek 1214 vs 1017: mi regalo de cumpleaños, explicado en simple

Pieza editorial sobre la build **DeepSeek-V4.1-Flash-1214** (14 dic 2026) frente a **1017** (17 oct 2026): qué cambió, usos reales, dónde se nota la mejora, dónde no usarla, cómo configurar **thinking** (apagado / low / high / max), dónde renta y cuál es su **sweet spot**.

Abre con un guiño: el 14 de diciembre es el cumpleaños de Luis y DeepSeek lo celebró liberando la build 1214 (misma arquitectura, mismo precio y más mañas). El contenido está escrito en lenguaje simple y directo, sin tecnicismos innecesarios ni tono infantil.

## Piezas entregables

- **Presentación interactiva 16:9:** [`assets/slides.html`](assets/slides.html) — 13 diapositivas, mobile-first, autocontenida (CSS y JS embebidos), sin dependencias externas. Incluye glosario de 30 términos con tooltip al hover/focus y panel con buscador, control de tamaño de texto 100–130 % sin deformar el contenido, simulador, perilla de thinking y selector de «¿Renta o no?».
- **Carrusel LinkedIn 4:5:** [`assets/carrusel.html`](assets/carrusel.html) y su PDF [`assets/carrusel.pdf`](assets/carrusel.pdf) — 9 slides de 1080×1350 px, estilo verde grafito, tipografía grande, mucho aire y apoyo gráfico (barras, diagramas de bloques, perilla, semáforo). Exportable con `@page`; el PDF se genera con impresión a tamaño exacto de página.
- **Estilo:** verde grafito (`content/styles/verde-grafito.css`), variantes `deck-interactivo-16-9` y `carrusel-4-5`.
- **Estado:** borrador para revisión antes de publicar.

## Carrusel LinkedIn (9 slides · 1080×1350)

| # | Slide | Idea visual |
| --- | --- | --- |
| 01 | Portada: «DeepSeek me regaló una build por mi cumpleaños» | Tarjetas 1017 → 1214 + tres cifras clave + pastel de cumpleaños |
| 02 | «Mismo cerebro. Mismo precio. Más mañas.» | Cuatro piezas ilustradas: cerebro, manos (barras en paralelo), cuerpo (harness) y bolsillo |
| 03 | «Cinco exámenes, cinco saltos» | Panel destacado ×4.1 + cuatro filas con barras 1017 vs 1214 y deltas |
| 04 | «Antes: una cola. Ahora: en paralelo.» | Diagrama de bloques de dos carriles + resultado 3 → 1 esperas / ≈ igual de largo |
| 05 | «Ahora sí maneja la computadora» | 74.9 → 83.3, línea de posiciones 65–90, 4 pasos y aviso de permisos |
| 06 | «El botón de pensar más o menos» | Perilla 0–100 con high destacado + cuatro tarjetas apagado / low / high / max + regla de oro |
| 07 | «¿Dónde renta y dónde no?» | Semáforo en tres bandas (Renta / Depende / Aquí no) + banner de sweet spot |
| 08 | «Mismo bolsillo, misma llave» | Precios grandes $0.30 / $1.20, valle −50 %, API `deepseek-flash`, chips de ahorro y specs |
| 09 | «¿Vale la pena? En una servilleta.» | Tres veredictos (actualiza / mídilo / no lo fuerces) + pregunta para comentarios + cierre de cumpleaños |

Reglas aplicadas al carrusel: pie mínimo `Luis Izquierdo · Senior Software Engineer` + numeración `01/09`; cuerpo y tarjetas de 24–32 px sobre el lienzo de 1080×1350; etiquetas de 18–22 px; sin bloques apretados (cada slide deja 45–140 px libres antes del pie). El PDF tiene 9 páginas de 1080×1350 px.

## Guion de la presentación interactiva (13 diapositivas)

1. **Portada — regalo de cumpleaños** — «DeepSeek me regaló una build por mi cumpleaños»; 1017 → 1214; cifras clave (+21.9 pts en terminal, +35.2 pts en ciencia, ×4.1, $0 de cambio de precio).
2. **En 30 segundos: ¿qué es 1214?** — el cerebro (mismo MoE 552B, 1M de contexto, texto e imágenes), las manos (herramientas en paralelo), el cuerpo (harness) y el bolsillo (mismo precio y misma API).
3. **Chuleta ilustrada** — seis términos con analogía: token (fichas), contexto (mochila), KV cache (cuaderno), thinking (pensar antes), harness (traje de robot) y tool call (pedir ayuda). Hover/tap muestra la explicación completa.
4. **¿Dónde lo uso?** — pestañas con ejemplos concretos: Programar (bugs con tests, tests/docs, app desde cero, migrar/refactorizar), Día a día (ordenar archivos, PDFs/imágenes a tabla, formularios, resúmenes), Crear y estudiar (escena 3D desde video, explicar temas, resumir tablas, preparar clase). Nota de permisos y revisión humana.
5. **El boletín** — 1017 vs 1214 en 5 pruebas con filas seleccionables, cambio entre puntos y % de mejora, puesto y líder de cada materia; matices de fuente.
6. **Herramientas en paralelo** — simulador «antes una cola, ahora todos a la vez»; 3 esperas → 1 espera, mismo largo de respuesta.
7. **Computer use** — OSWorld V2.1 de 74.9 a 83.3 (2.º de 6); qué necesita (harness + permisos), frameworks y backends CUA; advertencia de que 1017 y V4 Pro no estaban entrenados para esto.
8. **El botón de pensar (thinking)** — perilla interactiva 0–100 con cuatro atajos: apagado, low, high (default) y max; barras ilustrativas de esfuerzo/tiempo/ayuda y tarjetas clicables con cuándo usar cada uno.
9. **Recetas de thinking en código** — pestañas Apagado / low / high / max con ejemplo de código (Chat Completions, SDK de OpenAI), tarea ejemplo, por qué, y lista de «cuándo NO usar thinking».
10. **¿Renta o no?** — selector de 8 tareas con semáforo (🟢 sweet spot / 🟡 depende / 🔴 aquí no), config recomendada, tip de bolsillo y banner de sweet spot.
11. **Precio y ficha** — ficha corta (552B MoE, 8B/16B activos, 1M de contexto, 890B de KV cache, multimodal, MIT), misma API `deepseek-flash`, calculadora pico/valle y chips para pagar menos.
12. **Boletín completo de la clase** — ranking interactivo de 6 columnas por prueba (MiniMax M4, Kimi K3.1 Pro, GPT-6.2 Sol, Claude Opus 5.5).
13. **Veredicto en una servilleta** — úsalo ya / mídelo antes / no lo usaría para…; fuentes enlazadas, botón de glosario y cierre de cumpleaños.

## Interacciones y accesibilidad (presentación)

- **Mobile-first:** base de una columna, scroll vertical natural, botones táctiles amplios y sin scroll horizontal; mejoras progresivas en tablet (≥ 700 px) y escritorio (≥ 1024 px).
- **Tamaño de texto:** control `A−` / `A+` o teclas `+` / `−`; niveles 100 %, 110 %, 120 % y 130 %. Escala solo la tipografía (`html` en `rem`); en escritorio las 13 diapositivas caben sin scroll interno en todos los niveles.
- **Glosario con hover:** términos subrayados y tarjetas ilustradas muestran tooltip al pasar el mouse o al enfocar con teclado; clic/tap abre el glosario completo (30 términos, buscador, filtros y «Ver en contexto»). Atajo `G`.
- **Navegación:** flechas, `Espacio`, botones, puntos, `Inicio`/`Fin`, teclas `1`–`9` y `0`, swipe táctil, `O` índice, `F` pantalla completa.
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
