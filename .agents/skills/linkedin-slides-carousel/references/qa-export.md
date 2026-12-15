# QA y exportación a PDF — carrusel LinkedIn 4:5

Scripts y checklist para validar `assets/carrusel.html` y generar `assets/carrusel.pdf` con Edge/Chromium headless. No agregues dependencias al repo: instala `playwright-core` en una carpeta temporal (`%TEMP%`) o reutiliza la que ya tengas.

## 0. Entorno (Windows / PowerShell)

```powershell
$qa = "$env:TEMP\carousel-qa"
New-Item -ItemType Directory -Force $qa | Out-Null
Set-Location $qa
if (-not (Test-Path package.json)) { npm init -y --silent | Out-Null }
npm install playwright-core@1.66.0 --no-audit --no-fund --silent
$env:NODE_PATH = "$qa\node_modules"
```

Edge típico en Windows: `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`.

## 1. Script de QA + exportación

Guarda como `qa-carrusel.js` en la carpeta temporal y ajusta `URL_HTML` y `PDF_OUT`.

```js
const { chromium } = require("playwright-core");
const path = require("path");
const fs = require("fs");

const SLUG = "mi-carrusel"; // <-- slug real
const BASE = "C:/dev/perfil-luis-izquierdo/content/drafts/" + SLUG + "/assets";
const URL_HTML = "file:///" + BASE + "/carrusel.html";
const PDF_OUT = BASE + "/carrusel.pdf";
const SCREENSHOT_DIR = path.join(__dirname, "shots-" + SLUG);
const EDGE = "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";

fs.mkdirSync(SCREENSHOT_DIR, { recursive: true });

(async () => {
  const browser = await chromium.launch({ executablePath: EDGE, headless: true });
  const ctx = await browser.newContext({ viewport: { width: 1200, height: 1400 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push("pageerror: " + e.message));
  page.on("console", (m) => { if (m.type() === "error") errors.push("console: " + m.text()); });

  await page.goto(URL_HTML, { waitUntil: "load" });
  await page.waitForTimeout(500);

  // 1) Medidas y aire antes del pie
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
      w: Math.round(r.width),
      h: Math.round(r.height),
      scrollH: s.scrollHeight,
      gapBeforeFooter: footerTop - Math.round(maxContentBottom),
      pageText: s.querySelector(".page")?.textContent || "(sin .page)",
    };
  }));
  console.log(JSON.stringify(info, null, 1));

  // 2) Capturas por slide (revisión visual)
  const count = await page.locator(".slide").count();
  for (let i = 0; i < count; i++) {
    const loc = page.locator(".slide").nth(i);
    await loc.scrollIntoViewIfNeeded();
    await page.waitForTimeout(100);
    await loc.screenshot({ path: path.join(SCREENSHOT_DIR, `slide-${String(i + 1).padStart(2, "0")}.png`) });
  }

  // 3) PDF con tamaño de página exacto
  await page.emulateMedia({ media: "print" });
  await page.pdf({
    path: PDF_OUT,
    width: "1080px",
    height: "1350px",
    printBackground: true,
    preferCSSPageSize: true,
    margin: { top: "0", right: "0", bottom: "0", left: "0" },
  });

  const buf = fs.readFileSync(PDF_OUT);
  const latin = buf.toString("latin1");
  const pages = (latin.match(/\/Type\s*\/Page[^s]/g) || []).length;
  const box = (latin.match(/\/MediaBox\s*\[[^\]]+\]/) || ["?"])[0];
  console.log("PDF:", PDF_OUT, "| bytes:", buf.length, "| páginas:", pages, "|", box);
  console.log("Errores:", errors.length ? errors : "none");
  await browser.close();
})();
```

## 2. Criterios de aceptación

- [ ] Todas las slides miden `1080 × 1350` y tienen `scrollH === 1350`.
- [ ] `gapBeforeFooter` entre **45 y 140 px** en todas las slides (si es < 40 px: recorta copy o compacta; si es > 150 px: sube jerarquía/espaciados o agrega una línea útil).
- [ ] Numeración `.page` correlativa (`01/0N` … `0N/0N`) y pie `Luis Izquierdo · Senior Software Engineer` presente en todas.
- [ ] PDF con exactamente una página por slide (p. ej. 9) y `MediaBox` ≈ `[0 0 810 1013]` (1080×1350 px a 96 dpi).
- [ ] Cero errores de `pageerror`/consola; si usas imágenes, todas cargan (probar abriendo el HTML con doble clic / `file://`).
- [ ] Revisión visual de cada captura:
  - al 100 %: nada cortado, pisado ni desbordado;
  - al ~38 % (≈ 410 px de ancho, simulando teléfono): se lee sin zoom, títulos respirando, ningún bloque apretado;
  - sin líneas viudas feas, sin palabras partidas a mitad, sin emojis rotos;
  - colores solo de la paleta verde grafito (liquen = nuevo/positivo, ámbar = antes/cuidado, terracota = no).
- [ ] Copy revisado: tuteo latinoamericano, sin "para niños" ni trato infantilizante, sin voseo ni españolismos, sin promesas infladas; fuentes/caveats visibles.
- [ ] `slides.md` sincronizado (mapa de slides, frontmatter `carousel_html`, `carousel_pdf`, `style*`).
- [ ] Carpetas temporales de QA fuera del repo; `git status --short` revisado; sin commits ni push salvo pedido explícito.

## 3. Atajos útiles

- **Solo regenerar PDF** (sin capturas): abre el HTML en Edge y usa `Ctrl+P` → Guardar como PDF con márgenes "Ninguno", escala 100 %, gráficos de fondo activados; debe quedar 1080×1350 por página. El script de arriba es más confiable y repetible.
- **Imágenes sueltas para LinkedIn** (si la plataforma pide PNG/JPG en vez de PDF): las capturas `slide-01.png …` que genera el script ya miden 1080×1350; puedes usarlas directamente.
- **Comparar con las referencias:** `content/published/2026-11-app-super-sheets-parte-2/assets/slides.pdf` (7 páginas) y `content/drafts/deepseek-flash-1214-vs-1017/assets/carrusel.pdf` (9 páginas) usan el mismo esquema de página.
- **QA más profundo de un HTML interactivo** (si el carrusel acompaña a una presentación): ver `.agents/skills/html-interactive-presentation/references/qa-playbook.md`.
