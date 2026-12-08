#!/usr/bin/env python3
"""Prepara el directorio temporal `.site_docs/` para compilar la web con MkDocs.

Copia únicamente el contenido público del repositorio sin mover ningún archivo
original, de modo que GitHub y MkDocs comparten exactamente las mismas fuentes.

Uso:
    python3 scripts/prepare_site.py
"""

from __future__ import annotations

import shutil
from pathlib import Path

ARCHIVOS_RAIZ = [
    "README.md",
    "INDEX.md",
    "GLOSSARY.md",
    "ROADMAP.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "AGENTS.md",
    "GOVERNANCE.md",
    "MAINTENANCE.md",
    "CODE_OF_CONDUCT.md",
    "LICENSE",
    "LICENSE-CONTENT.md",
    "llms.txt",
]

DIRECTORIOS = [
    "camino",
    "catalogo",
    "recetas",
    "referencia",
    "assets",
]

ASSETS_EXCLUIDOS = {
    "banner.html",
    "palette.html",
    "prompt-banner.md",
    "home.md",
}


def main() -> int:
    raiz = Path(__file__).resolve().parent.parent
    destino = raiz / ".site_docs"
    if destino.exists():
        shutil.rmtree(destino)
    destino.mkdir(parents=True)

    for nombre in ARCHIVOS_RAIZ:
        origen = raiz / nombre
        if origen.exists():
            shutil.copy2(origen, destino / nombre)

    portada = raiz / "assets" / "home.md"
    if portada.exists():
        shutil.copy2(portada, destino / "README.md")

    for carpeta in DIRECTORIOS:
        origen = raiz / carpeta
        if not origen.exists():
            continue
        shutil.copytree(
            origen,
            destino / carpeta,
            ignore=shutil.ignore_patterns(".gitkeep", *ASSETS_EXCLUIDOS),
        )

    print(f"Preparado {destino} para MkDocs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
