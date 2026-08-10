---
description: Create or update a banking feature specification governed by the Santander constitution.
strategy: wrap
handoffs:
  - label: Build Technical Plan
    agent: speckit.plan
    prompt: Create a plan for the spec. I am building with...
  - label: Clarify Spec Requirements
    agent: speckit.clarify
    prompt: Clarify specification requirements
    send: true
---

{CORE_TEMPLATE}

## Santander Banking Mandatory Override

Estas reglas prevalecen sobre cualquier ejemplo o default genérico anterior:

1. Usar el `spec-template` resuelto por el stack de presets. No reconstruir la estructura desde
   memoria ni sustituirla por el template core.
2. Leer `.specify/memory/constitution.md` y las referencias de
   `.specify/presets/santander-banking/references/` antes de redactar.
   Leer también `knowledge/knowledge-index.md` y su lectura mínima común; no cargar módulos
   condicionales como requisitos ni elegir tecnologías durante Specification.
3. Exigir exactamente un perfil: `santander-spring-boot` o `arsenal`; un híbrido bloquea el flujo.
4. Detectar la versión desde evidencia del proyecto. `UNKNOWN` requiere criterio de descubrimiento.
5. Completar `Santander Context`, capacidades, decisiones obligatorias y aceptación constitucional
   antes de declarar la Specification lista.
6. Redactar en español todo contenido destinado a personas. Conservar nombres técnicos, archivos,
   IDs y headings estructurales cuando sean necesarios para compatibilidad.
7. Crear en el checklist una sección `Constitution Alignment`. No aprobarla si falta un heading
   obligatorio del template resuelto o una decisión aplicable.
8. Inspeccionar el `spec.md` escrito; el mensaje de éxito no sustituye la validación del archivo real.
9. Ejecutar `specify banking validate --stage specify --json`. No declarar la Specification lista
   mientras el comando devuelva un incumplimiento.
