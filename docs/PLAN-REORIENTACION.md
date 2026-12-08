# Plan de reorientación y mejora — AI Atlas

> **Fecha:** 2026-12-08  
> **Propósito:** hacer el repositorio más amigable, visual y sostenible, y reorientarlo como activo público que respalde una evolución profesional elástica en el cruce entre **tecnología, negocio, automatización inteligente e IA** (válido tanto para roles internos de preventa tecnológica / desarrollo de negocio / arquitectura de soluciones como para **consultoría especializada independiente**).

---

## 1. Diagnóstico de partida

### Qué funciona y se conserva
- **Voz editorial y criterio propio:** enfoque pragmático, sin *hype* y basado en evidencia (*«dónde no hace falta IA»*, *«cuándo no usar cada cosa»*, *«sin número no hay decisión»*, *«quien firma responde»*). Es el mayor diferenciador del proyecto.
- **Rigor verificable:** validación de `frontmatter`, enlaces relativos, comprobación semanal automática de enlaces externos y regla de al menos dos fuentes independientes por página.
- **Bilingüismo limpio:** español canónico con archivos hermanos `*.en.md`.

### Qué frena hoy al proyecto
1. **Superficie de lectura hostil:** leer un manual largo en GitHub obliga a ver la tabla YAML cruda en cada página, una raíz saturada de archivos de gobernanza y una navegación sin barra lateral ni buscador.
2. **Desproporción entre gobernanza y contenido:** 9 documentos de gobierno/normas y un traspaso a comité planificado para un repo de autor único con 13 páginas publicadas.
3. **Falta de apoyo visual en Etapa 1 y recetas:** las 3 páginas de Etapa 1 y la receta no tienen diagramas para conceptos espaciales o de decisión (árbol de selección, ventana de contexto, caché de prefijo).
4. **Falta de código/plantillas copiables:** la receta del banco de diez casos menciona *«una hoja de cálculo o veinte líneas de Python»*, pero no incluye ninguna de las dos.
5. **Trampa operativa del calendario semanal y precios vivos:** prometer entregas cada lunes y mantener tarifas de modelos que cambian cada pocas semanas genera deuda visible en cuanto el ritmo laboral aprieta.
6. **Desconexión con el perfil profesional:** la autoría aparece casi anónima y el contenido publicado se concentra en Etapa 0 y principio de Etapa 1, dejando vacías las secciones que mejor demuestran criterio senior (`referencia/decisiones/`, recetas con código y Etapas 2–4).

---

## 2. Principios de la reorientación (perfil elástico)

- **Posicionamiento:** pasar de *«enciclopedia comunitaria con entregas semanales»* a **guía de ingeniería y laboratorio público de criterio técnico-negocio en IA y automatización**.
- **Elasticidad profesional:** el contenido debe resonar igual de bien con un comité técnico/dirección (preventa, arquitectura de soluciones, CoE, ROI, gobernanza) que con un cliente de consultoría especializada (diagnóstico de viabilidad, selección de enfoque, control de costes y paso a producción).
- **Privacidad no negociable:** en el repositorio público **no entra nunca** información de empleadores, clientes, propuestas reales ni personas terceras. Todos los ejemplos serán genéricos, sintéticos o de dominio público.
- **Sostenibilidad:** publicar por **piezas completas con valor propio**, sin calendario semanal rígido ni mantenimiento manual de tablas de precios volátiles.

### Qué se conserva vs. qué se poda

| Elemento | Decisión | Motivo |
|:--|:--|:--|
| Tono pragmático y «cuándo no usarlo» | **Conservar y potenciar** | Principal rasgo diferenciador frente al ruido del sector. |
| Validadores en `scripts/` y CI semanal | **Conservar** | Coste cero y garantía real de calidad. |
| Calendario «una entrega cada lunes» | **Podar** | Penaliza cualquier pausa laboral y proyecta sensación de abandono. |
| Gobernanza de comité futuro en la raíz | **Simplificar / mover** | Adecuarla a un proyecto de autor abierto a correcciones, sin burocracia decorativa. |
| Catálogo vivo de precios de modelos | **Cambiar de enfoque** | Mantener criterios atemporales + ejemplos fechados en lugar de tarifas que caducan al mes. |
| Lectura solo en Markdown de GitHub | **Sustituir por web estática** | GitHub Pages con generación automática desde los mismos `.md`. |

---

## 3. Backlog clasificado y hoja de ruta por hitos

### Hito 1 — Higiene, reposicionamiento y deuda inmediata (`v0.1.x`)

