# QA playbook — presentación HTML + carrusel

Scripts y chequeos repetibles para validar las piezas antes de entregarlas. No agregues dependencias al repo: instala `playwright-core` en una carpeta temporal (`%TEMP%` o similar) y usa el Edge/Chromium ya instalado en Windows.

## 0. Preparación del entorno (Windows / PowerShell)

```powershell
$qa = "$env:TEMP\deck-qa"
New-Item -ItemType Directory -Force $qa | Out-Null
Set-Location $qa
if (-not (Test-Path package.json)) { npm init -y --silent | Out-Null }
npm install playwright-core@1.66.0 --no-audit --no-fund --silent
$env:NODE_PATH = "$qa\node_modules"
```

Ruta típica de Edge en Windows:
`C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`

Si el equipo tiene Chromium de Playwright, usa su `executablePath`; si no, el de Edge.

---

## 1. Presentación interactiva (`assets/slides.html`)

### 1.1 Chequeo de encaje y tamaño de texto

Criterio de aceptación:
- **1366×768** y **1920×1080**: para los 4 niveles de texto (100/110/120/130 %), cada slide cumple `scrollHeight <= clientHeight` y `scrollWidth <= clientWidth`.
- **390×844** y **360×740**: a 100 % y 130 %, sin scroll horizontal (`docW <= viewport`, `slide.scrollWidth <= clientWidth`). En móvil el scroll vertical dentro de cada slide es normal.
- Cero `pageerror` / errores de consola.

```js
// qa-deck.js  (ejecutar con $env:NODE_PATH apuntando a node_modules de playwright-core)
const { chromium } = require("playwright-core");
const path = require("path");
const fs = require("fs");

const URL_DECK = "file:///C:/dev/perfil-luis-izquierdo/content/drafts/<slug>/assets/slides.html";
const EDGE = "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";
const TOTAL = 13; // ajustar al número de slides
const SHOTS = path.join(__dirname, "shots-deck");
fs.mkdirSync(SHOTS, { recursive: true });
const errors = [];

async function checkViewport(browser, width, height) {
  const ctx = await browser.newContext({ viewport: { width, height } });
  const page = await ctx.newPage();
  page.on("pageerror", (e) => errors.push(`${width}: ${e.message}`));
  page.on("console", (m) => { if (m.type() === "error") errors.push(`${width}: ${m.text()}`); });
  await page.goto(URL_DECK, { waitUntil: "load" });
  await page.waitForTimeout(500);

  // Niveles de texto: 0 = 100%, 1 = 110%, 2 = 120%, 3 = 130%
  for (const level of [0, 1, 2, 3]) {
    if (level > 0) {
      await page.locator("#tsUp").click();
      await page.locator(".dot").nth(0).click();
      await page.waitForTimeout(250);
    }
    const bad = [];
    for (let i = 0; i < TOTAL; i++) {
      if (i > 0) await page.keyboard.press("ArrowRight");
      // Slides con simulador/auto-play necesitan ~4.5 s; el resto ~350 ms
      await page.waitForTimeout(i === 5 ? 4500 : 350);
      const r = await page.evaluate(() => {
        const s = document.querySelector(".slide.active");
        return { id: s.id, over: s.scrollHeight - s.clientHeight, hx: s.scrollWidth > s.clientWidth + 1 };
      });
      if (r.over > 0 || r.hx) bad.push(r);
      if (level === 0) {
        await page.screenshot({ path: path.join(SHOTS, `${width}-${String(i + 1).padStart(2, "0")}-${r.id}.png`) });
      }
    }
    console.log(`${width}x${height} · nivel ${level}:`, bad.length ? JSON.stringify(bad) : "ALL FIT");
  }
  await ctx.close();
}

(async () => {
  const browser = await chromium.launch({ executablePath: EDGE, headless: true });
  await checkViewport(browser, 1366, 768);
  await checkViewport(browser, 1920, 1080);

  // Móvil: 390x844 a 100% y 130% (solo horizontal overflow + capturas)
  const mctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const mp = await mctx.newPage();
  mp.on("pageerror", (e) => errors.push("móvil: " + e.message));
  await mp.goto(URL_DECK, { waitUntil: "load" });
  for (let k = 0; k < 3; k++) await mp.locator("#tsUp").tap();
  await mp.waitForTimeout(250);
  for (let i = 0; i < TOTAL; i++) {
    if (i > 0) await mp.keyboard.press("ArrowRight");
    await mp.waitForTimeout(i === 5 ? 4300 : 300);
    const r = await mp.evaluate(() => {
      const s = document.querySelector(".slide.active");
      return { id: s.id, hx: s.scrollWidth > s.clientWidth + 1 || document.documentElement.scrollWidth > 390 };
    });
    if (r.hx) console.log("MÓVIL 130% HX:", JSON.stringify(r));
  }
  await mctx.close();
  console.log("ERRORES:", errors.length ? errors : "none");
  await browser.close();
})();
```

