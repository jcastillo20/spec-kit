---
description: Analyze banking artifacts against the Santander constitution without modifying them.
strategy: wrap
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
  ps: scripts/powershell/check-prerequisites.ps1 -Json -RequireTasks -IncludeTasks
  py: scripts/python/check_prerequisites.py --json --require-tasks --include-tasks
---

{CORE_TEMPLATE}

## Santander Banking Mandatory Override

Ejecutar `specify banking validate --stage tasks --json` e incorporar sus incumplimientos al
informe en español. Analyze es no destructivo: reporta la brecha, pero no modifica artefactos.

- Emitir el reporte y todos los hallazgos en español.
- Comparar Constitución, Specification, Plan y Tasks en ese orden de autoridad.
- Comparar también `Knowledge Context` con `knowledge/knowledge-index.md`: informar módulos faltantes,
  módulos activados sin evidencia y casos de estudio tratados incorrectamente como autoridad.
- Clasificar cada resultado como incumplimiento constitucional, desviación del arquetipo,
  recomendación técnica o evidencia insuficiente; no mezclar esas categorías.
- Informar severidad, ubicación, regla constitucional, explicación, recomendación y si bloquea.
- Tratar como CRITICAL perfiles mezclados, gates fallidos, exposición de datos, ausencia de pruebas
  de comportamiento, edición de codegen o tareas de implementación sin trazabilidad.
- Señalar capacidades activadas sin evidencia y obligaciones activas sin tarea verificable.
- Mantener el análisis no destructivo; no corregir artefactos en este comando.
