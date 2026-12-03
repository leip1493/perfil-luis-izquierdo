---
title: "Guión de Video Demo — Cómo dupliqué mi cuota de Google armando un MCP local para Herdr (Parte 2)"
series: "Flujo multi-agente sin vendor lock-in"
part: 2
status: draft
depends_on: "content/published/2026-12-flujo-multi-agente-parte-1/"
format: "video-demo-hibrido-75s"
---

# Guión de video demo — Híbrido (intro motion graphics + pantalla real, 65–80 segundos)

> **Dependencia:** Continúa la **Parte 1** ya publicada (`content/published/2026-12-flujo-multi-agente-parte-1/`) · https://lnkd.in/p/e-cT96Wh
> **Enfoque:** Intro breve en motion graphics retomando el final de la Parte 1 (cuota en `0%`) y salto directo a **pantalla real** mostrando la app de escritorio de Gemini disparando `herdr` vía MCP hacia OpenCode / Junie.

---

## Escena 1 — Gancho: sin cuota a mitad de semana (0:00 – 0:10)
- **Visual:** Retoma la barra de cuota de Antigravity CLI en `0%` (continuidad directa de la Parte 1).
- **Voice-off:** *"En la Parte 1 te mostré mi flujo multi-agente con Antigravity, Herdr, OpenCode y Junie. Pero un día implementé directo sin orquestar… y me comí la cuota semanal de Antigravity CLI a mitad de semana."*

## Escena 2 — El hallazgo: la cuota separada de Gemini desktop (0:10 – 0:22)
- **Visual:** Motion graphics / captura de la **app de escritorio de Gemini** con acceso a archivos locales y los modelos disponibles destacados (`Neon`, `Hydrogen`, `Argon`, `Carbon`) + indicador de cuota llena (`100%`).
- **Voice-off:** *"Ahí me di cuenta de algo clave: la app de escritorio de Gemini tiene su propia cuota independiente, casi intacta, accede a mis archivos locales y tiene Neon, Hydrogen, Argon y Carbon. Solo le faltaba hablar con mi flujo."*

## Escena 3 — Construir el MCP local de Herdr (0:22 – 0:36)
- **Visual:** Diagrama limpio + vista rápida del repo del servidor MCP local de Herdr (`Gemini Desktop ──MCP──▶ Herdr MCP local ──▶ Herdr ──▶ OpenCode / Junie`). Badge discreto: `Armado con OpenCode + DeepSeek 4.1`.
- **Voice-off:** *"Busqué un MCP oficial de Herdr y no había. Pero su documentación es muy agent-friendly, así que con OpenCode y DeepSeek 4.1 armé un servidor MCP local en mi máquina para exponer Herdr a cualquier agente."*

## Escena 4 — Demo en vivo: Gemini disparando Herdr por MCP (0:36 – 0:58)
- **Visual (pantalla real con zoom):**
  1. En la **app de escritorio de Gemini** (usando **Neon**), escribes una instrucción de orquestación.
  2. Se ve la llamada al tool MCP de `herdr`.
  3. En paralelo se abre / actualiza el panel de **Herdr** ejecutando la tarea con **OpenCode** (o **Junie** corriendo tests).
- **Voice-off:** *"Lo enchufé a la app de escritorio de Gemini y listo: le doy una instrucción a Neon, dispara Herdr por MCP y delega la implementación y los tests a OpenCode y Junie. Exactamente el mismo workflow, sin cambiar cómo trabajo."*

## Escena 5 — Resultado y cierre sin acoplamiento (0:58 – 1:15)
- **Visual:** Tarjeta de cierre: `Cuota de Google x2` + conector `MCP` aceptando múltiples clientes (`Antigravity CLI`, `Gemini Desktop`, `Cualquier cliente MCP`) → `Herdr` → `OpenCode / Junie`. Firma `Luis Izquierdo · Senior Software Engineer`.
- **Voice-off:** *"En la práctica dupliqué mi cuota de Google manteniendo el mismo nivel de orquestación. Y lo mejor: al pasar todo por MCP, mañana puedo enchufar cualquier agente compatible como cerebro sin tocar el resto del flujo."*

---

## Texto corrido para grabar locución (~195 palabras · ~75 s)

> En la Parte 1 te mostré mi flujo multi-agente con Antigravity, Herdr, OpenCode y Junie. Pero un día implementé directo sin orquestar… y me comí la cuota semanal de Antigravity CLI a mitad de semana.
>
> Ahí me di cuenta de algo clave: la app de escritorio de Gemini tiene su propia cuota independiente, casi intacta, accede a mis archivos locales y tiene Neon, Hydrogen, Argon y Carbon. Solo le faltaba hablar con mi flujo.
>
> Busqué un MCP oficial de Herdr y no había. Pero su documentación es muy agent-friendly, así que con OpenCode y DeepSeek 4.1 armé un servidor MCP local en mi máquina para exponer Herdr a cualquier agente.
>
> Lo enchufé a la app de escritorio de Gemini y listo: le doy una instrucción a Neon, dispara Herdr por MCP y delega la implementación y los tests a OpenCode y Junie. Exactamente el mismo workflow, sin cambiar cómo trabajo.
>
> En la práctica dupliqué mi cuota de Google manteniendo el mismo nivel de orquestación. Y lo mejor: al pasar todo por MCP, mañana puedo enchufar cualquier agente compatible como cerebro sin tocar el resto del flujo.

---

## Checklist antes de grabar (Parte 1 publicada)

- [x] Publicar la **Parte 1** y anotar su link (`related_post`) para el primer comentario: https://lnkd.in/p/e-cT96Wh
- [ ] Preparar una tarea corta y visual para grabar en pantalla: prompt en Gemini Desktop → tool call MCP de `herdr` → agente ejecutando en OpenCode / Junie.
- [ ] Verificar que no aparezcan tokens, rutas sensibles ni correos en la grabación.
- [ ] Decidir si el servidor MCP local de Herdr se publica en GitHub para dejar el enlace en el primer comentario.
