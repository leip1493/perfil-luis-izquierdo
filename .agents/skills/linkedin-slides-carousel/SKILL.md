---
name: linkedin-slides-carousel
description: >-
  Use this skill when creating, adapting, or reviewing a LinkedIn slide
  carousel for Luis Izquierdo: vertical 4:5 slides (1080×1350 px) in verde
  grafito style, exportable to PDF. Covers both tutorial/case-study carousels
  with real screenshots and editorial/data-driven carousels with CSS graphics,
  including copy and tone, slide patterns, mobile legibility, PDF export, QA
  and registration in content/ and content/styles/.
---

# Carrusel de slides para LinkedIn (4:5 · verde grafito)

Runbook para diseñar y construir un carrusel de slides para LinkedIn, en español, con la identidad visual **verde grafito** y la voz editorial de Luis. Sirve tanto para tutoriales paso a paso con capturas como para piezas de análisis con gráficos hechos en CSS.

## Implementaciones de referencia en el repo (leer antes de crear)

| Referencia | Ruta | Qué aporta |
| --- | --- | --- |
| **Base tutorial (publicada)** | `content/published/2026-11-app-super-sheets-parte-2/assets/slides.html` (+ `slides.pdf`) | Plantilla original de carrusel 4:5: 7 slides, pasos con capturas reales, `takeaway`, `note`, `bridge`, `cta`, `foot`, exportable a PDF. Es la base histórica del estilo. |
| **Guion mobile-first (borrador)** | `content/drafts/app-super-sheets-parte-3/slides.md` | Formato de guion slide a slide (Badge / Titular / Texto / Visual / Cierre / Pie) y regla de legibilidad móvil. |
| **Editorial gráfico (nuevo)** | `content/drafts/deepseek-flash-1214-vs-1017/assets/carrusel.html` (+ `carrusel.pdf`) | Carrusel 9 slides basado en datos y gráficos CSS: barras, carriles antes/después, perilla, semáforo, tarjetas de precio. Sin capturas. |
| **Tokens canónicos** | `content/styles/verde-grafito.css` y `content/styles/README.md` | Paleta, tipografías, radios y registro de variantes. |
| **Plantilla mínima** | `templates/carrusel-base.html` (en esta skill) | Esqueleto autocontenido con 3 slides de ejemplo y reglas `@page` listas para copiar. |
| **Tema de ejemplo** | `examples/ejemplo-otro-tema.md` (en esta skill) | Carrusel tutorial completo «GitHub Actions: tu primer CI en 10 minutos». |
| **QA y exportación** | `references/qa-export.md` (en esta skill) | Scripts de medición, capturas y PDF con Edge/Playwright. |

Habilidades relacionadas:
- `html-interactive-presentation` — presentación HTML 16:9 interactiva; comparte tokens, tono y QA.
- `linkedin-video-production` — videos técnicos con HyperFrames (si el carrusel lleva video complementario).

---

## 1. Elegir el modo del carrusel

Antes de escribir una sola slide, decide el modo según el objetivo:

### Modo A · Tutorial / caso práctico (screenshots primero)
Ideal para "cómo hice X paso a paso", series numeradas, herramientas, apps.
- **Estructura típica (7–9 slides):** Portada con el resultado visible → contexto/punto de partida → Paso 1 → Paso 2 → Paso 3 (prompt/código) → Paso 4 → resultado o puente a Parte N → cierre con recap y CTA.
- **Visual:** capturas reales de pantalla (recortadas/zoom a lo importante), tarjetas de prompt, chips de archivos, `takeaway` por slide ("En una frase").
- **Ritmo:** 1 paso por slide, verbo en imperativo suave ("Crea tu hoja", "Pide el código", "Publica tu app").
- **Referencia:** `content/published/2026-11-app-super-sheets-parte-2/assets/slides.html`.

