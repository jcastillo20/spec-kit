---
description: Generate a banking requirements-quality checklist in Spanish.
strategy: wrap
scripts:
  sh: scripts/bash/check-prerequisites.sh --json
  ps: scripts/powershell/check-prerequisites.ps1 -Json
  py: scripts/python/check_prerequisites.py --json
---

{CORE_TEMPLATE}

## Santander Banking Mandatory Override

Ejecutar `specify banking validate --stage specify --json` antes de aprobar el checklist. Los
controles constitucionales son obligatorios; los controles core adicionales dependen del dominio.

- Redactar categorías, controles, notas y explicaciones en español.
- Incluir controles constitucionales aplicables antes de controles genéricos opcionales.
- Usar `knowledge/knowledge-index.md` para añadir controles de calidad solo de las capacidades
  activas; mantener separados obligaciones constitucionales y recomendaciones de la biblioteca.
- Validar calidad y completitud de requisitos; no convertir el checklist en una lista de ejecución.
- Cada control debe referenciar requisito, principio, perfil o capacidad y ser verificable.
