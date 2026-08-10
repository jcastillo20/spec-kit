# Etapa 2 — Paquete constitucional portable

## Resultado

Se incorporó el preset bundled `santander-banking` como unidad de distribución de la Constitución
bancaria. La modalidad continúa siendo opt-in y no modifica el comportamiento genérico de Spec Kit.

## Activación soportada

```text
specify init <proyecto> --integration <agente> --preset santander-banking
```

El flujo de init ya existente instala el preset antes de materializar la Constitución. Los tests de
esta etapa comprueban que la resolución selecciona la Constitución bancaria y que luego se crea:

```text
.specify/memory/constitution.md
```

## Contenido incorporado

### Constitución 2.0.1

La versión portable parte de la Constitución 2.0.0 y aplica un incremento PATCH, sin cambiar
obligaciones:

- registra las referencias portables que acompañan la instalación;
- atribuye `DEC-012` únicamente a la validación de host keys SFTP;
- elimina la asociación visual incorrecta entre DEC-012 y las reglas de Blob Storage;
- actualiza la fecha de enmienda a 2026-08-01.

### Registro de decisiones

`references/decision-registry.md` contiene DEC-001 a DEC-021, su alcance y las decisiones
superadas. Deja explícito que una decisión no activa por sí sola una capacidad opcional.

### Índice de trazabilidad

`references/traceability-index.md` explica:

- prefijos `DEC-*`, `SSB-*`, `ARS-*` y `PRJ-ARS-*`;
- categorías ARCH, STRUCT, INT, PAT, TEST, SEC, OBS y GOV;
- familias citadas por la Constitución;
- condición no normativa de las prácticas observadas en proyectos.

### Glosario

`references/glossary.md` explica en español los acrónimos y términos técnicos necesarios para
interpretar los artefactos bancarios sin traducir identificadores incompatiblemente.

## Empaquetado

- El preset está registrado como bundled en `presets/catalog.json`.
- `pyproject.toml` lo incorpora al `core_pack` del wheel.
- El contrato genérico de presets bundled verifica automáticamente su inclusión.

## Tests

Se agregó `tests/test_santander_banking_preset.py` para validar:

- manifest, versión y template declarado;
- presencia de ambos perfiles;
- registro completo DEC-001 a DEC-021;
- familias de trazabilidad y términos del glosario;
- catálogo y configuración del wheel;
- precedencia sobre la Constitución core;
- materialización real en `.specify/memory/constitution.md`.

También se agregó un guard explícito a `tests/contract/test_wheel_bundled_presets.py`.

## Fuera de alcance de esta etapa

- Templates de Specification, Plan y Tasks.
- Overrides de comandos y política de idioma de generación.
- Gates deterministas.
- Migración de Constituciones preexistentes.
- Prueba de humo completa con un agente.

Esos puntos se desarrollan en las siguientes etapas para mantener commits aislados y reversibles.

