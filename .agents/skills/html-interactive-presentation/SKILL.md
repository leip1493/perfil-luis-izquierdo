---
name: html-interactive-presentation
description: >-
  Use this skill when creating, adapting, or reviewing a standalone interactive
  HTML presentation (16:9, mobile-first) and/or its companion LinkedIn carousel
  (4:5, PDF) for Luis Izquierdo's content. Covers the verde grafito visual
  identity, editorial tone, slide architecture, text-size scaling without
  layout breakage, glossary tooltips on hover/focus, interactive simulators,
  QA with headless browser, and registration in content/ and content/styles/.
---

# Presentaciones HTML interactivas + carrusel LinkedIn (verde grafito)

Runbook replicable para construir una presentación HTML autocontenida (16:9, mobile-first) y su carrusel 4:5 para LinkedIn, con la identidad visual **verde grafito**, la voz editorial de Luis y QA automatizado.

**Implementación de referencia ya validada (DeepSeek V4.1-Flash 1214 vs 1017):**
- `content/drafts/deepseek-flash-1214-vs-1017/assets/slides.html` (10 slides, interacción completa, 130 % por defecto)
- `content/drafts/deepseek-flash-1214-vs-1017/assets/carrusel.html` + `carrusel.pdf` (9 slides 1080×1350)
- `content/drafts/deepseek-flash-1214-vs-1017/slides.md` (guion, metadatos y registro)
- `content/styles/verde-grafito.css` y `content/styles/README.md` (tokens y registro de estilos)
- **Ejemplo con otro tema:** `examples/ejemplo-otro-tema.md` (Git: ramas, merge y rebase)
- **Playbook de QA:** `references/qa-playbook.md`

Antes de empezar, lee también `AGENTS.md` (tono editorial, flujo de contenido, reglas de build).

---

## 1. Cuándo usar cada entregable

| Pedido | Entregable |
| --- | --- |
| "Presentación HTML interactiva", "slides para presentar", "explícame X" | `assets/slides.html` (16:9, autocontenido, mobile-first) |
| "Carrusel para LinkedIn", "slides para publicar" | `assets/carrusel.html` + `assets/carrusel.pdf` (4:5, 1080×1350) |
| "Presentación y carrusel" | Ambos, compartiendo contenido y tokens |
| Solo un ajuste de estilo/copy | Editar la pieza existente y su `slides.md`; no duplicar archivos |

**Regla de oro:** todo debe abrirse con doble clic (`file://`), sin servidor, sin CDN, sin fuentes externas ni librerías JS. CSS y JS van embebidos en cada HTML.

---

## 2. Identidad visual verde grafito

Tokens canónicos en `content/styles/verde-grafito.css` (espejo de `assets/panel.css` y `assets/styles.css`). Si creas una variante nueva, actualiza primero el registro `content/styles/README.md`.

### Paleta

```css
--bg: #0f1211;            /* fondo principal */
--bg-deep: #080a09;       /* fondo del visor / bordes */
--surface: #151918;       /* paneles y drawers */
--card: #191e1c;          /* tarjetas */
--card-hover: #1f2623;
--ink: #edf1ee;           /* texto principal */
--ink-soft: #c5cec8;      /* cuerpo secundario */
--muted: #8f9b94;         /* apoyo */
--dim: #6f7b74;           /* terciario */
--forest: #214a36;        /* botón primario / acento oscuro */
--forest-border: #386e54;
--moss: #6d987b;          /* kickers, labels */
--lichen: #8db89a;        /* acento principal: cifras, itálicas, barras nuevas */
--moss-soft: rgba(109, 152, 123, 0.14);
--line: rgba(237, 241, 238, 0.09);
--line-strong: rgba(237, 241, 238, 0.18);

/* Rol semántico: "antes" / advertencias / atención */
--amber: #d8b374;
--amber-deep: #9d7745;
--amber-soft: rgba(216, 179, 116, 0.12);
--amber-border: rgba(216, 179, 116, 0.34);

/* Semáforos / apoyo */
--good: #9cc9aa;  --bad: #d98b80;  --violet: #a9a0c9;
```

**Asignación de color (aprender de la pieza DeepSeek):**
- **Liquen / musgo** = versión nueva, mejora, positivo, lo recomendado.
- **Ámbar** = versión anterior, advertencias, "depende", deuda o coste.
- **Terracota `--bad`** = "aquí no", riesgos bajos; úsalo con moderación.
- Nunca uses azul/cyan/morado como acento principal: rompe la identidad.

### Fondo y superficies

```css
/* Fondo del lienzo */
background:
  radial-gradient(120% 70% at 100% 0%, rgba(56, 110, 84, 0.22) 0%, rgba(33, 74, 54, 0.06) 42%, transparent 70%),
  radial-gradient(90% 60% at 0% 100%, rgba(109, 152, 123, 0.10) 0%, transparent 62%),
  var(--bg);
/* Textura: líneas verticales cada 96px, casi invisibles */
background-image: repeating-linear-gradient(90deg, rgba(237, 241, 238, 0.028) 0 1px, transparent 1px 96px);
```

- Tarjetas: `linear-gradient(180deg, rgba(27,32,30,.96), rgba(21,25,24,.98))`, borde `1px solid var(--line)`, radio 14–24px, sombra suave + `inset 0 1px 0 rgba(237,241,238,.04)`.
- Sin glassmorphism azul, sin neón, sin degradados arcoíris. El color protagonista es el verde musgo/liquen sobre casi negro.

### Tipografía

