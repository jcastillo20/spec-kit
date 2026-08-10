# Implementation Plan: [FEATURE]

**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [link]

**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/speckit-plan` command; its definition describes the execution workflow.

## Summary

[Extract from feature spec: primary requirement + technical approach from research]

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: [e.g., Python 3.11, Swift 5.9, Rust 1.75 or NEEDS CLARIFICATION]

**Primary Dependencies**: [e.g., FastAPI, UIKit, LLVM or NEEDS CLARIFICATION]

**Storage**: [if applicable, e.g., PostgreSQL, CoreData, files or N/A]

**Testing**: [e.g., pytest, XCTest, cargo test or NEEDS CLARIFICATION]

**Target Platform**: [e.g., Linux server, iOS 15+, WASM or NEEDS CLARIFICATION]

**Project Type**: [e.g., library/cli/web-service/mobile-app/compiler/desktop-app or NEEDS CLARIFICATION]

**Performance Goals**: [domain-specific, e.g., 1000 req/s, 10k lines/sec, 60 fps or NEEDS CLARIFICATION]

**Constraints**: [domain-specific, e.g., <200ms p95, <100MB memory, offline-capable or NEEDS CLARIFICATION]

**Scale/Scope**: [domain-specific, e.g., 10k users, 1M LOC, 50 screens or NEEDS CLARIFICATION]

## Knowledge Context

Document the exact non-normative knowledge selected through
`.specify/presets/santander-banking/knowledge/knowledge-index.md`. The Constitution remains the
mandatory authority and repository evidence remains authoritative for version and actual layout.

- **Archetype knowledge**: [arsenal or santander-spring-boot; sections and evidence consulted]
- **Activated modules**: [module paths and the demonstrated capability that activates each, or NONE]
- **Case studies**: [optional anonymized case and reason for consulting it, or NONE]
- **Rejected modules**: [modules considered but not applicable, with reason, or NONE]

For every technical choice taken from the library, record the problem, selected option, simpler
alternative, benefit, cost/risk and applicable constitutional rule. A module or case study MUST NOT
activate a technology by itself.

## Constitution Check

*GATE: MUST pass before research and MUST be re-checked after design.*

- [ ] **Contexto resuelto:** arquetipo declarado (`santander-spring-boot` o `arsenal`), versión
  detectada y capacidades inferidas, con evidencia y supuestos registrados.
- [ ] **Trazabilidad:** cada decisión técnica y requisito no funcional enlaza un requisito,
  principio, regla de perfil o capacidad activa; no se promueve una práctica observada a norma.
- [ ] **Arquitectura:** se respetan estructura y límites del arquetipo; no se mezclan perfiles y
  cualquier capacidad opcional tiene una necesidad demostrable.
- [ ] **Contratos y datos:** contratos versionados, codegen reproducible y no editable; modelos,
  validación declarativa, invariantes, migraciones y tratamiento de datos definidos cuando aplican.
- [ ] **Seguridad:** autenticación/autorización tienen responsable; JWT se valida completamente
  antes del uso de negocio; secretos y datos sensibles no aparecen en código, logs ni errores.
- [ ] **Calidad:** estrategia de pruebas por riesgo y criterios de aceptación, cobertura mínima
  oficial de 90% y objetivo 100% razonable; el equipo deja build y análisis corporativo reproducibles.
- [ ] **Resiliencia y consistencia:** HTTP, mensajería y operaciones repetibles resuelven timeout,
  retry, circuit breaker, idempotencia, duplicados, fallback y fallo parcial según apliquen.
- [ ] **Operación:** logs estructurados y sanitizados a consola; correlation/trace ID cuando exista;
  observabilidad avanzada queda registrada como aceptada, rechazada o no aplicable por cliente.
- [ ] **Simplicidad:** dependencias, patrones e infraestructura son proporcionales al problema y no
  existe una alternativa más simple que satisfaga los mismos requisitos.

Si un gate falla, el Plan MUST resolverlo antes de implementar. La Constitución no admite una
excepción local: una regla incompatible requiere enmienda constitucional previa.

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit-plan command output)
├── research.md          # Phase 0 output (/speckit-plan command)
├── data-model.md        # Phase 1 output (/speckit-plan command)
├── quickstart.md        # Phase 1 output (/speckit-plan command)
├── contracts/           # Phase 1 output (/speckit-plan command)
└── tasks.md             # Phase 2 output (/speckit-tasks command - NOT created by /speckit-plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
# [REMOVE IF UNUSED] Option 1: Single project (DEFAULT)
src/
├── models/
├── services/
├── cli/
└── lib/

tests/
├── contract/
├── integration/
└── unit/

# [REMOVE IF UNUSED] Option 2: Web application (when "frontend" + "backend" detected)
backend/
├── src/
│   ├── models/
│   ├── services/
│   └── api/
└── tests/

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   └── services/
└── tests/

# [REMOVE IF UNUSED] Option 3: Mobile + API (when "iOS/Android" detected)
api/
└── [same as backend above]

ios/ or android/
└── [platform-specific structure: feature modules, UI flows, platform tests]
```

**Structure Decision**: [Document the selected structure and reference the real
directories captured above]

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
