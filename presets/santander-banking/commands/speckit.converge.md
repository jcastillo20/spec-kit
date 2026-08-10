---
description: Converge banking implementation work while preserving constitutional authority.
strategy: wrap
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
  ps: scripts/powershell/check-prerequisites.ps1 -Json -RequireTasks -IncludeTasks
  py: scripts/python/check_prerequisites.py --json --require-tasks --include-tasks
---

{CORE_TEMPLATE}

## Santander Banking Mandatory Override

Ejecutar `specify banking validate --stage tasks --json` y convertir cada incumplimiento aplicable
en una tarea trazable, sin rebajar las reglas constitucionales.

- Explicar en español toda brecha y tarea agregada.
- Considerar primero brechas constitucionales, luego funcionales y por último mejoras opcionales.
- Usar únicamente conocimiento activado en `Plan > Knowledge Context`; una recomendación no se
  convierte en trabajo pendiente sin trazabilidad y justificación.
- No cerrar una brecha constitucional mediante una excepción local o reduciendo pruebas.
- Cada nueva tarea debe conservar trazabilidad y ruta exacta.