```css
--font-serif: "Iowan Old Style", Palatino, "Palatino Linotype", "Book Antiqua", Georgia, serif;
--font-sans: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue", "Segoe UI", sans-serif;
--font-mono: "SF Mono", ui-monospace, "Cascadia Code", Menlo, Consolas, monospace;
```

- **Títulos (h1/h2/h3):** serif, peso 400, tracking negativo (-0.02em a -0.03em), `text-wrap: balance`.
- **Énfasis en títulos:** `<em>` / `.accent` en *itálica* color `--lichen`. Es la firma visual de la marca.
- **Cuerpo:** sans del sistema, `--ink-soft`, line-height 1.45–1.6.
- **Kickers, etiquetas, cifras pequeñas, código:** mono, uppercase, tracking 0.1–0.2em, color `--moss`.
- **Cifras grandes:** serif peso 400 con `font-variant-numeric: lining-nums tabular-nums` (nunca bold pesado).
- El código en línea va con fondo musgo suave y borde; el bloque de código es oscuro (`#0b0f0d`) con mono y `white-space: pre-wrap; overflow-wrap: anywhere` para no romper en móvil.

### Voz y tono editorial (obligatorio)

- **Español neutro latinoamericano con tuteo** (tú: *pides, abres, tienes, puedes*). Nada de voseo ni español de España. Para dispositivos: *teléfono/celular*, no *móvil* como sustantivo principal.
- **Primera persona, cercana, sin humo ni buzzwords.** Frases cortas, claras, con ejemplos concretos. Puedes usar un gancho personal/humorístico si nace del contexto real (ej. "el 14 de diciembre es mi cumpleaños y DeepSeek sacó la build 1214", y dedicar la pieza desde ese ángulo).
- **Criterio de ingeniero, nunca vendedor de herramientas:** aterriza el tema en tu flujo real (qué rol cumple cada herramienta, p. ej. orquestador vs implementador/tester, qué suscripción o harness usas como OpenCode Go o Herdr) y compáralo con lo que tu audiencia usa hoy (Sonnet, Opus, Gemini, GPT Codex). Si hay tablas comerciales o calculadoras de precios, prioriza un checklist o criterio práctico y deja el enlace oficial a precios/specs para quien quiera profundizar.
- **Idioma práctico sin giros raros:** evita frases ambiguas como *"repos ajenos"* o *"código ajeno"* (di *"bases de código nuevas"* o *"mapear módulos existentes"*).
- **Humor suave y propio**: autoironía, referencias reales de la trayectoria (ej. "cuando entendía 'el árabe' en vez de Laravel", "me comí la cuota semanal"), sin chistes forzados ni exagerados.
- **Prohibido el tono/etiqueta "para niños"**: el objetivo es lenguaje simple para adultos. No escribas "para niños", "como para niños", "tú también puedes leerlo" ni infantilices al lector. Puedes usar analogías cotidianas (fichas, mochila, cuaderno, traje de robot, pizzas) sin anunciar que son "de niños".
- **Datos con matiz:** si las cifras son autoevaluadas por un fabricante, benchmarks privados o animaciones ilustrativas, dilo en una nota visible y breve. No inventes cifras de velocidad. Etiqueta lo ilustrativo como "barras ilustrativas, no oficiales".
- **Cierre:** veredicto en una servilleta + pregunta abierta para comentarios. Fuentes enlazadas y fecha de elaboración.

---

## 3. Arquitectura recomendada de la presentación interactiva (10–13 slides)

Un tema por slide, poco texto, una idea fuerte, mucho apoyo visual (tarjetas, barras, diagramas de bloques, semáforos, perillas, checklists). El objetivo es que se entienda sin leer párrafos ni cansar al lector. La referencia de DeepSeek funciona mejor condensada en **10 slides** bien aireadas; amplía a 12–13 solo si cada slide adicional aporta un interactivo único sin relleno.

| # | Slide | Propósito | Componente interactivo típico |
| --- | --- | --- | --- |
| 1 | Portada | Gancho/dedicatoria personal + duelo "antes → después" + 3–4 cifras clave | Contadores animados (`data-count`) |
| 2 | Mi flujo / En 30 s | Modelo mental o reparto de roles en 3–4 piezas (orquestador, implementador, memoria…) | Escritorio: maestro-detalle (`#flowSteps` + `#flowDetail`). Móvil: acordeón inline |
| 3 | Chuleta ilustrada | 6 conceptos clave con analogía y dibujo/emoji | Tarjetas `.gloss-card` con tooltip hover/tap y acceso a glosario |
| 4 | Usos y contexto real | Pestañas con ejemplos reales + comparación honesta con herramientas que la gente ya usa hoy | Tabs que re-renderizan tarjetas con animación |
| 5 | El boletín / datos | Comparativa antes vs después en 5 pruebas o métricas | Filas seleccionables + panel de detalle + toggle puntos / % |
| 6 | Mecanismo estrella | Explicar el cambio principal con un símil visual (ej. herramientas en paralelo) | Simulador animado o diagrama por pasos |
| 7 | Capacidad nueva | Números + cómo se usa + advertencia de requisitos | Carrera/score + pasos + chips de compatibilidad |
| 8 | Configuración + recetas | Dial/perilla (thinking: apagado/low/high/max) combinado con tabs de receta o bloque de código | Slider + presets clicables + tabs de código y barras ilustrativas |
| 9 | ¿Dónde encaja? + checklist | Semáforo por tipo de tarea + checklist práctico antes de delegar (en lugar de calculadora comercial) + enlaces oficiales | Selector de casos dinámico + checklist interactivo con score |
| 10 | Cierre y fuentes | Veredicto en una servilleta ("pruébalo sin humo") + dedicatoria/CTA + enlaces a herramientas | Botones glosario / reiniciar / índice + chips de fuentes |