### 1.2 Chequeo funcional de interacciones (smoke test)

Sobre la misma URL, en 1366×768:

- [ ] **Tabs de usos:** clic en cada botón de `#useTabs`, cambia el contenido de `#useGrid` y el número de tarjetas es el esperado.
- [ ] **Benchmark/duelo:** clic en segunda fila actualiza `#duelDetail` (`ddName`, `ddBig`, `ddNote`, `ddRank`, `ddLeader`); toggle `%` cambia `ddBig` y las cifras.
- [ ] **Simulador:** al entrar a la slide se auto-ejecuta; a los ~5 s `#sim.classList.contains("finished")` es `true`, `#simRun` dice "Repetir" y hay 17 `.simseg.done`.
- [ ] **Perilla:** `input` del range actualiza número, nombre, `#dialTip`, tarjeta activa; click en preset `max` deja `100 / max`.
- [ ] **Recetas:** tabs cambian bloque de código, tarea y "por qué"; la receta apagado contiene `"disabled"`.
- [ ] **¿Renta o no?:** clic en caso `mate` (o equivalente) cambia pill a rojo, título y textos; el chip queda `.on`.
- [ ] **Calculadora:** cambiar tarifa a valle actualiza el costo (ej. $1.20 → $0.600); sliders actualizan valores; copiar API dice "Copiado ✓" o "No disponible".
- [ ] **Ranking:** chips cambian filas y `#compInsight`.
- [ ] **Overlay índice:** `O` abre, hay N `.ov-item`, clic navega y cierra; `Esc` cierra.
- [ ] **Teclado:** `G` abre/cierra glosario; `+`/`-` cambian `#tsVal`; `F` no debe romper nada; `Home`/`End`/números funcionan.

### 1.3 Glosario y tooltip

- [ ] Hover sobre `.term[data-term]`: `#termTip.classList.contains("show") === true`, título y texto coinciden con el término; el rectángulo del tooltip queda dentro del viewport (no tapa topbar).
- [ ] Al salir el mouse (`mouse.move(5,5)` + espera) el tooltip se oculta.
- [ ] Foco por teclado (`locator.focus()`) muestra tooltip; `Enter` abre el glosario con `.gl-hit` en el término correcto.
- [ ] Tap móvil en `.gloss-card[data-term]` abre el glosario con el ítem correcto; `#glossaryClose` cierra.
- [ ] Búsqueda ("kv", "harness", etc.) filtra ítems; texto inexistente muestra `.gl-empty`; filtro por categoría devuelve el conteo esperado.
- [ ] Cada `data-term` del HTML existe en `GLOSSARY`:

```powershell
$html = Get-Content "content/drafts/<slug>/assets/slides.html" -Raw
$terms = [regex]::Matches($html, 'data-term="([^"]+)"') | ForEach-Object { $_.Groups[1].Value } | Sort-Object -Unique
$missing = $terms | Where-Object { $html -notmatch ('\{ id: "' + [regex]::Escape($_) + '"') }
"Términos inline: $($terms.Count) · faltan en glosario: $(if ($missing) { $missing -join ', ' } else { 'ninguno' })"
```

(Nota: los `data-goto` generados por JS dentro de plantillas (`' + g.slide + '`) no son IDs reales; valida solo los `data-goto` estáticos del HTML o los `slide: "sN"` de `GLOSSARY` contra los `id="sN"` de las secciones.)

### 1.4 Capturas y revisión visual

Genera capturas por slide en escritorio, móvil (100 % y 130 %) y revisa una por una:

- Sin solapamientos de texto, sin palabras cortadas a mitad, sin scroll horizontal.
- Títulos sin líneas huérfanas feas; tarjetas alineadas; iconos/emojis renderizados.
- Estado final del simulador visible y legible (no capturar a mitad de animación salvo que se quiera).
- En 130 %: el contenido sigue siendo legible y equilibrado; no hay bloques que se salgan del borde.

---

## 2. Carrusel LinkedIn (`assets/carrusel.html` + `carrusel.pdf`)

### 2.1 Chequeo de medidas, aire y PDF

