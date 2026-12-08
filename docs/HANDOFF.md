# HANDOFF — AI Atlas

> **Última actualización:** 2026-12-08  
> **Propósito:** ficha de entrada para retomar el proyecto en cualquier sesión nueva sin perder contexto, estado, comandos ni reglas.

---

## 1. Resumen y estado actual

**AI Atlas** (`https://github.com/JDombriz/ai-atlas`, público, rama `main`) es un repositorio de documentación sobre inteligencia artificial en español (canónico) con traducción simultánea al inglés (`*.en.md`), organizado en seis etapas (`camino/`), catálogo de recursos (`catalogo/`), recetas (`recetas/`) y referencia (`referencia/`).

### Estado verificado (2026-12-08)
- **Git local vs. remoto:** `origin/main` en `80a2a21` (Hito 1 fusionado mediante PR #1). Hito 2 preparado en local pendiente de revisión/publicación.
- **Cambios locales sin commitear (Hito 2):** `mkdocs.yml`, `assets/extra.css`, `requirements-docs.txt`, `scripts/prepare_site.py`, `.github/workflows/pages.yml`, diagramas Mermaid (ES/EN) en páginas 1–3 de Etapa 1 y `recetas/banco-de-diez-casos.md`, blindaje de scripts frente a `.site_docs`/`.venv`/`site`, y actualización de `ROADMAP.md`, `CHANGELOG.md` y `docs/HANDOFF.md`.
- **Releases en GitHub:** `v0.1` (Etapa 0 completa, 10-oct-2026). Entrega 1 publicada sin release el 22-oct-2026.
- **Contenido publicado:**
  - Etapa 0 completa (`publicada`, 6 páginas + índice + práctica + recursos + `00-punto-de-partida.md`, en ES/EN).
  - Etapa 1 parcial (`README.md` en `borrador`, páginas 1–3 publicadas en ES/EN; faltan páginas 4–5 y práctica).
  - Catálogo: 20 fichas activas (12 en `investigacion/`, 8 en `modelos/`). Otras 5 categorías vacías.
  - Recetas: 1 (`recetas/banco-de-diez-casos.md` en `borrador`, con `.en.md`).
  - Referencia (`comparativas/` y `decisiones/`): vacías.
- **GitHub Actions:** workflows [index.yml](../.github/workflows/index.yml) y [verificar-enlaces.yml](../.github/workflows/verificar-enlaces.yml) en verde (`✓` en las últimas ejecuciones semanales; 0 issues abiertos).
- **Pendiente manual en GitHub:** `usesCustomOpenGraphImage: false` (falta subir `assets/social-preview.jpg` en *Settings → Social preview*).

---

## 2. Dirección estratégica acordada

Se ha definido un plan de reorientación en [docs/PLAN-REORIENTACION.md](PLAN-REORIENTACION.md) con dos objetivos:
1. **Hacer el proyecto más amigable y visual:** publicar sitio web estático automático en GitHub Pages, añadir diagramas en Etapa 1/recetas, limpiar la burocracia de la raíz y ofrecer código/plantillas copiables.
2. **Alinearlo de forma elástica con el perfil profesional del autor:** posicionarlo como activo público de criterio técnico-negocio en IA y automatización inteligente, útil tanto para roles internos (preventa tecnológica, desarrollo de negocio, arquitectura de soluciones) como para consultoría especializada independiente.

---

## 3. Entorno y puerta de calidad

No requiere dependencias externas para los scripts actuales (Python 3 estándar). Antes de dar cualquier cambio por terminado o preparar un *push*, ejecutar siempre:

```bash
python3 scripts/check_frontmatter.py
python3 scripts/check_relative_links.py
python3 scripts/check_verbatim.py
python3 scripts/build_index.py
python3 scripts/prepare_site.py && NO_MKDOCS_2_WARNING=1 .venv/bin/mkdocs build --strict
```

- **Archivos generados automáticamente (no editar a mano):** [INDEX.md](../INDEX.md), [GLOSSARY.md](../GLOSSARY.md) y [llms.txt](../llms.txt).
- **Previsualización local de páginas:** `python3 scripts/preview_page.py`.
- **Generación de bandas SVG:** `python3 scripts/make_bands.py`.

---

## 4. Invariantes y reglas no negociables

1. **Revisión humana antes de publicar:** nada llega a `origin/main` sin aprobación explícita del autor sobre el texto en español.
2. **Firma humana en el catálogo:** un asistente de IA nunca rellena `verificado_por` ni verifica recursos por su cuenta (ver [AGENTS.md](../AGENTS.md)).
3. **Regla de fuentes externas:** ninguna página del camino se sostiene con una sola fuente externa; toda afirmación con cifra lleva origen y fecha de consulta.
4. **Español canónico + inglés hermano:** primero se aprueba el español y después se traduce a `*.en.md`.
5. **Privacidad estricta:** este repositorio es **público**. Nunca incluir nombres de empleadores, clientes, terceros, propuestas internas ni datos confidenciales en ningún archivo del repositorio (incluidos `docs/` y mensajes de commit). Usar correo `noreply` de GitHub en commits.
6. **Autoría:** «Pepe» en pies de página y `verificado_por: pepe`; «José Domingo Dombriz» en copyright/licencias.

---

## 5. Documentos clave de referencia

- [docs/PLAN-REORIENTACION.md](PLAN-REORIENTACION.md) — diagnóstico, decisiones y backlog en 4 hitos.
- [AGENTS.md](../AGENTS.md) — reglas para asistentes de IA y criterio de fuentes externas.
- [ROADMAP.md](../ROADMAP.md) — calendario actual (pendiente de actualizar en Hito 1).
- [INDEX.md](../INDEX.md) y [llms.txt](../llms.txt) — mapa completo del contenido publicado.
- `_trabajo/ESTADO.md` — histórico detallado anterior a este handoff (carpeta local no versionada).

---

## 6. Próximos pasos para la siguiente sesión

1. **Publicar Hito 2** (crear rama/PR y fusionar en `main`) y activar **GitHub Pages → Source: GitHub Actions** en *Settings → Pages* del repositorio (además de subir `assets/social-preview.jpg` en *Settings → Social preview*).
2. **Ejecutar Hito 3 (`Release v0.2`):**
   - Redactar páginas 4 (*coste de un uso repetido*) y 5 (*límites*) + práctica de cierre de la Etapa 1 (ES y EN).
   - Añadir script ejecutable en Python y plantilla copiable (CSV/Markdown) a `recetas/banco-de-diez-casos.md`.
3. **Ejecutar Hito 4 (`v0.3+`):** abrir `referencia/decisiones/` con las 5 ADRs de criterio técnico-negocio y avanzar Etapa 2.