(Si un tema técnico puro sí requiere comparar precios o una segunda tabla de competencia, puedes desdoblar Config/Recetas o Ficha técnica hasta 12–13 slides; evita sliders comerciales cuando desvíen la pieza hacia tono de venta.)

**Adaptación a otros temas:** sustituye "antes/después" por "enfoque A vs B", "sin X vs con X", "versión anterior vs nueva". Los componentes interactivos se reutilizan con otros datos: el simulador de pasos sirve para explicar herramientas en paralelo, un flujo de merge/rebase, una cola vs batch, etc.; la perilla sirve para niveles de esfuerzo, riesgo, configuración o intensidad; el semáforo sirve para "cuándo sí / cuándo no".

### Reglas de densidad
- Máximo 1 idea central por slide; 2–4 bloques visuales; frases de 1–2 líneas.
- Si un slide necesita más de ~120 palabras para entenderse, divídelo o conviértelo en gráfico.
- Deja respirar: en 1366×768 todas las diapositivas deben caber **sin scroll interno** al 100 %–130 % de tamaño de texto.
- No uses párrafos largos en tarjetas: convierte en chips, barras, callouts de 2 líneas o listas con `→`.

---

## 4. Presentación interactiva: implementación

### 4.1 Estructura HTML

Un solo archivo `assets/slides.html`:

```html
<div class="bg" aria-hidden="true"></div>
<div class="progress"><span id="progressBar"></span></div>
<header class="topbar">... marca + tamaño texto + Glosario + Índice + Pantalla completa ...</header>
<main class="deck" id="deck">
  <section class="slide active" id="s1" data-title="..." data-sub="..." aria-hidden="false">
    <div class="slide__inner"> ... </div>
  </section>
  <!-- una section.slide por diapositiva -->
</main>
<footer class="hud">... ← puntos contador → ...</footer>
<div class="overview" id="overview" role="dialog" aria-modal="true" aria-hidden="true">...</div>
<div class="glossary" id="glossary" role="dialog" aria-modal="true" aria-hidden="true">...</div>
<div class="term-tip" id="termTip" role="tooltip" aria-hidden="true">...</div>
```

- Marca en topbar: `LI` + **Luis Izquierdo** · Senior Software Engineer / nombre de la pieza (en mono, moss). No uses marcas de terceros como logo propio.
- Pie de diapositiva / HUD: numeración `01 / 13`, barra de progreso verde.
- HUD con dots generados por JS, botones prev/next, contador; en carrusel, en cambio, pie literal `Luis Izquierdo · Senior Software Engineer` + `01/09`.

### 4.2 Base mobile-first (obligatorio)

Diseña primero para 360–390 px de ancho y mejora progresivamente:

```css
/* Base móvil: una columna, scroll vertical natural dentro de cada slide */
.slide__inner { padding: 16px 16px 24px; display: flex; flex-direction: column; gap: 14px; }
.bento, .use-grid, .think-presets, .spec-layout, .verdict-grid { display: flex; flex-direction: column; }

@media (min-width: 700px) { /* tablet: 2 columnas donde aplique */ }
@media (min-width: 1024px) { /* escritorio: grids completos, slide centrado, sin scroll interno */ }
@media (min-width: 1600px) and (min-height: 900px) { /* pantallas grandes */ }
```

- **Evita scroll horizontal siempre**: `overflow-x: hidden` en `.slide`, `min-width: 0` en hijos de grids/flex, `overflow-wrap: anywhere` en código y textos largos, `white-space: normal` en `code` cuando va dentro de párrafos.
- **Maestro-detalle en escritorio → acordeón en móvil (`< 700px`):** en vistas de roles/pasos (`#s2`), evita mostrar una lista arriba y un panel lejano abajo en teléfono. Envuelve cada ítem en `<article class="flow-item">` con `<button class="flow-node">` + un hermano `<div class="fn-body">` (nunca anides un `<button data-term>` dentro de otro `<button>`), alimentados por el mismo helper HTML (`flowBodyHtml(f)`) que usa `#flowDetail` en escritorio. Alterna `aria-expanded` / `aria-pressed` según `matchMedia("(min-width: 700px)")` y llama a `ensureVisibleInSlide(slide, el)` al cambiar o expandir en móvil para mantener el contenido visible sin saltos bruscos.
- **Cero amontonamiento en móvil (`< 700px` a 130 %):** mantén `.vs-badge` dentro del flujo estático entre tarjetas apiladas (no `position: absolute` encima), evita colapsar `.seg` o filas `.mr-row` a anchos minúsculos y pasa rejillas secundarias (`.spec-mini`) a 2+1 o 1 columna según espacio.
- Botones táctiles de al menos ~36–40 px de alto; en móvil oculta textos largos de botones secundarios (deja iconos o etiquetas cortas).
- El HUD/topbar van fijos; el deck vive entre ambos (`top: var(--top-h); bottom: var(--hud-space)`), así el contenido scrollea sin quedar tapado.
- En móvil el scroll vertical por slide es normal y esperado; lo que NO se permite es scroll horizontal ni contenido cortado.

### 4.3 Tamaño de texto 100–130 % sin deformar ni generar scroll interno

