---
title: "Guión de Video Motion Graphics — Cómo armé mi flujo multi-agente sin vendor lock-in (Parte 1)"
series: "Flujo multi-agente sin vendor lock-in"
part: 1
status: draft
format: "motion-graphics-voiceover-70s"
aspect_ratio: "4:5 (1080×1350 · 30fps)"
audio: "voice-off + música ambiental sutil + SFX suaves"
palette: "verde grafito del portfolio (assets/panel.css)"
---

# Guión de video — Motion graphics + voice-off (65–75 segundos)

> **Enfoque:** *Explainer* arquitectónico en HyperFrames con tu voz en off, ritmo ágil, tipografía grande legible en teléfono y subtítulos quemados. Sin capturas pesadas de pantalla: aquí contamos el *porqué* y el diagrama *cerebro vs. manos* (la demo real en pantalla queda para la Parte 2).

---

## Escena 1 — Gancho: el golpe de realidad (0:00 – 0:09)
- **Visual (HyperFrames):** Fondo verde grafito. Un único bloque central (`Claude Code · 1 solo proveedor`) con una línea de pulso que se corta en seco y un ícono de bloqueo/restricción. Titular cinético grande: **"Un solo proveedor = un punto único de fallo"**.
- **Voice-off:** *"Cuando Claude Code dejó de funcionar por restricciones regionales en Venezuela, entendí algo rápido: tenía un punto único de fallo en mi forma de trabajar."*

## Escena 2 — Soltar y desacoplar (0:09 – 0:19)
- **Visual (HyperFrames):** El bloque único se divide en dos capas limpias estilo diagrama de arquitectura: arriba **CEREBRO (Orquestación)** y abajo **MANOS (Ejecución)**. Etiqueta sutil: *"Mismo principio que en arquitectura de software: desacoplar"*.
- **Voice-off:** *"Opus y el ecosistema de Anthropic son excelentes, pero en vez de forzarlo, decidí soltar y diseñar un flujo multi-agente desacoplado: separar el cerebro de las manos."*

## Escena 3 — El cerebro: Antigravity CLI + Neon (0:19 – 0:32)
- **Visual (HyperFrames):** Se ilumina la capa superior: **Antigravity CLI** (`Google AI Pro`). Tarjeta destacada para **Neon** con badge `Orquestador principal · Calidad / Precio`, acompañada de chips secundarios más discretos (`Hydrogen`, `Carbon`, `Argon`) para tareas específicas. Animación breve de planificación/revisión.
- **Voice-off:** *"Como cerebro uso Antigravity en la CLI con Google AI Pro. Su modelo Neon es mi orquestador principal: para razonar, planificar y revisar, la relación calidad-precio no tiene nada que envidiarle a Opus."*

## Escena 4 — Las manos: OpenCode + Junie (0:32 – 0:47)
- **Visual (HyperFrames):** Se iluminan dos tarjetas en la capa inferior:
  - **OpenCode** → badges `Pesos abiertos` · `Tiers gratuitos` · escudo discreto `Zero Data Retention`. Roles: *Implementación · Research*.
  - **Junie (JetBrains)** → badge `Velocidad en tests`. Rol: *Iteración · Tests*.
- **Voice-off:** *"Para implementar, investigar y correr tests delegué el trabajo pesado a OpenCode —con modelos de pesos abiertos y tiers gratuitos, siempre cuidando políticas de cero retención de datos— y a Junie de JetBrains, que es rapidísimo testeando."*

## Escena 5 — El pegamento: Herdr (0:47 – 0:57)
- **Visual (HyperFrames):** Aparece el nodo central **Herdr** conectando con líneas animadas el bloque superior (**Antigravity · Neon**) hacia múltiples agentes en paralelo abajo (**OpenCode** + **Junie**).
- **Voice-off:** *"¿Y cómo conecto todo sin volverme loco entre terminales? Con Herdr. Antigravity piensa y orquesta, y Herdr coordina a los ejecutores en paralelo dentro del mismo flujo."*

## Escena 6 — Cierre + Teaser Parte 2 (0:57 – 1:12)
- **Visual (HyperFrames):** El diagrama completo se estabiliza con check verde (`Flujo desacoplado`). En los últimos 5 segundos, una barra de cuota en Antigravity baja a `0%` en ámbar y aparece un conector **`MCP`** iluminándose. Tarjeta final: **"Parte 2: cómo dupliqué mi cuota con un MCP propio →"** + firma `Luis Izquierdo · Senior Software Engineer`.
- **Voice-off:** *"Si desacoplas tu flujo del proveedor, ningún bloqueo te frena. Pero igual me pasó algo: un día me comí la cuota semanal de Antigravity… y en la Parte 2 te muestro cómo la dupliqué armando un MCP para Herdr."*

---

## Texto corrido para grabar locución (~187 palabras · ~70 s)

> Cuando Claude Code dejó de funcionar por restricciones regionales en Venezuela, entendí algo rápido: tenía un punto único de fallo en mi forma de trabajar.
>
> Opus y el ecosistema de Anthropic son excelentes, pero en vez de forzarlo, decidí soltar y diseñar un flujo multi-agente desacoplado: separar el cerebro de las manos.
>
> Como cerebro uso Antigravity en la CLI con Google AI Pro. Su modelo Neon es mi orquestador principal: para razonar, planificar y revisar, la relación calidad-precio no tiene nada que envidiarle a Opus.
>
> Para implementar, investigar y correr tests delegué el trabajo pesado a OpenCode —con modelos de pesos abiertos y tiers gratuitos, siempre cuidando políticas de cero retención de datos— y a Junie de JetBrains, que es rapidísimo testeando.
>
> ¿Y cómo conecto todo sin volverme loco entre terminales? Con Herdr. Antigravity piensa y orquesta, y Herdr coordina a los ejecutores en paralelo dentro del mismo flujo.
>
> Si desacoplas tu flujo del proveedor, ningún bloqueo te frena. Pero igual me pasó algo: un día me comí la cuota semanal de Antigravity… y en la Parte 2 te muestro cómo la dupliqué armando un MCP para Herdr.

---

## Notas de producción (antes de montar en HyperFrames)

- [x] Definir formato del lienzo: `16:9` (clásico desktop/portfolio) o `4:5` (`1080×1350`, ocupa más pantalla en el feed móvil de LinkedIn).
- [x] Grabar voice-off primero para fijar tiempos exactos de cada escena (regla del pipeline de HyperFrames: el audio manda el timing).
- [x] Normalizar audio (`-16 LUFS`), generar `.srt` y extraer miniatura para `data/activity.json`.