### Modo B · Editorial / análisis (gráficos CSS primero)
Ideal para comparar versiones/herramientas, explicar un cambio o una decisión técnica.
- **Estructura típica (9 slides):** Portada gancho → qué es en 30 s → datos/boletín → mecanismo → capacidad/caso → perilla/semáforo → precio/ficha → versus/otras opciones → cierre en una servilleta.
- **Visual:** gráficos 100 % CSS (barras dobles, diagramas de bloques, dial, semáforo, tarjetas de precio, chips de especificaciones). Sin capturas externas.
- **Referencia:** `content/drafts/deepseek-flash-1214-vs-1017/assets/carrusel.html`.

### Modo híbrido
Tutorial con una o dos slides de datos/gráficos propios (p. ej. antes/después) y el resto con capturas. Mantén una sola lógica visual: no mezcles capturas saturadas con diapositivas vacías.

**Regla común:** un carrusel se lee en el teléfono, deslizando rápido. Si una slide no se entiende en **3 segundos**, sobra texto o falta jerarquía.

---

## 2. Identidad visual verde grafito

Tokens en `content/styles/verde-grafito.css`. Si estrenas variante, actualízala en `content/styles/README.md`.

```css
:root {
  --bg: #0f1211;            --bg-deep: #080a09;
  --surface: #151918;       --card: #191e1c;       --card-hi: #1f2623;
  --ink: #edf1ee;           --ink-soft: #c5cec8;
  --muted: #8f9b94;         --dim: #6f7b74;
  --forest: #214a36;        --forest-border: #386e54;
  --moss: #6d987b;          --lichen: #8db89a;
  --moss-soft: rgba(109, 152, 123, 0.14);
  --amber: #d8b374;         --amber-deep: #9d7745;
  --amber-soft: rgba(216, 179, 116, 0.12);
  --amber-border: rgba(216, 179, 116, 0.34);
  --line: rgba(237, 241, 238, 0.09);
  --line-strong: rgba(237, 241, 238, 0.18);
  --font-serif: "Iowan Old Style", Palatino, "Palatino Linotype", "Book Antiqua", Georgia, serif;
  --font-sans: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue", "Segoe UI", sans-serif;
  --font-mono: "SF Mono", ui-monospace, "Cascadia Code", Menlo, Consolas, monospace;
}
```

- **Fondo:** `#0f1211` + dos halos radiales verdes (`rgba(56,110,84,.22)` arriba derecha; `rgba(109,152,123,.10)` abajo izquierda) + textura de líneas verticales finas cada 96 px (`rgba(237,241,238,.028)`).
- **Rol de color:** liquen/musgo = nuevo, recomendado, positivo; ámbar = antes/depende/cuidado; terracota (`#d98b80`) = "aquí no"/riesgo. Prohibido azul/cyan/violeta como acento principal.
- **Tipografía:**
  - Títulos y cifras grandes: serif peso 400, tracking negativo (-0.02em a -0.035em), `text-wrap: balance`; énfasis en *itálica* `--lichen` (`.accent`).
  - Cuerpo: sans del sistema, `--ink-soft`.
  - Kickers, badges, etiquetas, código y numeración: mono uppercase con tracking 0.1–0.2em, `--moss` / `--lichen`.
- **Tarjetas:** `linear-gradient(180deg, rgba(27,32,30,.96), rgba(21,25,24,.98))`, borde `1px solid var(--line)`, radio 18–24 px, sombra suave. Sin glassmorphism azul ni degradados multicolor.
- **Firma en cada slide:** pie con `Luis Izquierdo · Senior Software Engineer` a la izquierda y `NN/0N` en mono a la derecha; borde superior fino. Arriba: kicker a la izquierda + badge tipo píldora con punto verde a la derecha.

---

## 3. Lienzo, retícula y legibilidad móvil

