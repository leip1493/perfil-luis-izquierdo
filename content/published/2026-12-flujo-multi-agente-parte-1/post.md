---
title: "Cómo dejé de depender de un solo proveedor de IA y armé mi flujo multi-agente (Parte 1)"
series: "Flujo multi-agente sin vendor lock-in"
part: 1
status: published
published_at: "2026-12-02"
linkedin_url: "https://lnkd.in/p/e-cT96Wh"
platform: linkedin
format: "video nativo (motion graphics + voice-off)"
tags:
  - AgenticAI
  - SoftwareEngineering
  - Productividad
  - OpenCode
  - Gemini
  - IA
---

## Concepto del post

Copy corto y guardable que acompaña al video de motion graphics (~1:45). La historia completa y el ritmo visual viven en el video; el texto sirve para frenar el scroll en el feed, dejar la lista clara de herramientas como referencia y abrir conversación sobre *vendor lock-in* en herramientas de IA.

---

## Copy del post (listo para LinkedIn)

```text
Si mañana pierdes acceso a tu proveedor principal de IA, ¿sigues produciendo igual?
Cuando Claude Code dejó de funcionar en Venezuela, descubrí que tenía un punto único de fallo.

Opus y el ecosistema de Anthropic son excelentes, pero en lugar de forzar el acceso decidí aplicar el mismo principio que uso en arquitectura de software: desacoplar la orquestación de la ejecución.

En este video de menos de 2 minutos te muestro cómo está armado mi flujo multi-agente actual:

🎯 Orquestación (pieza intercambiable): hoy uso Antigravity CLI con mi suscripción de Google. Su modelo Neon razona, planifica y revisa, y en relación calidad/precio no tiene nada que envidiarle a Opus.
🛠️ Ejecución, research y tests: OpenCode (modelos de pesos abiertos en su tier gratuito y OpenCode Go, siempre cuidando políticas de cero retención de datos) + Junie de JetBrains para testing rápido.
🔗 Coordinación: Herdr para conectar y coordinar a los ejecutores en paralelo dentro del mismo flujo, sin volverme loco entre terminales.

La ventaja de este enfoque es que el orquestador es intercambiable: si cambia una regla, un precio o la disponibilidad regional, ajustas una pieza y sigues trabajando.

🔜 Hace poco lo puse a prueba cuando me comí la cuota semanal de Antigravity faltándome varios días para el reinicio. Pude haber cambiado el orquestador a OpenCode, pero Neon razona demasiado bien y no quería perderlo… así que aproveché el flujo desacoplado para enchufar Gemini y duplicar prácticamente mi cuota. En la Parte 2 te muestro cómo lo hice.

¿Tú hoy dependes de un solo proveedor de IA para programar o ya combinas varios? Te leo en los comentarios 👇

#AgenticAI #SoftwareEngineering #Productividad #OpenCode #Gemini #IA
```

---

## Primer comentario (listo para copiar y pegar)

```text
Enlaces a las herramientas mencionadas en el video:

- Antigravity (Google): https://antigravity.google
- OpenCode / OpenCode Go: https://opencode.ai
- Junie (JetBrains): https://junie.jetbrains.com
- Herdr: https://herdr.dev
- Gemini: https://gemini.google.com
- Claude (Anthropic): https://claude.com
```
