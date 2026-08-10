# Etapa 5 — Pruebas de humo y guía operativa

## Proyecto nuevo

Abrir PowerShell, CMD o Git Bash en la carpeta donde se creará el proyecto y ejecutar:

```text
specify init MiProyecto --integration codex --preset santander-banking
cd MiProyecto
specify banking validate --stage constitution
```

Para Gemini, cambiar únicamente `--integration codex` por `--integration gemini`.

El init correcto debe dejar:

- `.specify/memory/constitution.md` en versión 2.0.1;
- `.specify/presets/santander-banking/` con templates, comandos y referencias;
- comandos del agente compuestos con `Santander Banking Mandatory Override`;
- el comportamiento core intacto como base secundaria.

## Proyecto existente

```text
specify preset add santander-banking
specify banking adopt
```

Si ya existe una Constitución distinta, revisar primero el archivo y luego ejecutar, solo si se
decide adoptar la bancaria:

```text
specify banking adopt --force
```

La copia anterior queda en `.specify/memory/backups/`.

## Flujo operativo

Los comandos de Spec Kit mantienen sus nombres habituales. El preset agrega reglas bancarias y
validación progresiva:

1. `speckit-specify`: genera Specification en español y valida hasta `specify`.
2. `speckit-clarify`: resuelve brechas y vuelve a validar Specification.
3. `speckit-plan`: completa los nueve gates y valida hasta `plan`.
4. `speckit-tasks`: exige pruebas y cobertura constitucional; valida hasta `tasks`.
5. `speckit-analyze`: reporta inconsistencias sin modificar artefactos.
6. `speckit-implement`: valida hasta `implement` antes de tocar código.

El separador exacto del comando del agente puede ser guion o punto según la integración. Los
nombres técnicos y headings compatibles pueden permanecer en inglés; las historias, preguntas,
decisiones, tareas, pruebas, hallazgos y bloqueos se redactan en español.

## Diagnóstico

Para obtener evidencia consumible por scripts o CI:

```text
specify banking validate --stage implement --json
```

Cada error informa un código `BANK-*`, el motivo en español y la ruta afectada. Se corrige el
artefacto de la primera etapa que falla y se repite el validador; no se ignora el gate.

## Resultado de las pruebas de humo

| Escenario | Resultado |
|---|---|
| Init Codex + preset + Constitución + comando compuesto | PASS |
| Init Gemini + preset + Constitución + comando compuesto | PASS |
| Validación completa perfil `arsenal` | PASS |
| Validación completa perfil `santander-spring-boot` | PASS |
| Perfil híbrido | Bloqueado como se esperaba |
| `UNKNOWN` sin criterio de descubrimiento | Bloqueado como se esperaba |
| Gate o checklist pendiente | Bloqueado como se esperaba |
| Pruebas declaradas opcionales | Bloqueado como se esperaba |
| Adopción sobre Constitución distinta sin `--force` | Bloqueada como se esperaba |
| Adopción con `--force` | PASS con respaldo previo |

La ejecución final combinó estas pruebas con las suites normales de Codex y Gemini: 92 pruebas
aprobadas y cero fallos.