**Aprendizaje clave de la iteración:** NO uses `zoom` ni `transform: scale()` sobre el contenido para agrandar texto: reduce el ancho de layout, deforma tarjetas y aparecen scrolls internos incómodos. Tampoco dividas `max-width` de `.slide__inner` por `var(--fs)` (es un residuo de CSS `zoom` que encoge el contenedor justo cuando sube la letra).

**Solución validada:** arranca en **130 % por defecto (`tsIdx = 3`, `data-ts="3"`, `--fs: 1.3`)** porque ofrece la mejor lectura en escritorio y móvil, escala toda la tipografía con `rem` y `clamp(..., * var(--fs), ...)` desde la raíz, y compacta espacios solo en portátiles de altura baja (`max-height: 830px`).

```css
:root { --fs: 1.3; }
html { font-size: calc(16px * var(--fs)); }   /* todos los font-size en rem o clamp proporcional a --fs */
```

```js
const TS_STEPS = [1, 1.1, 1.2, 1.3];          // 100 / 110 / 120 / 130 %
let tsIdx = 3;                                 // 130 % por defecto
const TS_KEY = "dsdeck-fs-idx-v2";             // versiona la clave si cambias el default
function applyTextSize(i, persist) {
  tsIdx = Math.max(0, Math.min(TS_STEPS.length - 1, i));
  const z = TS_STEPS[tsIdx];
  document.documentElement.style.setProperty("--fs", String(z));
  document.documentElement.dataset.ts = String(tsIdx);   // html[data-ts="1|2|3"]
  document.body.dataset.ts = String(tsIdx);
  if (persist) { try { localStorage.setItem(TS_KEY, String(tsIdx)); } catch (e) {} }
}
```

- Controles `A−` / `A+` en topbar + atajos `+` / `−`; guarda preferencia en `localStorage` con clave versionada; restaura al cargar.
- **Tipografía de UI y cromos también con `--fs`:** `.topbar .btn`, `.brand-text`, `.deck-name`, `.counter`, `.ts-val`, `.kbd-bar` y badges deben usar `clamp(minPx, ...rem, maxPx)` o `em` (por ejemplo `.kbd-bar` en `clamp(12px, 0.68rem, 14px)` y `clamp(12.5px, 0.72rem, 15.5px)` en `>= 1260px` con `kbd` en `0.92em`) para no quedar congelados en `10–11 px` ilegibles.
- En escritorio (`>= 1024px`), aprovecha bien el ancho de pantalla (`min(calc(1420px * var(--fs)), 96vw)` y hasta `min(calc(1620px * var(--fs)), 95vw)` en `>= 1600px`) y escala también los términos `vw` de `clamp()` en encabezados con `* var(--fs)`. En pantallas altas (`>= 1440×820` / `>= 1720×940`) puedes subir suavemente la raíz a `17px`/`18px` para que el texto no quede diminuto entre márgenes vacíos.
- **Compactación solo si hace falta en altura baja** (`@media (min-width: 1024px) and (max-height: 830px)`): reglas `html[data-ts="2"]` y `html[data-ts="3"]` que ajustan ligeramente gaps/paddings en portátiles de `768px` de alto (nunca ocultes datos importantes ni encogas en monitores amplios).
- **Criterio de aceptación obligatorio:** a 1366×768, 1440×900 y 1920×1080, para los 4 niveles, cada slide debe cumplir `scrollHeight <= clientHeight` y `scrollWidth <= clientWidth` (cero scroll interno y cero scroll horizontal). En móvil 390×844 y 360×800 a 130 % tampoco debe haber scroll horizontal.
- Si un slide no cabe al 130 %, la solución es compactar espacios o acortar copy; no bajar el tamaño de fuente ni volver al `zoom`.

### 4.4 Navegación, teclado e índice

- Teclas: `←` / `→`, `PageUp` / `PageDown`, `Espacio` (si no hay foco en botón/enlace), `Inicio`, `Fin`, `1`–`9` y `0` para saltar, `O` índice, `F` pantalla completa, `G` glosario, `+` / `−` tamaño de texto, `Esc` cierra overlays.
- **Atajos visibles siempre en escritorio (`>= 1024px`)**: no escondas los atajos únicamente dentro del modal de Índice; muéstralos de forma permanente junto al HUD inferior en `<aside class="kbd-bar left">` y `<aside class="kbd-bar right">` con píldoras `<kbd>`. Oculta sub-etiquetas secundarias (`.kbd-long`) por debajo de `1260px` para garantizar margen libre con `.hud` en `1024px`, `1366px`, `1440px` y `1920px`.
- Swipe táctil horizontal (`touchstart`/`touchend`, umbral ~64 px, ignorar si empieza en input/button/a).
- Deep link con hash (`#s5`) envuelto en `try { history.replaceState(...) } catch {}` (puede fallar en `file://`).
- Transición de slide: clase `.active` + dirección (`enter-back`) con `opacity` y `translateX`; `visibility` para ocultar inactivos; `overflow-y: auto` en `.slide`.
- Scroll al inicio (`s.scrollTop = 0`) al entrar a cada slide.

### 4.5 Glosario + tooltips al hover/focus

