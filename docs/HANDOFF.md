# HANDOFF — AI Atlas

> **Última actualización:** 2026-12-08 (cierre de Hitos 1 y 2)  
> **Propósito:** ficha de entrada para retomar el proyecto en cualquier sesión nueva sin perder contexto, estado, comandos ni reglas.

---

## 1. Resumen y estado actual

**AI Atlas** (`https://github.com/JDombriz/ai-atlas`, público, rama `main`) es un repositorio de documentación y criterio técnico-negocio sobre inteligencia artificial en español (canónico) con traducción simultánea al inglés (`*.en.md`), publicado como sitio web estático en **https://jdombriz.github.io/ai-atlas/**.

### Estado verificado (2026-12-08)
- **Git local vs. remoto:** sincronizados en `main` tras publicar Hito 1 (PR #1) y Hito 2 + rediseño visual Sunset (PRs #2–#6). Árbol de trabajo limpio.
- **Sitio web en producción:** `https://jdombriz.github.io/ai-atlas/` (MkDocs Material + GitHub Pages en modo GitHub Actions, desplegado automáticamente por [.github/workflows/pages.yml](../.github/workflows/pages.yml), HTTPS forzado, enlazado desde *About* y la cabecera de [README.md](../README.md)).
- **Identidad visual unificada (paleta Sunset):**
  - Colores: Deep blue `#253660`, Twilight plum `#645181`, Rose magenta `#B66E9B`, Coral orange `#F39871`, Ember red `#D95240` (modo claro y modo oscuro `#141829`).
  - Tipografía: `Inter` + `JetBrains Mono`.
  - Logotipo y favicon propios: [assets/logo.svg](../assets/logo.svg) y [assets/favicon.svg](../assets/favicon.svg).
  - Portada *landing* dedicada de la web: [assets/home.md](../assets/home.md) (copiada como `README.md` en `.site_docs/` por [scripts/prepare_site.py](../scripts/prepare_site.py) para no colisionar con `INDEX.md` en macOS ni alterar el `README.md` de GitHub).
  - 28 bandas SVG (`assets/bandas/`), [assets/banner.jpg](../assets/banner.jpg), [assets/social-preview.jpg](../assets/social-preview.jpg) (subida en GitHub *Settings → Social preview*) y badges de `README.md` unificados en Sunset.
- **Releases en GitHub:** `v0.1` (Etapa 0 completa, 10-oct-2026). Entrega 1 publicada sin release el 22-oct-2026.
- **Contenido publicado:**
  - Etapa 0 completa (`publicada`, 6 páginas + índice + práctica tuteada + recursos + `00-punto-de-partida.md`, en ES/EN).
  - Etapa 1 parcial (`README.md` en `borrador`, páginas 1–3 publicadas en ES/EN con diagramas Mermaid; faltan páginas 4–5 y práctica).
  - Catálogo: 20 fichas (12 en `investigacion/`, 8 en `modelos/`; `gemini-4-argon.md` en `estado: en-revision`). Otras 5 categorías vacías.
  - Recetas: 1 (`recetas/banco-de-diez-casos.md` en `borrador`, con `.en.md` y diagrama Mermaid).
  - Referencia (`comparativas/` y `decisiones/`): vacías.
- **GitHub Actions:** [index.yml](../.github/workflows/index.yml), [verificar-enlaces.yml](../.github/workflows/verificar-enlaces.yml) y [pages.yml](../.github/workflows/pages.yml) en verde.

---

## 2. Dirección estratégica acordada

Detallada en [docs/PLAN-REORIENTACION.md](PLAN-REORIENTACION.md):
1. **Experiencia amigable y visual** *(Hitos 1 y 2 completados)*: sitio web estático con MkDocs Material, paleta Sunset, logotipo propio, diagramas y entregas por hitos sin calendario semanal rígido.
2. **Activo público elástico para el perfil profesional:** respaldar tanto roles internos (preventa tecnológica, desarrollo de negocio, arquitectura de soluciones) como consultoría especializada independiente en IA y automatización inteligente, priorizando criterio técnico-negocio, código ejecutable y decisiones de arquitectura (`referencia/decisiones/`).

---

## 3. Entorno y puerta de calidad

- **Scripts de validación:** Python 3 estándar (sin dependencias).
- **Compilación de la web:** entorno virtual local `.venv/` (ignorado en Git) con [requirements-docs.txt](../requirements-docs.txt) (`mkdocs-material` + `markdown-callouts`).

Antes de dar cualquier cambio por terminado o preparar un *push*, ejecutar siempre:

```bash
python3 scripts/build_index.py
python3 scripts/check_frontmatter.py
python3 scripts/check_relative_links.py
python3 scripts/check_verbatim.py
python3 scripts/prepare_site.py && NO_MKDOCS_2_WARNING=1 .venv/bin/mkdocs build --strict
```

- **Archivos generados automáticamente (no editar a mano):** [INDEX.md](../INDEX.md), [GLOSSARY.md](../GLOSSARY.md) y [llms.txt](../llms.txt).
- **Previsualización local de la web:** `python3 scripts/prepare_site.py && NO_MKDOCS_2_WARNING=1 .venv/bin/mkdocs serve`.
- **Regeneración de bandas SVG:** `python3 scripts/make_bands.py`.

---

## 4. Invariantes y reglas no negociables

1. **Revisión humana antes de publicar:** nada llega a `origin/main` sin aprobación explícita del autor sobre el texto en español.
2. **Firma humana en el catálogo:** un asistente de IA nunca rellena `verificado_por` ni verifica recursos por su cuenta (ver [AGENTS.md](../AGENTS.md)).
3. **Regla de fuentes externas:** ninguna página del camino se sostiene con una sola fuente externa; toda afirmación con cifra lleva origen y fecha de consulta.
4. **Español canónico + inglés hermano:** primero se aprueba el español y después se traduce a `*.en.md`.
5. **Privacidad estricta:** este repositorio es **público**. Nunca incluir nombres de empleadores, clientes, terceros, propuestas internas ni datos confidenciales en ningún archivo del repositorio (incluidos `docs/` y mensajes de commit). Tampoco mencionar certificaciones en «Autoría» de `README.md`. Usar correo `noreply` de GitHub (`34607664+JDombriz@users.noreply.github.com`) en commits.
6. **Autoría:** «Pepe» en pies de página y `verificado_por: pepe`; «José Domingo Dombriz» en copyright/licencias.

---

## 5. Documentos clave de referencia

- [docs/PLAN-REORIENTACION.md](PLAN-REORIENTACION.md) — diagnóstico, decisiones y backlog en 4 hitos (Hitos 1 y 2 completados).
- [AGENTS.md](../AGENTS.md) — reglas para asistentes de IA y criterio de fuentes externas.
- [ROADMAP.md](../ROADMAP.md) — hoja de ruta pública por hitos.
- [INDEX.md](../INDEX.md) y [llms.txt](../llms.txt) — mapa completo del contenido publicado.
- `_trabajo/ESTADO.md` — histórico detallado anterior a este handoff (carpeta local ignorada por Git).

---

## 6. Próximos pasos para la siguiente sesión

1. **Hito 3 (`Release v0.2` — Cierre de Etapa 1):**
   - Redactar páginas 4 (*El coste de un uso repetido*) y 5 (*Los límites: cuándo el modelo no es la herramienta*) + práctica de cierre de la Etapa 1 (ES y EN).
   - Añadir a [recetas/banco-de-diez-casos.md](../recetas/banco-de-diez-casos.md) una **plantilla copiable** (CSV/Markdown) y un **script mínimo ejecutable en Python** que evalúe 10 casos y calcule aciertos, latencia y coste por 1 000 casos.
   - Pasar a `estado: publicado` `camino/etapa-1-uso-profesional/README.md` y `recetas/banco-de-diez-casos.md`, y crear la **Release `v0.2`** en GitHub.
2. **Hito 4 (`v0.3+` — Posicionamiento senior / consultoría especializada):**
   - Poblar `referencia/decisiones/` con las 5 ADRs clave (*Reglas/RPA vs. LLM*, *RAG vs. contexto largo*, *Cuándo NO usar multiagente*, *ROI real de un piloto*, *Privacidad y salida de datos*).
   - Avanzar Etapa 2 (Ingeniería: contexto, estado, recuperación y evaluación).
