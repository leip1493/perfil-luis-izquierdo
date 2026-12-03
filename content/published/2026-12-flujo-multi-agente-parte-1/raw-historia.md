---
title: "Historia base — Flujo multi-agente (Serie Partes 1 y 2)"
type: "source-story"
date: "2026-12-01"
related_drafts:
  - "content/published/2026-12-flujo-multi-agente-parte-1/"
  - "content/drafts/flujo-multi-agente-parte-2/"
---

# Historia base (limpia y formateada)

## 1. El quiebre con Claude Code y la búsqueda de alternativas

Mi experiencia cambió desde que **Claude Code** y todo ese ecosistema dejaron de funcionar en Venezuela por prohibiciones y limitaciones regionales. Ahí me di cuenta de que tenía una dependencia muy fuerte con ese proveedor. Indudablemente Claude, Opus y los modelos de Anthropic son excelentes, pero debido a las limitaciones —y porque no quería seguir forzándolo— decidí soltar esa dependencia y buscar alternativas.

## 2. Google AI Pro y Antigravity CLI

Yo pago **Google AI Pro**. Uso **Gemini** normalmente en el día a día (tengo celular Android) para consultas rápidas, y empecé a usar **Antigravity**, que sacó modelos como **Neon**, **Hydrogen**, **Carbon**, **Argon**, etc.

Ha mejorado mucho: en el uso que yo le he dado, **Neon** no tiene nada que envidiarle a Opus (guardando las distancias, pero es muy bueno), y además tiene una excelente relación calidad/precio como orquestador principal de razonamiento.

Empecé a usar fuertemente **Antigravity en la CLI** con estos modelos y me fue muy bien. Sí noto que, por el peso de los modelos, el *thinking* y el consumo de tokens de entrada y salida, la cuota dura menos de lo que duraría un modelo Flash; pero la capacidad de resolución de problemas y el flujo de trabajo con agentes se vuelve excelente.

## 3. OpenCode, Herdr y Junie: cerebro separado de las manos

Por otro lado, antes me había suscrito a **OpenCode** después de leer sobre él buscando alternativas. Quise probar los modelos de pesos abiertos sin muchas expectativas y me encontré con una herramienta demasiado buena, casi con la sensación de estar "robando": ofrecen modelos de pesos abiertos y tiers gratuitos donde literalmente puedes quemar tokens (siempre teniendo el cuidado de revisar qué proveedores ofrecen *zero data retention* y cuáles no; OpenCode en teoría contempla esos cuidados). Además me parece muy flexible tanto su CLI como su UI, y recientemente sacaron **OpenCode Go**.

En este dinamismo terminé armando un flujo donde:

- **El cerebro (orquestador):** **Antigravity CLI** con los modelos de Google, especialmente **Neon** como orquestador principal.
- **El coordinador:** **Herdr**, para orquestar mis sesiones y subagentes.
- **Las manos (implementadores, testers e investigadores):** **OpenCode** con modelos de pesos abiertos, y últimamente también **Junie** (de JetBrains), un proveedor que por ahora está gratis y prácticamente ilimitado, que uso porque es muy veloz y testea muy rápido.

## 4. El problema de la cuota y el descubrimiento del MCP local de Herdr

El punto clave que quiero contar en la segunda parte ocurrió cuando, usando los modelos de Google en Antigravity CLI, hice una implementación directa sin orquestar y me consumí prácticamente toda la cuota de la semana faltándome varios días. Me quedé un poco en el aire, solo con **OpenCode** y **Junie**. Ya tenía un flujo armado con Google como orquestador, pero me volví a topar con el mismo problema: el acoplamiento.

Ahí me puse a investigar: **Antigravity** y **Gemini** son de Google, pero **no comparten la misma cuota**. Entonces pensé: *¿qué pasa si instalo la app de escritorio de Gemini en mi computadora y trabajo con mis archivos locales?*

Comprobé que sí se puede. Aunque tiene ciertas limitaciones y no ofrece todo el abanico de modelos, sí tengo **Neon**, **Hydrogen**, **Argon** y **Carbon**, y me di cuenta de que esa cuota estaba prácticamente intacta porque solo usaba Gemini para consultas puntuales.

Entonces se me ocurrió investigar cómo enchufarlo al flujo que ya tenía: *¿qué pasa si uso un MCP de Herdr para comunicarme con OpenCode desde la interfaz de Gemini?*

Oficialmente no encontré un MCP de Herdr, pero su documentación es muy *agent-friendly*. Así que, usando **OpenCode** con **DeepSeek 4.1 Flash**, construí y expuse un **MCP local de Herdr** a partir de esa documentación, para que cualquier agente compatible con MCP pueda disparar el mismo flujo.

El resultado: desde la **app de escritorio de Gemini** puedo controlar **Herdr** por MCP, disparar **OpenCode** y **Junie**, y seguir trabajando con el mismo workflow. En la práctica, dupliqué mi cuota de Google manteniendo al mismo orquestador, porque orquesta muy bien.

## 5. Estructura editorial definida

- **Parte 1:** La salida de Claude Code por restricciones regionales y la migración al combo **Antigravity CLI (Neon) + Herdr + OpenCode + Junie**.
- **Parte 2:** Qué pasó cuando se me acabó la cuota semanal de Antigravity CLI y cómo armé el **MCP local de Herdr** (con **DeepSeek 4.1 Flash**) para enchufar la **app de escritorio de Gemini** y duplicar mi cuota con el mismo workflow.