Requisitos:
- Array `GLOSSARY` de ~20–30 términos, cada uno con `{ id, term, alt, cat, slide, def, url?, urlLabel? }`; categorías `Herramientas`, `Modelo`, `Agentes`, `Evaluación`, `Precios y API` (o equivalentes del tema). Definiciones en español simple, con analogía cotidiana y sin infantilizar.
- **Referencias externas obligatorias para apps, suscripciones, tecnologías y herramientas:** siempre que se mencionen herramientas, suscripciones, frameworks o tecnologías (ej. OpenCode Go, Herdr, MCP, Claude Code, Codex, Gemini, Trycua), inclúyelas en el `GLOSSARY` con su enlace oficial (`url` + `urlLabel`) renderizado dentro del ítem (`target="_blank" rel="noopener"`), engánchalas inline con `data-term` para hover/tap y deja acceso directo en la sección de fuentes/herramientas al cierre para que el lector pueda entrar a ver la info.
- **Dos formas de enganche inline** (siempre `type="button"`): `<button class="term" data-term="id">texto</button>` y tarjetas `.gloss-card[data-term]` (solo spans dentro del button).
- **Hover/focus y 1er tap táctil → tooltip flotante** `#termTip` (`position: fixed`, z-index alto, `pointer-events: none` oculto y `pointer-events: auto` cuando `.show`, máx ~330px, borde liquen, título serif, botón discreto cerrar `✕` `#termTipClose`, definición sans y pie con botón **`Abrir en glosario →`** `#termTipGo`, manteniendo textos y botones `>= 11.5px`). Se posiciona con `getBoundingClientRect()` (**reseteando `left: "10px"; top: "0px"` antes de medir `offsetWidth`/`offsetHeight`** para que un tooltip cerca del borde derecho no se encoja antes de hacer clamp) anclado de forma segura entre `.topbar` y `.hud` (arriba si cabe, abajo si no, con clamp vertical y horizontal dentro del viewport). Añade `aria-describedby="termTip"` al disparador y quítalo al ocultar. Ocúltalo en scroll (fuera del tooltip), resize, cambio de slide, toque fuera y `Escape`.
- **Escritorio vs móvil/táctil (obligatorio):**
  - En escritorio (mouse/teclado): hover o `focus` muestra `#termTip` (ignorando eventos sintéticos tras un toque y dando ~160 ms al `pointerout` para cruzar hacia `#termTip` y poder pulsar `#termTipGo` o `#termTipClose`); clic directo sobre `.term`/`gloss-card` o `Enter` abre `#glossary`. Al cerrar `#glossary`, activa una breve ventana `suppressFocusTipUntil` (~250 ms) antes de restaurar el foco para que el tooltip no reaparezca solo.
  - En móvil/táctil (detectado vía `pointerdown` `pointerType === "touch"` / `touchstart`): el **1er tap** abre `#termTip` sin abrir de golpe `#glossary`; tocar `#termTipGo` o hacer **2.º tap** sobre el mismo término abre `#glossary` en `#gl-<id>`; tocar `#termTipClose`, tocar fuera o hacer scroll lo cierra. Suprime `focusin` durante el tap para no disparar doble estado en el 1er toque.
- **Drawer lateral `#glossary`** con `role="dialog"`, backdrop, búsqueda por texto, filtros por categoría, lista filtrada, resaltado temporal (`gl-hit`), y botón `Ver en contexto →` con `data-goto="sN"`. En móvil el panel ocupa el 100 %. Foco al buscador al abrir; restaurar foco al cerrar; `Esc` cierra.
- En `slides.md` / interfaz: deja claro que en escritorio hover/focus muestra el tooltip y clic abre el glosario, mientras en celular el 1er tap muestra la definición flotante con acceso al glosario.
- Los términos en el glosario pueden mapear a una slide (`slide: "s8"`), pero si el término no aparece en el deck puedes omitir `slide`.

**CSS del término:**
```css
.term {
  display: inline; background: none; border: 0; padding: 0; margin: 0; font: inherit; color: inherit;
  border-bottom: 1px dashed rgba(141, 184, 154, 0.65); cursor: help;
}
.term:hover, .term:focus-visible { color: var(--lichen); border-bottom-color: var(--lichen); background: rgba(109, 152, 123, 0.12); }
```

**Gotcha importante:** si el término va dentro de un contenedor `display: flex` (callout, banner, fila), envuelve TODO el texto en un único `<span>`; si no, los nodos de texto se vuelven ítems flex separados y el layout se rompe.

### 4.6 Interacciones reutilizables (probadas)

1. **Contadores animados (`data-count`):** en cifras con `data-count`, `data-dec`, `data-prefix`, `data-suffix`; función `animateCounts(root)` con `requestAnimationFrame` (easing cúbico, ~950 ms), se llama al entrar a la slide y tras re-render. Respeta `prefers-reduced-motion`.
2. **Barras comparativas:** dos barras 1017 (ámbar) y 1214 (liquen) con `--w` y animación `grow`; filas `button.bench-row` que actualizan un panel de detalle (`aria-live="polite"`) con delta, %, múltiplo, puesto y líder; toggle puntos / % con `.rel-mode`. Escala 0–100 uniforme para no mentir con la longitud.
3. **Simulador de pasos (cola vs paralelo / merge vs rebase):** dos carriles `.lane.old` / `.lane.new` con bloques `.simseg` posicionados con `--s`/`--e` sobre una escala `/600`; `requestAnimationFrame` mueve un `.playhead`, activa `.on`/`.done`, marca `.finished`, y un `.saved-zone` muestra el ahorro ilustrativo. Auto-ejecuta una vez al entrar (`setTimeout`), cancela y resetea al salir. Texto obligatorio: "animación inventada/ilustrativa; no es una medición oficial".
4. **Perilla / dial (thinking, nivel de riesgo, etc.):** `input[type=range]` 0–100 + 4 presets (`data-think="off|low|high|max"`); calcula zona (`zoneFor(v)`), actualiza número grande, nombre, badge por defecto, 3 barras `.meter` (esfuerzo, tiempo/tokens, ayuda) con `--w`, tip dinámico y tarjeta activa. Etiqueta las barras como "ilustrativas, no oficiales".
5. **Recetas con tabs:** `#recipeTabs` (`data-recipe`) re-renderiza `<pre class="code-block"><code>` con resaltado ligero (comentarios `.c-cm`, strings `.c-st`, escape de HTML) + caja "Ejemplo de tarea" + "¿Por qué?" + nota de API. Recetas típicas: apagado / low / high / max.
6. **Selector "¿Renta o no?" + checklist práctico:** chips con punto de color (`green/yellow/red`), panel de resultado con emoji, título, pill de veredicto, "por qué" y recomendación, junto a una tarjeta `.rule-card` con checklist interactivo (`#checkList` + `#checkScore` + `#checkFeedback`) para que el lector evalúe si aplica en su propio flujo (y `.ref-row` con enlaces externos oficiales).
7. **Calculadora de coste (opcional):** solo cuando el tema exija números propios de presupuesto/API; si no, enlaza a la página oficial de precios y prioriza el checklist práctico.
8. **Ranking de competencia:** chips por prueba + barras horizontales normalizadas al máximo de la prueba + insight textual ("2.º de 6 · +8.4 pts sobre 1017 · a 3.9 pts del líder…").
9. **Maestro-detalle en escritorio + acordeón en móvil (`#s2`):** mismo helper `flowBodyHtml(f)` alimenta `#flowDetail` (`>= 700px`) y `.fn-body` (`< 700px`), alternando `aria-pressed` / `aria-expanded` y desplazando con `ensureVisibleInSlide()` al expandir en teléfono.