- **Lienzo:** `1080 × 1350 px` por slide (4:5), `overflow: hidden`.
- **Padding base:** `64px 76px 48px` (nuevo) o `62px 76px 54px` (base tutorial). Ancho útil de contenido: **928 px**.
- **Estructura vertical:** `.top` (kicker + badge) → título → lead → bloques visuales → [nota/takeaway] → `.foot` con `margin-top: auto`. Usa flex en columna para que el pie siempre quede abajo.
- **Tamaños mínimos en 1080×1350** (prioridad: lectura en teléfono):
  - Cuerpo, tarjetas y bullets: **24–32 px** (nunca menos de ~22 px salvo notas muy breves).
  - Etiquetas, badges, kickers y labels mono: **18–22 px**.
  - Pie y notas al pie: **20–24 px** / mínimo 19–20 px.
  - Títulos de slide: **60–68 px**; portada: **86–92 px**.
  - Cifras grandes: **44–102 px** serif.
- **Menos texto por slide:** 1 idea fuerte, 2–4 bloques visuales, frases de 1–2 líneas. Si una slide necesita 3 párrafos, conviértela en dos o en gráfico.
- **Aire obligatorio:** entre el último bloque de contenido y el borde superior del pie deben quedar **~45–140 px** libres. Si quedan menos de 40 px, hay sensación de apretado: recorta copy o compacta; si quedan más de 150 px, sube jerarquía/espaciados o agrega una línea útil (nunca relleno vacío).
- **Prueba de teléfono:** mira cada captura al ~36–40 % de su tamaño (≈ 400 px de ancho). Si no se lee sin hacer zoom, sube tamaño o quita texto.
- **No** uses `zoom`/`transform: scale` para "que quepa": ajusta contenido y jerarquía. El carrusel es estático; no necesita controles de tamaño de texto.

---

## 4. Biblioteca de patrones de slide (CSS reutilizable)

Puedes copiar el esqueleto de `templates/carrusel-base.html` y las clases de las dos referencias. Patrones probados:

### 4.1 Cabecera y pie (todas las slides)
```html
<div class="top">
  <span class="kicker">03 · El boletín</span>
  <span class="badge"><span class="dot"></span>1017 vs 1214</span>
</div>
...
<footer class="foot">
  <span class="who"><b>Luis Izquierdo</b><span class="sep">·</span>Senior Software Engineer</span>
  <span class="page">03/09</span>
</footer>
```
```css
.slide { width: 1080px; height: 1350px; display: flex; flex-direction: column; padding: 64px 76px 48px; position: relative; overflow: hidden; }
.top { display: flex; justify-content: space-between; align-items: center; min-height: 40px; gap: 24px; }
.kicker { font-family: var(--font-mono); font-size: 20px; letter-spacing: .2em; text-transform: uppercase; color: var(--moss); }
.badge { display: inline-flex; align-items: center; gap: 10px; padding: 9px 16px; border-radius: 999px; border: 1px solid rgba(109,152,123,.32); background: rgba(33,74,54,.26); font-family: var(--font-mono); font-size: 18px; letter-spacing: .13em; text-transform: uppercase; color: var(--ink-soft); white-space: nowrap; }
.badge .dot { width: 8px; height: 8px; border-radius: 50%; background: #7fc096; box-shadow: 0 0 0 4px rgba(127,192,150,.16); }
.foot { margin-top: auto; padding-top: 20px; border-top: 1px solid var(--line); display: flex; justify-content: space-between; align-items: center; font-size: 22px; color: var(--muted); }
.foot .who b { color: var(--ink); font-weight: 600; }
.foot .page { font-family: var(--font-mono); font-size: 19px; letter-spacing: .14em; color: var(--moss); }
```

### 4.2 Portada
- Estructura: kicker + badge → etiqueta opcional → `h1.cover-title` (86–92px, con acento itálico) → lead/cover-sub (30–32px) → visual (duelo `antes → después`, captura del resultado o diagrama) → 3 chips/cifras → pie.
- Dos sabores validados:
  - **Tutorial:** chips de stack + captura real del resultado dentro de `.cover-stage` con caption ("El resultado: …").
  - **Editorial:** dos tarjetas `ver-card old / new` con número grande + flecha central + 3 cifras clave (`.cs`), y opcional línea "Desliza → …".

