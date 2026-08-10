---
description: Amend the Santander banking constitution under its own governance rules.
strategy: wrap
handoffs:
  - label: Build Specification
    agent: speckit.specify
    prompt: Implement the feature specification based on the updated constitution. I want to build...
---

{CORE_TEMPLATE}

## Santander Banking Mandatory Override

Esta Constitución fue ratificada y no debe sustituirse por una Constitución genérica. Toda
modificación requiere rationale, impacto, decisión, SemVer, fecha, migración y propagación. Mantener
separados los perfiles `santander-spring-boot` y `arsenal`, conservar las referencias portables y
redactar en español el contenido normativo destinado a personas.

La biblioteca de `knowledge/` no es normativa. Una práctica técnica solo puede elevarse a obligación
mediante decisión aprobada, trazabilidad, impacto SemVer y propagación explícita; nunca por aparecer
en un módulo o caso de estudio.