### 4.7 Animaciones y accesibilidad

- `.reveal` con `animation: rise .62s var(--ease) both` y delays `--d` (0–6, 60–70 ms entre elementos).
- Hover suave en tarjetas (`translateY(-3px)` + borde liquen), nunca en animaciones que muevan layout.
- `@media (prefers-reduced-motion: reduce)`: desactiva animaciones/transiciones/transformaciones y deja `.reveal { opacity: 1 }`.
- Foco visible: `:focus-visible { outline: 2px solid var(--lichen); outline-offset: 3px; }`.
- Iconos emoji en squares de ~34–70 px con fondo `--moss-soft`; no abuses de emojis dentro de párrafos.
- Usa `role="dialog"`, `aria-modal`, `aria-hidden` en overlays, `aria-live="polite"` en paneles que cambian, `aria-pressed` en toggles.

---

## 5. Carrusel LinkedIn 4:5 (1080×1350) + PDF

> **Nota:** si el pedido es solo un carrusel de slides (tutorial con capturas o editorial con gráficos CSS), el runbook dedicado es `.agents/skills/linkedin-slides-carousel/SKILL.md` (incluye plantilla base, patrones de slide, exportación y ejemplo con otro tema). Esta sección resume lo esencial cuando el carrusel acompaña a una presentación interactiva.

Misma identidad, mucho más visual y aireado. **9 slides** es un buen número; deriva directamente de la presentación (portada, concepto, datos, mecanismo, capacidad, configuración, semáforo/sweet spot, precio, cierre).

### Reglas de composición
- Lienzo `.slide { width: 1080px; height: 1350px; padding: 64px 76px 48px; display: flex; flex-direction: column; overflow: hidden; position: relative; }` con los mismos glows + líneas verticales.
- `.top`: kicker mono (20px, tracking 0.2em, moss) + badge pill con punto verde (18px). `.foot` con `margin-top: auto`, borde superior, `Luis Izquierdo · Senior Software Engineer` (22px) + `01/09` mono (19px). Pie literal obligatorio.
- Escala tipográfica sobre 1080px:
  - `h1.cover-title`: 86–92px serif, line-height 1.04.
  - `h2.title`: 64px serif, line-height 1.07.
  - `.lead`: 30–32px, line-height 1.48.
  - Cuerpo/tarjetas: 25–28px; títulos de tarjeta 33–41px serif.
  - Cifras grandes: 44–102px serif.
  - Etiquetas/badges: 16–22px mono.
  - Notas al pie: mínimo 19–21px; si puedes 22px.
- **Aire:** cada slide debe dejar entre ~45 y 140px libres entre el último bloque de contenido y el borde superior del pie. Mide `footerTop - max(contentBottom)` en QA; si es < 40px, compacta o recorta; si es > 150px, aumenta márgenes/espaciados o agrega una línea útil (nunca relleno vacío).
- **Más gráfico, menos párrafo:** barras dobles, tarjetas con cifras, diagramas de bloques (carriles antes/ahora), línea de posiciones con marcadores, perilla con ticks, semáforo en bandas de color, tarjetas de precio con números gigantes, chips de especificaciones.
- Reutiliza los roles de color: verde = propuesta/nuevo/renta; ámbar = antes/depende/cuidado; terracota = aquí no.
- El guion de cada carrusel debe quedar tabulado en `slides.md` (slide, idea, visual).
- Para ver la pieza en pantalla: `.deck { display:flex; flex-direction:column; align-items:center; gap:40px; padding:40px 0; }` sobre `#080a09`.
- Para imprimir/exportar:

```css
@media print {
  @page { size: 1080px 1350px; margin: 0; }
  html, body { background: #0f1211; width: 1080px; }
  .deck { display: block; padding: 0; gap: 0; }
  .slide { margin: 0; box-shadow: none; break-after: page; page-break-after: always; break-inside: avoid; }
  .slide:last-child { break-after: auto; page-break-after: auto; }
}
```

