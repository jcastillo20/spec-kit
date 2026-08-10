---
description: Execute banking implementation planning with mandatory constitution gates.
strategy: wrap
handoffs:
  - label: Create Tasks
    agent: speckit.tasks
    prompt: Break the plan into tasks
    send: true
  - label: Create Checklist
    agent: speckit.checklist
    prompt: Create a checklist for the following domain...
scripts:
  sh: scripts/bash/setup-plan.sh --json
  ps: scripts/powershell/setup-plan.ps1 -Json
  py: scripts/python/setup_plan.py --json
---

{CORE_TEMPLATE}

## Santander Banking Mandatory Override

- Redactar en español Summary, contexto, research, decisiones, riesgos y justificaciones.
- Leer `knowledge/knowledge-index.md`, la sección completa del perfil detectado en
  `knowledge/knowledge-base.md` y únicamente los módulos activados por capacidades demostradas.
- Completar `Knowledge Context` con perfil, módulos activados, casos opcionales y módulos
  descartados. Una decisión tomada desde la biblioteca debe conservar alternativa, coste y fuente.
- Tratar `knowledge/case-studies/` como evidencia secundaria no normativa; nunca derivar un `MUST`
  desde un caso ni copiar todas sus capacidades a una solución nueva.
- Ejecutar Constitution Check antes de research y después del diseño.
- Resolver perfil, versión y estructura desde evidencia. `UNKNOWN` puede originar research, pero no
  puede aprobar el gate final sin evidencia o una condición explícita que bloquee implementación.
- Documentar contratos, datos, seguridad, JWT, resiliencia, consistencia, observabilidad, pruebas,
  migración/rollback y simplicidad cuando apliquen.
- Registrar toda complejidad adicional y su alternativa más simple.
- Si un gate falla, detener el avance a Tasks y explicar en español regla, evidencia faltante y
  acción correctiva.
- Al finalizar, ejecutar `specify banking validate --stage plan --json`; un resultado fallido
  bloquea el handoff a Tasks.
