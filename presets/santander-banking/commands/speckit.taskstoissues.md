---
description: Convert banking tasks into traceable issues with Spanish descriptions.
strategy: wrap
tools: ['github/github-mcp-server/list_issues', 'github/github-mcp-server/issue_write']
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
  ps: scripts/powershell/check-prerequisites.ps1 -Json -RequireTasks -IncludeTasks
  py: scripts/python/check_prerequisites.py --json --require-tasks --include-tasks
---

{CORE_TEMPLATE}

## Santander Banking Mandatory Override

Ejecutar `specify banking validate --stage tasks --json` antes de crear issues. No publicar issues
si falta cobertura constitucional obligatoria.

Redactar títulos, descripciones, criterios y dependencias de issues en español. Conservar IDs de
tarea y referencias constitucionales. No crear issues para contenido opcional no justificado ni
eliminar controles bancarios al simplificar la descripción.
Las referencias de conocimiento deben conservar su carácter consultivo; no presentar un caso de
estudio o patrón opcional como mandato constitucional.
