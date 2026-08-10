---
description: Implement banking tasks only after mandatory Santander governance checks pass.
strategy: wrap
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
  ps: scripts/powershell/check-prerequisites.ps1 -Json -RequireTasks -IncludeTasks
  py: scripts/python/check_prerequisites.py --json --require-tasks --include-tasks
---

{CORE_TEMPLATE}

## Santander Banking Mandatory Override

Antes de modificar código:

1. Ejecutar `specify banking validate --stage implement --json`. Un resultado fallido detiene la
   implementación antes de modificar código.
2. Confirmar que Specification, Plan, Tasks y checklists existen y no tienen gates fallidos.
3. Confirmar un único perfil permitido y versión detectada.
4. Verificar pruebas obligatorias y trazabilidad de cada tarea.
5. Detenerse ante una violación CRITICAL; no solicitar permiso para ignorar la Constitución.

Durante la ejecución, redactar en español avances, errores y bloqueos. No editar código generado,
no introducir dependencias sin justificación y no marcar tareas completas sin evidencia verificable.
Consultar solamente la guía del perfil y los módulos registrados en `Plan > Knowledge Context` que
correspondan a la tarea actual. La biblioteca orienta la implementación, pero no amplía el alcance.
