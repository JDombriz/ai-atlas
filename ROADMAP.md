# Hoja de ruta

> **Cambio de cadencia (8 de diciembre de 2026):** en octubre arranqué con un calendario semanal fijo (una entrega cada lunes). Entre noviembre y diciembre el trabajo real absorbió ese margen y el calendario quedó desfasado. En lugar de arrastrar fechas incumplidas, paso a **entregas por hitos completos**: se publica cada pieza cuando está cerrada, probada y revisada por una persona.
>
> También cambio el enfoque del catálogo de modelos: en lugar de perseguir tarifas que caducan cada pocas semanas, priorizo criterios de selección duraderos, diagramas, código ejecutable y decisiones de arquitectura.

Los estados posibles de un hito son: `planificado`, `en curso`, `en revisión`, `aprobado` y `publicado`.

## Próximos hitos

| Hito | Contenido | Estado |
|:--|:--|:--|
| **Hito 1 — Higiene y reposicionamiento** | Cambio a entregas por hitos, limpieza de `.gitignore`, revisión de tarifas caducadas, unificación de tono en Etapa 0 y actualización de autoría profesional | `en revisión` |
| **Hito 2 — Sitio web y capa visual** | Publicación automática en GitHub Pages con **MkDocs Material** (buscador, navegación lateral, Mermaid nativo y ES/EN) + diagramas en Etapa 1 y en la receta | `planificado` |
| **Release v0.2 — Cierre de Etapa 1** | Etapa 1, páginas 4 (*coste de un uso repetido*) y 5 (*límites*), práctica de cierre + script ejecutable en Python y plantilla copiable para el banco de diez casos | `planificado` |
| **Release v0.3 — Decisiones y Etapa 2** | Primeras decisiones de arquitectura en `referencia/decisiones/` (reglas/RPA vs. LLM, RAG vs. contexto largo, cuándo no usar multiagente, ROI real de un piloto, salida de datos) + Etapa 2 (contexto, estado, recuperación y evaluación) | `planificado` |
| **Release v0.4 — Patrones agénticos** | Etapa 3 (ReAct, herramientas, reflexión, planificación, supervisión humana) y receta de cuándo no usar agentes | `planificado` |
| **Continuidad (Etapas 4 y 5)** | Producción (observabilidad, evaluación, despliegue con retorno atrás, control de gasto) y especialización con sistemas completos | `planificado` |

### Tarea manual pendiente en GitHub

- [ ] Subir `assets/social-preview.jpg` en *Settings → Social preview* (solo se puede hacer desde la interfaz web de GitHub).

## Entregas publicadas

| Versión | Fecha | Contenido |
|:--|:--|:--|
| **Entrega 1** (sin Release) | jue 22 oct 2026 | Doce fichas semilla de la Etapa 0 y ocho fichas de modelos en el catálogo; la receta del banco de diez casos; la Etapa 1 con sus páginas 1 a 3 y su índice. Todo con su versión inglesa |
| **Release v0.1** | sáb 10 oct 2026 | Etapa 0 completa —seis páginas, práctica y recursos— y la página de punto de partida. Documentos de gobierno y versión inglesa completa. Repositorio abierto al público el mismo día |
