---
description: Generate banking implementation tasks with mandatory constitutional coverage.
strategy: wrap
handoffs:
  - label: Analyze For Consistency
    agent: speckit.analyze
    prompt: Run a project analysis for consistency
    send: true
  - label: Implement Project
    agent: speckit.implement
    prompt: Start the implementation in phases
    send: true
scripts:
  sh: scripts/bash/setup-tasks.sh --json
  ps: scripts/powershell/setup-tasks.ps1 -Json
  py: scripts/python/setup_tasks.py --json
---

{CORE_TEMPLATE}

## Santander Banking Mandatory Override

La regla core que presenta las pruebas como opcionales queda expresamente reemplazada:

- Toda modificación de comportamiento MUST incluir pruebas unitarias.
- Agregar pruebas de integración, contrato y arquitectura según límites y riesgo.
- Generar primero `Constitutional Task Coverage`; después tareas funcionales y finalmente tareas
  opcionales justificadas.
- Propagar únicamente decisiones y módulos registrados en `Plan > Knowledge Context`. Una ficha de
  conocimiento o caso de estudio no crea por sí sola una tarea ni una dependencia.
- Redactar en español todas las descripciones, propósitos, checkpoints y explicaciones de tareas.
- Cada tarea debe enlazar historia, requisito, regla activa o prerrequisito global y contener rutas.
- No generar Tasks si el Plan mantiene un Constitution Check fallido.
- Antes de generar, ejecutar `specify banking validate --stage plan --json`. Después de escribir
  `tasks.md`, ejecutar `specify banking validate --stage tasks --json` y corregir cualquier fallo.