### 4.3 Paso tutorial (Modo A)
- Título (h2 64px) + lead de una frase + `note` con tick (`✓`/`→`/emoji) + captura enmarcada + `takeaway` ("En una frase" o "Por qué importa") + pie.
- Capturas: `.shot { border-radius: 14–22px; border: 1px solid var(--line-strong); overflow: hidden; background: #0b0e0d; box-shadow: 0 26px 60px -28px rgba(0,0,0,.75); }`. Para enfocar una zona: `img { width: 125%–147%; max-width: none; }` dentro de un contenedor con `height` fija y `object-fit: cover`, o recorta la imagen antes de incrustarla. Texto dentro de la captura debe leerse en teléfono; si no, haz zoom a la zona clave.
- `takeaway`: tarjeta con etiqueta mono arriba ("En una frase" / "Por qué importa") y frase de 2 líneas con negritas quirúrgicas.
- `note`: línea auxiliar con tick verde; útil para "sin datos, pídele a la IA…".
- `bridge`: bloque destacado que conecta con la próxima parte de la serie.
- `cta`: pregunta final en serif, separada por borde superior.

### 4.4 Tarjeta de prompt / código / archivos
- `.prompt-card`: cabecera con tag mono + "copiar y pegar"; cuerpo con párrafos, chips de columnas/valores y lista de requisitos. Fondo oscuro con borde; chips en `--lichen`/`--amber`.
- Bloque de código: `.code-block` fondo `#0b0f0d`, borde `--line`, radio 14–18px, mono 24–28px, `white-space: pre-wrap; overflow-wrap: anywhere` (nunca scroll horizontal), comentarios en `--muted`, strings en ámbar, keywords en lichen.
- `.file-rows`: filas con nombre de archivo en mono (`.gs` ámbar, `.html` lichen) y descripción corta.

### 4.5 Datos / boletín
- Panel destacado: kicker mono, nombre, dos barras (antes ámbar / después liquen) y cifra gigante (×4.1) a un lado con separador vertical.
- Filas de comparación: `grid-template-columns: 300px 1fr 164px`, nombre 29px + tag 21px, dos barras finas (13px) con valores 24–27px, delta serif 38px en liquen + % en mono.
- Nota de fuente 20–21px con los caveats (autoevaluado, set privado, offline, sin réplica independiente).

### 4.6 Diagrama de bloques / carriles antes vs después
- Dos tarjetas-carril (`old` con borde/tinte ámbar, `new` con tinte verde y borde musgo): cabecera con nombre serif 34–38px + meta mono; fila de bloques `.blk` de ~82–96px de alto y 25–27px de texto.
- Colores: herramientas/antes ámbar; herramientas/nuevo verde; `espera` rayado terracota con borde punteado; `respuesta` verde; `pensar` gris translúcido.
- Grupo paralelo: contenedor con borde musgo y 3 bloques apilados.
- Fila de resultado con 3 cajas (`3 → 1`, `3 → 1`, `≈ igual`) + frase símil en serif itálica + nota "ilustración conceptual".

### 4.7 Capacidad / score + pasos + aviso
- Panel de score: dos números serif enormes (92–102px) con etiqueta mono arriba, flecha central, rank a la derecha; debajo una línea de posiciones 65–90 con marcadores y etiquetas alternadas arriba/abajo (evita solapamiento).
- Fila de 4 pasos con número mono lichen + título 26–28px.
- Aviso ámbar: icono `!` en círculo + frase "No es magia: …" con negrita.
- Chips de compatibilidad en pills.

