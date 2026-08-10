---
description: Clarify a banking specification under the Santander constitution.
strategy: wrap
handoffs:
  - label: Build Technical Plan
    agent: speckit.plan
    prompt: Create a plan for the spec. I am building with...
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --paths-only
  ps: scripts/powershell/check-prerequisites.ps1 -Json -PathsOnly
  py: scripts/python/check_prerequisites.py --json --paths-only
---

{CORE_TEMPLATE}

## Santander Banking Mandatory Override

Después de aplicar las aclaraciones, ejecutar `specify banking validate --stage specify --json`.
Una aclaración no puede eliminar ni degradar un dato constitucional obligatorio.

- Formular preguntas, opciones, recomendaciones y explicaciones en español.
- Consultar `knowledge/knowledge-index.md` y `knowledge/software-engineering/decision-method.md`;
  usar sus preguntas de contexto sin convertir sus opciones técnicas en una solución preseleccionada.
- Preguntar solo cuando respuestas incompatibles cambien alcance, seguridad, consistencia,
  arquitectura o aceptación; en los demás casos registrar el default constitucional como supuesto.
- Priorizar perfil/versión, datos sensibles, frontera JWT/autorización, consistencia, resiliencia y
  observabilidad consultada al cliente.
- Integrar cada respuesta en `Santander Context` y en el requisito o criterio afectado.
- No permitir que una aclaración rebaje una obligación constitucional ni active tecnología sin
  evidencia del requisito o repositorio.