- **[Correctivo · `prioridad:alta`]** Actualizar [ROADMAP.md](../ROADMAP.md), [README.md](../README.md) y [CHANGELOG.md](../CHANGELOG.md) para sustituir el ritmo semanal vencido por publicación por hitos, explicando el cambio con transparencia.
- **[Correctivo · `prioridad:alta`]** Revisar las fichas de `catalogo/modelos/` (verificadas el `2026-10-22`, con cambio de precio de `Gemini 4 Argon` el `2026-12-01`): actualizar o reformular para que no dependan de tarifas vivas.
- **[Correctivo · `prioridad:media`]** Unificar tratamiento al lector en [camino/etapa-0-fundamentos/practica.md](../camino/etapa-0-fundamentos/practica.md) (*usted* → *tú*) y su versión inglesa si aplica.
- **[Correctivo · `prioridad:alta`]** Añadir `_trabajo/` a [.gitignore](../.gitignore) para evitar subir borradores internos por accidente.
- **[Correctivo · `prioridad:baja`]** Subir `assets/social-preview.jpg` en GitHub (*Settings → Social preview*, tarea manual).
- **[Refactor · `prioridad:media`]** Limpiar la raíz del repositorio y reescribir el bloque «Autoría» de [README.md](../README.md) para presentar el perfil profesional elástico (especialista híbrido técnico-negocio en automatización e IA + enlace a LinkedIn, sin datos confidenciales de empresa/clientes).

### Hito 2 — Experiencia amigable: sitio estático + capa visual

- **[Evolutivo · `prioridad:alta`]** Publicar el atlas como sitio web estático automático en **GitHub Pages** compilado desde los `.md` existentes (opción recomendada: **MkDocs Material** con soporte nativo de Mermaid, *admonitions*, buscador, modo oscuro, ocultación del `frontmatter` YAML y selector ES/EN).
- **[Evolutivo · `prioridad:alta`]** Incorporar diagramas visuales (Mermaid / SVG) en las páginas de Etapa 1 y la receta:
  - [01-como-elegir-un-modelo.md](../camino/etapa-1-uso-profesional/01-como-elegir-un-modelo.md): árbol de decisión (datos sensibles → determinismo → empezar por barato → banco de 10 casos).
  - [02-la-instruccion.md](../camino/etapa-1-uso-profesional/02-la-instruccion.md): anatomía visual de las 5 partes y separación fijo/variable.
  - [03-el-contexto.md](../camino/etapa-1-uso-profesional/03-el-contexto.md): esquema de la ventana de contexto (prefijo cacheable, datos del caso, zona central de degradación *Lost in the Middle*, pregunta al final).
  - [recetas/banco-de-diez-casos.md](../recetas/banco-de-diez-casos.md): flujo del método en 4 pasos.
- **[Refactor · `prioridad:media`]** Revisar la transición de tono entre Etapa 0 y Etapa 1 para mantener cercanía y ejemplos concretos sin perder rigor técnico.

### Hito 3 — Cierre de la Etapa 1 con código ejecutable (`Release v0.2`)

- **[Deuda de alcance · `prioridad:alta`]** Redactar y revisar las páginas pendientes de la Etapa 1 (con su versión `*.en.md`):
  - Página 4: *El coste de un uso repetido*.
  - Página 5: *Los límites: cuándo el modelo no es la herramienta*.
  - Práctica de cierre de la Etapa 1.
- **[Deuda de alcance · `prioridad:media`]** Pasar a `estado: publicado` [camino/etapa-1-uso-profesional/README.md](../camino/etapa-1-uso-profesional/README.md) y [recetas/banco-de-diez-casos.md](../recetas/banco-de-diez-casos.md).
- **[Evolutivo · `prioridad:alta`]** Añadir a `recetas/banco-de-diez-casos.md` una **plantilla copiable** (CSV/Markdown) y un **script mínimo ejecutable en Python** que evalúe 10 casos contra dos modelos y produzca la tabla de aciertos, latencia y coste por 1.000 casos.

### Hito 4 — Piezas de posicionamiento senior / consultoría especializada (`v0.3+`)

- **[Evolutivo · `prioridad:alta`]** Poblar `referencia/decisiones/` (actualmente vacía) con 4–5 **decisiones de criterio / arquitectura (ADRs)** de alto impacto profesional:
  1. *Reglas y RPA vs. LLM: cómo decidir en procesos empresariales reales*.
  2. *RAG vs. contexto largo: criterio por coste, frescura y trazabilidad*.
  3. *Cuándo NO montar una arquitectura multiagente*.
  4. *Cómo estimar el ROI y el coste real de un piloto de IA (incluyendo revisión humana)*.
  5. *Salida de datos y privacidad: SaaS, API empresarial o pesos abiertos en local*.
- **[Evolutivo · `prioridad:media`]** Avanzar en Etapa 2 (Ingeniería: contexto, estado, recuperación y evaluación) y Etapa 3 (Patrones agénticos) priorizando problemas reales y aprendizajes del laboratorio propio (modelos locales vs. API, evaluación reproducible, control de presupuestos).
- **[Evolutivo · `prioridad:baja`]** Definir un formato breve de difusión (resumen ejecutivo citable para LinkedIn por cada pieza relevante publicada, enlazando a la web del atlas).

---

## 4. Convención de trabajo y GitHub

- **Ramas por cambio:** `fix/...`, `refactor/...`, `feat/...`, `docs/...`.
- **Etiquetas sugeridas si se abre backlog en GitHub:** `tipo:correctivo`, `tipo:refactor`, `tipo:deuda`, `tipo:evolutivo`; `prioridad:alta|media|baja`; `area:contenido|web|scripts|catalogo`.
- **Puerta de publicación:** ningún cambio llega a `origin/main` sin pasar los scripts de comprobación y sin aprobación humana del texto en español.
