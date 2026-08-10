# Etapa 4 — Enforcement determinista y migración

## Objetivo

Convertir las reglas bancarias críticas en controles verificables por máquina. Los prompts siguen
orientando al agente, pero no son la única barrera antes de avanzar entre artefactos.

## Contrato de validación

`specify banking validate --stage <etapa> --json` valida acumulativamente:

| Etapa | Artefactos y controles |
|---|---|
| `constitution` | Preset instalado, Constitución 2.0.1+, ambos perfiles y referencias portables |
| `specify` | Lo anterior más perfil único, versión/evidencia, contexto y decisiones obligatorias |
| `plan` | Lo anterior más Constitution Check, nueve gates aprobados y cero dudas pendientes |
| `tasks` | Lo anterior más cobertura constitucional previa a fases y pruebas obligatorias |
| `implement` | Lo anterior más checklists existentes y sin controles pendientes |

Cada incumplimiento tiene un código estable `BANK-*`, un mensaje en español y la ruta afectada. El
proceso devuelve código 1 si existe al menos un incumplimiento y código 2 si la etapa es inválida.

## Migración segura

Después de instalar el preset en un proyecto existente:

```text
specify banking adopt
```

Si la Constitución instalada ya coincide, la operación es idempotente. Si es diferente, no se
modifica nada sin `--force`. Con `--force`, la versión anterior se copia primero en
`.specify/memory/backups/constitution-<UTC>.md`.

## Límites intencionales

- El validador solo se activa por el comando bancario y exige que el preset esté instalado.
- Los proyectos genéricos conservan su comportamiento anterior.
- No se intenta deducir semántica técnica completa desde Markdown; se verifican contratos
  estructurales y bloqueos constitucionales inequívocos.
- La Constitución conserva versión 2.0.1; el preset sube a 2.2.0 por añadir enforcement sin cambiar
  el contenido normativo.

## Evidencia automatizada

Las pruebas cubren el camino válido completo y fallos por perfil híbrido, versión desconocida sin
descubrimiento, gate pendiente, pruebas declaradas opcionales, checklist pendiente, traversal de
ruta, salida JSON y adopción con respaldo.