### 4.8 Perilla / dial de configuración
- Panel con etiqueta mono, preset actual en mono lichen, cifra grande (75/100) a la izquierda, barra con relleno y knob (38–42px) a la derecha, 4 ticks posicionados al 0/50/75/100 % con nombre y valor.
- 4 tarjetas (2×2) con título serif 33–35px + badge mono + ejemplo de una línea; la tarjeta recomendada con borde liquen y fondo musgo suave.
- Línea de API en mono debajo de la barra y regla de oro en callout verde.

### 4.9 Semáforo "¿Renta o no?" + sweet spot
- Tres bandas (`green`, `yellow`, `red`) en tarjetas apiladas: etiqueta lateral de ~214px con punto de color y palabra (RENTA / DEPENDE / AQUÍ NO) + 1–2 bullets por banda (27px).
- Banner sweet spot con icono y etiqueta mono "SWEET SPOT" + frase de 2–3 líneas; nota de "recomendación práctica" al pie.

### 4.10 Precio / ficha
- Dos tarjetas de precio con cifra serif 86–96px + unidad pequeña mono + descripción 24px.
- Fila de dos "deals" (valle −50 % / mismo nombre) en ámbar y verde.
- Tarjeta de API con etiqueta mono, código mono 31–34px y nota a la derecha.
- 3 tarjetas de ahorro + chips de especificaciones (mono 18–19px). Nota de horario/fuente.

### 4.11 Cierre
- Título "¿Vale la pena? En una servilleta." + lead de 2 líneas.
- 3 filas veredicto con icono (`✓`, `≈`, `!`) en cuadro de color, título serif 35px y explicación 26px.
- Caja CTA en serif 34px con pregunta abierta en itálica liquen.
- Frase personal de cierre + fuentes en 19–20px + pie.

---

## 5. Copy y tono

- **Idioma:** español neutro latinoamericano con **tuteo**; voz de Luis en primera persona, cercana y directa. Nada de voseo ni españolismos (*ordenador*, *móvil* como principal, *vosotros*).
- **Sin humo ni tono de vendedor:** promesas concretas, cifras verificables y criterio de ingeniero desde tu experiencia real (en qué rol usas la herramienta en tu flujo y cómo se compara con lo que la audiencia ya usa hoy). Evita llenar el carrusel con tablas comerciales si basta un enlace en fuentes/primer comentario.
- **Referencias externas ordenadas:** si mencionas apps, suscripciones o herramientas (ej. OpenCode Go, Herdr, GitHub Actions), deja claro dónde consultarlas en fuentes o en el primer comentario del post.
- **Tono simple para adultos:** prohibido el tono/etiqueta "para niños" o infantilizar al lector. Analogías cotidianas (pizzas, fichas, cuaderno, traje de robot) están bien sin anunciarlas como "de niños".
- **Humor:** solo si nace del contexto real (ej. cumpleaños de Luis, "mi primer merge fue un viernes a las 6 p. m."); autoironía suave, nunca chistes forzados.
- **Estructura por slide (para `slides.md`):**
  - **Badge / Kicker:** serie o paso ("Paso 2 de 6", "03 · El boletín").
  - **Titular:** máximo 2 líneas; una sola idea; con acento itálico en 1–2 palabras clave.
  - **Texto / Lead:** 1–2 frases; negritas solo en lo esencial.
  - **Visual:** qué captura, gráfico o diagrama acompaña (si no hay visual claro, la slide no está lista).
  - **Dato clave / Takeaway:** la frase que debe quedar si solo leen esto.
  - **Pie:** autoría + numeración `NN/0N`.
- **Portada:** gancho concreto + qué se llevan + badges de alcance. **Cierre:** recap breve + pregunta abierta para comentarios; si hay enlace, va en el primer comentario (no en la slide).
- **Datos y matices:** si son benchmarks del fabricante, pruebas privadas o estimaciones, incluye una nota visible y honesta. No inventes cifras de rendimiento.
- **CTA:** una sola pregunta, fácil de responder ("¿Cuál fue tu primer…?", "¿En qué punto decides…?").