- Exporta el PDF con Playwright/Edge headless: `page.pdf({ path, width: '1080px', height: '1350px', printBackground: true, preferCSSPageSize: true, margin: 0 })` tras `page.emulateMedia({ media: 'print' })`. Verifica que el número de páginas coincida con el de slides (9) y que `MediaBox` sea ~810×1013 pt (equivale a 1080×1350 px).

### Mapa típico de 9 slides de carrusel
1. **Portada:** gancho personal + tarjetas `antes → después` + 3 cifras clave + "Desliza →" (opcional).
2. **Qué es en 30 s:** 4 tarjetas con icono, título serif y una frase (cerebro/manos/cuerpo/bolsillo o equivalente del tema).
3. **Los datos:** panel destacado con el mayor salto (×4.1) + 3–4 filas con barras y deltas; nota de fuente al pie.
4. **Mecanismo:** diagrama de bloques antes/ahora (o A vs B) + 3 cajas de resultado + frase símil.
5. **Capacidad / caso estrella:** números gigantes `antes → después`, escala visual, 4 pasos y aviso de requisitos; chips de compatibilidad.
6. **Configuración / perilla:** perilla 0–100 con 4 atajos + 4 tarjetas de una línea cada uno + regla de oro + línea de API en mono.
7. **¿Renta o no?:** 3 bandas semáforo (Renta / Depende / Aquí no) con 2 viñetas cada una + banner Sweet spot + nota.
8. **Precio / ficha:** 2 tarjetas de precio grande, fila valle −50 % / mismo nombre, tarjeta de API mono, 3 chips de ahorro, chips de specs + nota de fuente.
9. **Cierre:** 3 veredictos (✓ / ≈ / !) + caja CTA con pregunta + frase de cierre personal + fuentes breves.

---

## 6. Registro en el repo (flujo editorial)

1. **Carpeta:** `content/drafts/<slug>/` mientras es borrador (al publicar se mueve a `content/published/YYYY-MM-<slug>/`).
2. **Archivos:** `slides.md`, `assets/slides.html`, `assets/carrusel.html`, `assets/carrusel.pdf` (los tres últimos solo si aplican).
3. **Frontmatter de `slides.md`:**

```yaml
---
title: "..."
series: "..."
status: draft
format: "presentacion-interactiva-html + linkedin-carousel"
style: "verde-grafito"
style_tokens: "content/styles/verde-grafito.css"
style_variant: "deck-interactivo-16-9 / carrusel-4-5"
author: "Luis Izquierdo"
role: "Senior Software Engineer"
created_at: "YYYY-MM-DD"
updated_at: "YYYY-MM-DD"
assets: "assets/slides.html"
carousel_html: "assets/carrusel.html"
carousel_pdf: "assets/carrusel.pdf"
tags: [ ... ]
sources: [ "https://..." ]
---
```

4. **Contenido de `slides.md`:** intro, entregables, tabla del carrusel (slide/idea/visual), guion de diapositivas interactivas, interacciones y accesibilidad, glosario, resumen de configuración (thinking/recetas), datos y matices (caveats), estilos usados.
5. **`content/IDEAS.md`:** agregar entrada en «En progreso» con enlace a la carpeta y resumen de entregables.
6. **`content/styles/README.md`:** si estrenas variante o cambias tokens, regístralo en la tabla y en las reglas. No dupliques tokens: actualiza `content/styles/verde-grafito.css` (canónico) y las piezas que lo copian embebido.
7. **No tocar** `data/activity.json`, `perfil-luis-izquierdo.html` ni build del portfolio mientras la pieza no se publique en LinkedIn. Al publicar: mover carpeta, actualizar frontmatter (`status: published`, `published_at`, `linkedin_url`), agregar entrada en `data/activity.json` con `thumbnail` 16:9 y `mediaBadge`, y ejecutar `python scripts/build_standalone.py`.
8. **No hacer commits** salvo que el usuario lo pida explícitamente en el mensaje actual.

---

## 7. QA antes de entregar

Usa un navegador Chromium/Edge headless vía `playwright-core` (ver scripts y detalles en `references/qa-playbook.md`). Mínimo obligatorio:

- [ ] Sin errores de consola ni `pageerror` en escritorio y móvil.
- [ ] **Escritorio 1366×768, 1440×900 y 1920×1080:** a 100 %, 110 %, 120 % y 130 %, todas las slides con `scrollHeight <= clientHeight` y `scrollWidth <= clientWidth`; `.kbd-bar` y `.hud` sin solapamiento.
- [ ] **Legibilidad mínima y respuesta real a `--fs`:** ningún texto visible en escritorio menor a ~`11.5 px` (incluidos `.topbar`, `.counter` y `.kbd-bar`), y el `fontSize` computado debe crecer de 100 % a 130 % tanto en slide como en barras de instrucciones.
- [ ] **Móvil 390×844 y 360×800 (`hasTouch: true`):** sin scroll horizontal (`docW <= viewport`, `slide.scrollWidth <= clientWidth`) a 130 % por defecto (y 100 %); topbar y HUD caben en una línea; acordeón de `#s2` expande/colapsa limpio.
- [ ] Interacciones: maestro-detalle/acordeón, tabs, benchmark, simulador (termina en estado `finished`), perilla, recetas, selector de casos, checklist/calculadora, ranking, copiar API, índice, pantalla completa.
- [ ] Glosario: en escritorio, hover muestra `#termTip` con `#termTipGo` alcanzable al pasar el mouse y clic abre `#glossary`; en móvil (`hasTouch: true`), 1er tap (incluso dentro del acordeón de `#s2`) abre `#termTip` sin abrir `#glossary`, y `#termTipGo` o 2.º tap abre `#glossary`; al cerrar `#glossary`, `#termTip` no reaparece solo; búsqueda, filtros, `Esc` y `Ver en contexto` funcionan.
- [ ] Todos los `data-term` existen en `GLOSSARY`; los `data-goto` apuntan a IDs de slide existentes.
- [ ] **Carrusel:** cada slide mide 1080×1350, `scrollHeight = 1350`, `footerTop - contentBottom >= 45px` (revisa también > 150px para equilibrar), sin errores, y PDF con exactamente tantas páginas como slides.
- [ ] Revisión visual con capturas de cada slide (escritorio, móvil y carrusel): sin solapamientos, sin palabras cortadas, sin líneas huérfanas feas, sin emojis rotos.
- [ ] Copy: sin "para niños"/infantilización, sin voseo ni españolismos, con matices de datos y fuentes actualizadas.
- [ ] `clayforge-3d` u otros repos ajenos no quedan con copias sueltas de la pieza.