```js
// qa-carousel.js
const { chromium } = require("playwright-core");
const path = require("path");
const fs = require("fs");

const URL_CAR = "file:///C:/dev/perfil-luis-izquierdo/content/drafts/<slug>/assets/carrusel.html";
const PDF_OUT = "C:/dev/perfil-luis-izquierdo/content/drafts/<slug>/assets/carrusel.pdf";
const EDGE = "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";
const SHOTS = path.join(__dirname, "shots-carousel");
fs.mkdirSync(SHOTS, { recursive: true });

(async () => {
  const browser = await chromium.launch({ executablePath: EDGE, headless: true });
  const ctx = await browser.newContext({ viewport: { width: 1200, height: 1400 } });
  const page = await ctx.newPage();
  const errs = [];
  page.on("pageerror", (e) => errs.push(e.message));
  page.on("console", (m) => { if (m.type() === "error") errs.push(m.text()); });
  await page.goto(URL_CAR, { waitUntil: "load" });
  await page.waitForTimeout(500);

  const info = await page.evaluate(() => Array.from(document.querySelectorAll(".slide")).map((s, i) => {
    const r = s.getBoundingClientRect();
    const foot = s.querySelector(".foot").getBoundingClientRect();
    let maxContentBottom = 0;
    for (const el of s.children) {
      if (el.classList.contains("foot")) continue;
      const er = el.getBoundingClientRect();
      if (er.height > 0) maxContentBottom = Math.max(maxContentBottom, er.bottom - r.top);
    }
    const footerTop = Math.round(foot.top - r.top);
    return {
      slide: i + 1,
      w: Math.round(r.width), h: Math.round(r.height),
      scrollH: s.scrollHeight,
      gapBeforeFooter: footerTop - Math.round(maxContentBottom),
    };
  }));
  console.log(JSON.stringify(info, null, 1));
  // Esperado: w=1080, h=1350, scrollH=1350, gapBeforeFooter >= 45 (ideal 45–140)

  const count = await page.locator(".slide").count();
  for (let i = 0; i < count; i++) {
    const loc = page.locator(".slide").nth(i);
    await loc.scrollIntoViewIfNeeded();
    await page.waitForTimeout(100);
    await loc.screenshot({ path: path.join(SHOTS, `slide-${String(i + 1).padStart(2, "0")}.png`) });
  }

  await page.emulateMedia({ media: "print" });
  await page.pdf({
    path: PDF_OUT, width: "1080px", height: "1350px", printBackground: true,
    margin: { top: "0", right: "0", bottom: "0", left: "0" }, preferCSSPageSize: true,
  });
  const buf = fs.readFileSync(PDF_OUT);
  const pages = (buf.toString("latin1").match(/\/Type\s*\/Page[^s]/g) || []).length;
  const box = (buf.toString("latin1").match(/\/MediaBox\s*\[[^\]]+\]/) || ["?"])[0];
  console.log("PDF bytes:", buf.length, "páginas:", pages, "MediaBox:", box, "errores:", errs.length ? errs : "none");
  await browser.close();
})();
```

Criterios:
- [ ] Cada slide mide `1080 × 1350`, `scrollHeight === 1350`.
- [ ] `gapBeforeFooter` entre ~45 y ~140 px en todas las slides (si es < 40 px: compacta o recorta; si es > 150 px: aumenta espaciado/usa una línea útil, no dejes huecos raros).
- [ ] PDF con exactamente el número de slides (9) y `MediaBox` ≈ `[0 0 810 1013]` (equivalente a 1080×1350 px a 96 dpi).
- [ ] Capturas de las 9 slides revisadas: títulos, cifras, etiquetas y pies completos; sin cortes ni solapamientos.

---

## 3. Chequeos de copy y repo

```powershell
# 1) Tono: sin etiquetas infantiles ni voseo/españolismos
Select-String -Path "content/drafts/<slug>/**/*" -Pattern "para niñ|como para niñ|chicos|chicas|vos\b|tenés|podés|ordenador" -ErrorAction SilentlyContinue

# 2) Referencias de estilo en frontmatter
Get-Content "content/drafts/<slug>/slides.md" -TotalCount 30

# 3) Estado del repo (no commitear sin pedido explícito)
git status --short
```

Checklist editorial:
- [ ] Tuteo latinoamericano, sin voseo ni españolismos.
- [ ] Sin "para niños" ni trato infantilizante; lenguaje simple para adultos.
- [ ] Cifras con fuente, fecha y caveats (autoevaluadas, privadas, offline, ilustrativas).
- [ ] No se inventan cifras de rendimiento/velocidad; simuladores y barras ilustrativas rotulados.
- [ ] `content/IDEAS.md` actualizado; `content/styles/README.md` actualizado si hay variante nueva; `AGENTS.md` referencia la skill.
- [ ] Nada de copias sueltas en otros repos (ej. `clayforge-3d`).
- [ ] `git status --short` revisado; sin commits ni push salvo pedido explícito.