---

## 6. Capturas y mockups (Modo A)

- Usa capturas reales, recientes y limpias; nada de fotos borrosas ni recortes con texto ilegible. Si la captura tiene letra pequeña, **haz zoom a la zona relevante** (recorte previo o `width: 125–147%` dentro de un contenedor con `overflow: hidden`) y resáltalo con un marco o etiqueta.
- Formato recomendado: PNG/WebP a 2× para que el PDF salga nítido. Redacta/oculta datos sensibles (correos, tokens, nombres de clientes).
- Enmarca las capturas en `.shot` oscuro con borde y sombra; si simulas una ventana de app, puedes construir mockups con CSS (`.win`, barra de título, pestañas) para no depender de imágenes externas.
- Cada imagen lleva `alt` descriptivo de lo que se ve (también sirve para accesibilidad del PDF/HTML).
- En Modo B (editorial) prescinde de capturas: reemplaza por barras, diagramas, dial, semáforo, tarjetas de números. Es más limpio y se ve bien en todos los teléfonos.

---

## 7. Exportación a PDF y publicación

- El HTML del carrusel es autocontenido (`assets/carrusel.html`); en pantalla se muestra en columna centrada con `.deck { gap: 40px; padding: 40px 0; background: #080a09; }`.
- CSS de impresión obligatorio:

```css
@media print {
  @page { size: 1080px 1350px; margin: 0; }
  html, body { background: #0f1211; width: 1080px; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  .deck { display: block; padding: 0; gap: 0; }
  .slide { margin: 0; box-shadow: none; break-after: page; page-break-after: always; break-inside: avoid; }
  .slide:last-child { break-after: auto; page-break-after: auto; }
}
```

- Exporta `assets/carrusel.pdf` con Edge/Chromium headless (Playwright `page.pdf`), `printBackground: true`, `preferCSSPageSize: true`, `margin: 0`. Debe tener **exactamente una página por slide** (p. ej. 9) y `MediaBox ≈ [0 0 810 1013]` (equivale a 1080×1350 px). Ver `references/qa-export.md`.
- En LinkedIn se publica el PDF como documento/carrusel. Si necesitas imágenes sueltas, exporta también PNG por slide con `locator('.slide').nth(i).screenshot()` (1080×1350).
- Al publicar: `status: published`, `published_at`, `linkedin_url`, thumbnail 16:9 para el portfolio si aplica, y `data/activity.json` + `python scripts/build_standalone.py` (ver `AGENTS.md`).

---

## 8. QA antes de entregar

Checklist mínima (scripts y detalle en `references/qa-export.md`):

- [ ] Cada `.slide` mide exactamente **1080×1350** y `scrollHeight === 1350` (nada se desborda).
- [ ] Aire antes del pie: `footerTop - contentBottom` entre **45 y 140 px** en todas las slides (nunca < 40 px).
- [ ] PDF con el mismo número de slides; `MediaBox` correcto; sin páginas en blanco ni saltos de más.
- [ ] Cero errores de consola; todas las imágenes cargan (si usas `file://`, rutas relativas correctas).
- [ ] Revisión visual de cada slide a tamaño real y al ~38 % (simula teléfono): sin cortes, sin solapamientos, sin líneas feas, sin texto diminuto.
- [ ] Copy: tuteo latinoamericano, sin "para niños", sin voseo/españolismos, sin promesas infladas; fuentes y caveats claros.
- [ ] Pie en todas las slides con `Luis Izquierdo · Senior Software Engineer` y numeración `NN/0N` corrida.
- [ ] `slides.md` actualizado con el mapa de slides y frontmatter (`carousel_html`, `carousel_pdf`, `style*`), `content/IDEAS.md` actualizado y `content/styles/README.md` si hay variante nueva.
- [ ] `git status --short` revisado; sin commits ni push salvo pedido explícito.

---

## 9. Registro editorial