---

## 8. Errores conocidos y cómo evitarlos (aprendidos en la iteración)

| Síntoma | Causa | Solución |
| --- | --- | --- |
| Al agrandar texto se deforma o se encoge el contenedor en escritorio | `zoom`, `transform: scale` o `max-width: calc(base / var(--fs))` | Escalar tipografía con `rem` y `vw * var(--fs)`, y ensanchar `.slide__inner` con `min(calc(1420px * var(--fs)), 96vw)` + compactación solo en `max-height: 830px` |
| Texto del slide cortado o tapado por el HUD | scroll dentro del slide sin reservar espacio | Deck entre topbar y HUD (`top/bottom`), padding inferior correcto en móvil |
| Término del glosario rompe layout | nodos de texto sueltos dentro de `display:flex` | envolver el texto en un `<span>` |
| Control segmentado "Puntos / %" se ve como bloques superpuestos | colisión de clase `.seg` con los segmentos del simulador | prefijar clases por componente (`.simseg`) |
| Código en línea genera scroll horizontal en móvil | `white-space: nowrap` en `code` | `white-space: normal; overflow-wrap: anywhere` dentro de párrafos/notas |
| Hover tooltip choca con tap móvil o abre el drawer de golpe | `pointerover`/`focusin` y `click` compiten en táctil | Ignorar `touch` en hover/focusin; 1er tap abre `#termTip` con `#termTipGo` y `#termTipClose`; 2.º tap o `#termTipGo` abre `#glossary` |
| `#termTip` se encoge junto al borde derecho o reaparece al cerrar glosario | se midió `offsetWidth` anclado a la derecha o `focus` disparó tooltip tras cerrar | Resetear `left: "10px"; top: "0px"` antes de medir; activar `suppressFocusTipUntil` en `closeGlossary()` |
| `<button>` anidado dentro de `<button>` en acordeón móvil | poner `<button data-term>` dentro de la tarjeta botón | Usar `<article class="flow-item">` con `<button class="flow-node">` y hermano `<div class="fn-body">` |
| Barra de atajos `.kbd-bar` o `.topbar` ilegible (10–11 px) o choca con `.hud` | fuente fija en `px` pequeños sin `.kbd-long` responsive | Usar `clamp(minPx, rem, maxPx)` (`>= 11.5 px`), escalar `kbd` con `em` y mostrar `.kbd-long` desde `>= 1260 px` |
| `.vs-badge` tapa texto o `.seg` se apila mal en `< 700 px` | posicionamiento absoluto o anchos estrechos heredados de escritorio | Dejar `.vs-badge` en flujo estático y dar `flex`/`grid` completo a controles en móvil |
| Slide "no cabe" al 130 % | demasiado texto o padding para el presupuesto vertical | compactar espacios por nivel y recortar copy; nunca reducir fuente por debajo de lo legible ni usar zoom |
| Datos presentados como verdad absoluta | benchmarks del fabricante / benchmarks privados | nota visible: "cifras autoevaluadas", "set privado", "sin réplica independiente" |
| Símil "para niños" molesta al lector | tono infantilizante | hablar en simple y directo para adultos; analogías sin etiqueta infantil |
| Animación de "más rápido" presenta cifra inventada | no hay dato oficial | rotular "animación ilustrativa / barras no oficiales" y no publicar speed-ups inventados |
| Commit accidental | flujo de publish.sh | no ejecutar publish/commit sin pedido explícito del usuario |

---

## 9. Checklist de arranque para un tema nuevo

1. Definir audiencia, tesis y 3–4 cifras/frases que deben recordarse.
2. Investigar y guardar fuentes + caveats (fechas, versión, quién corrió las pruebas).
3. Escribir `slides.md` con frontmatter, enfoque personal (rol en flujo real, sin tono vendedor), guion de 10–13 slides y mapa de 9 slides del carrusel.
4. Armar `assets/slides.html`: tokens → layout mobile-first → secciones → interacciones → glosario → teclado/overlays.
5. Armar `assets/carrusel.html`: mismas ideas, más gráfico y aireado; exportar `carrusel.pdf`.
6. QA automatizado + capturas; corregir overflow y copy.
7. Registrar `content/IDEAS.md`, `content/styles/README.md` si hay variante, y `AGENTS.md` si cambia el flujo.
8. Reportar rutas finales, decisiones y pendientes; no commitear sin pedirlo.

Para ver el flujo completo aplicado a otro tema (Git: ramas, merge y rebase), abre `examples/ejemplo-otro-tema.md`.