1. Carpeta: `content/drafts/<slug>/` (o mover a `content/published/YYYY-MM-<slug>/` al publicar).
2. Archivos: `slides.md`, `assets/carrusel.html`, `assets/carrusel.pdf` (y `assets/slides.html` si además hay presentación interactiva).
3. Frontmatter de `slides.md`:

```yaml
---
title: "..."
series: "..."
status: draft
format: "linkedin-carousel"
style: "verde-grafito"
style_tokens: "content/styles/verde-grafito.css"
style_variant: "carrusel-4-5"
author: "Luis Izquierdo"
role: "Senior Software Engineer"
created_at: "YYYY-MM-DD"
updated_at: "YYYY-MM-DD"
carousel_html: "assets/carrusel.html"
carousel_pdf: "assets/carrusel.pdf"
tags: [ ... ]
sources: [ "https://..." ]
---
```

4. En `slides.md`: tabla/lista por slide (Badge, Titular, Texto, Visual, Takeaway, Pie), paleta/tono usado y fuentes. Si el carrusel sale de una presentación interactiva, deriva el mapa de 9 slides de las ideas principales y elimina detalles que no se leen en el carrusel.
5. Actualiza `content/IDEAS.md` y, si aplica, `content/styles/README.md`. No toques `data/activity.json` ni el portfolio hasta publicar de verdad.

---

## 10. Errores conocidos y cómo evitarlos

| Síntoma | Causa | Solución |
| --- | --- | --- |
| Slide se ve apretada o el pie tapa contenido | demasiado texto o padding insuficiente | 1 idea por slide, recortar copy, medir `gapBeforeFooter` (45–140 px) |
| Texto ilegible en teléfono | fuentes de 14–20 px en cuerpo | cuerpo 24–32px, etiquetas 18–22px, notas ≥ 20–21px; probar al 38 % |
| "Tool A" se parte en dos líneas | bloque demasiado estrecho en diagrama de carriles | reparte `flex` (tools más anchos, esperas más angostas) o reduce padding/fuente del bloque |
| Fila de precio/label se rompe feo | etiqueta y valor largos en una misma línea | apila etiqueta y valor en columna (`flex-direction: column`) |
| PDF sale con página en blanco o cortado | falta `@page` o `break-after` | usa el bloque `@media print` completo y exporta con `preferCSSPageSize` |
| Captura ilegible o diminuta | screenshot completo dentro de 1080px | recorta/zoom a la zona relevante o usa mockup CSS |
| Colores fuera de marca | se coló azul/cyan o blanco puro | usar solo tokens; verde = nuevo, ámbar = antes/depende, terracota = no |
| Tono infantil o voseo | copia descuidada | revisar con checklist de copy; tuteo neutro latinoamericano |
| Piezas desincronizadas (`slides.md` vs HTML) | se edita solo uno | actualizar ambos al cerrar cada iteración |

---

## 11. Arranque rápido para un tema nuevo

1. Definir modo (A tutorial / B editorial / híbrido), objetivo, audiencia y CTA.
2. Escribir en `slides.md` frontmatter + mapa de 9 slides (titular, texto corto, visual, takeaway) + glosario/términos si hay jerga.
3. Copiar `templates/carrusel-base.html` a `content/drafts/<slug>/assets/carrusel.html` y reemplazar tokens/clases por las slides reales (usar como referencia visual las dos implementaciones del repo).
4. Revisar densidad y legibilidad mientras escribes: si no cabe con aire, recorta o parte la slide.
5. Exportar `carrusel.pdf` con el script de `references/qa-export.md`; revisar capturas de las 9 slides.
6. Registrar `slides.md`, `content/IDEAS.md` y `content/styles/README.md` (si aplica); reportar rutas y pendientes sin commitear.

**Ejemplo completo con otro tema (Modo A):** `examples/ejemplo-otro-tema.md` — «GitHub Actions: tu primer CI en 10 minutos».
