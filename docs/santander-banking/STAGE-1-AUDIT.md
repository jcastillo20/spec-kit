# Etapa 1 — Auditoría de integración bancaria

## Objetivo

Determinar cómo integrar una Constitución bancaria con perfiles `santander-spring-boot` y
`arsenal` sin convertirla en el comportamiento universal de Spec Kit, manteniendo precedencia
constitucional, trazabilidad portable, contenido humano en español y compatibilidad con todas las
integraciones de agentes.

## Estado inicial

- Repositorio: GitHub Spec Kit.
- Rama base: `main` en `5e2f9bc`.
- Árbol inicial: limpio.
- Versión declarada del paquete: obtenida dinámicamente por el CLI.
- Capacidades relevantes existentes: presets, extensiones, bundles, workflows y resolución por
  prioridad.

## Hallazgos de arquitectura

### 1. El preset es la unidad correcta para la experiencia bancaria

`specify init` acepta `--preset` y lo instala antes de crear la Constitución en memoria. Un preset
puede proporcionar:

- `constitution-template` para sembrar la Constitución aprobada;
- `spec-template`, `plan-template`, `tasks-template` y `checklist-template`;
- overrides o wrappers de comandos como `speckit.specify` y `speckit.tasks`;
- archivos auxiliares versionados dentro de `.specify/presets/<id>/`.

Esto permite una activación explícita:

```text
specify init <proyecto> --integration <agente> --preset santander-banking
```

El preset debe ser incluido en `presets/catalog.json` y en el wheel mediante la configuración
`force-include` de `pyproject.toml`.

### 2. La Constitución puede materializarse correctamente durante init

`ensure_constitution_from_template()` se ejecuta después de instalar el preset. Para proyectos
nuevos, un `constitution-template` bancario con estrategia `replace` puede convertirse en:

```text
.specify/memory/constitution.md
```

Para proyectos existentes, el archivo se preserva. La adopción necesita un flujo explícito de
migración; instalar el preset no debe sobrescribir silenciosamente una Constitución existente.

### 3. La precedencia actual no equivale a enforcement bancario

La resolución actual es:

1. `.specify/templates/overrides/`
2. presets instalados por prioridad;
3. extensiones;
4. templates core.

Un override local puede superar al preset. Además, los comandos son instrucciones para un agente,
no validadores deterministas. Por tanto, el preset garantiza composición y distribución, pero no
es suficiente por sí solo para afirmar cumplimiento obligatorio.

La modalidad bancaria necesita validaciones que fallen de forma explícita cuando:

- no existe exactamente un perfil permitido;
- la versión no tiene evidencia ni criterio de descubrimiento;
- faltan secciones constitucionales obligatorias;
- Plan no pasa sus gates;
- Tasks presenta pruebas de comportamiento como opcionales;
- Implement intenta avanzar con artefactos constitucionalmente incompletos.

### 4. Los comandos core ya leen la Constitución, pero no cubren toda la política

Los comandos `specify`, `clarify`, `plan`, `tasks`, `analyze`, `implement`, `checklist`,
`converge` y `taskstoissues` cargan o consideran `/memory/constitution.md`.

Brechas observadas:

- `tasks` declara actualmente `Tests are OPTIONAL`.
- El checklist de Specification no conoce secciones organizacionales adicionales.
- La corrección del idioma depende del prompt y no existe una regla organizacional común.
- El agente puede afirmar que usó un template aunque el artefacto generado no contenga sus
  secciones; se requiere validación posterior del archivo real.
- Las referencias `DEC-*`, `SSB-*`, `ARS-*` y `PRJ-*` no son portables si solo se copia
  `constitution.md`.

### 5. La composición parcial no resuelve el orden de secciones

Las estrategias `prepend`, `append` y `wrap` trabajan sobre el documento completo. No existe una
estrategia de merge estructural por heading. Como Santander Context debe aparecer antes de
Functional Requirements y los controles de Tasks antes de las fases, los templates bancarios deben
proporcionarse completos mediante `replace`, conservando deliberadamente la estructura compatible
del core.

Los comandos sí pueden usar `wrap` cuando una precondición y una validación posterior sean
suficientes. Deben usar `replace` cuando una regla core contradictoria —por ejemplo, pruebas
opcionales— no pueda neutralizarse de forma segura mediante composición.

### 6. El contenido en español es una política de generación, no de nombres técnicos

La modalidad conservará:

- nombres de comandos como `speckit-specify`;
- nombres de archivos como `spec.md`, `plan.md` y `tasks.md`;
- identificadores como `FR-001`, `SC-001`, `US1`, JWT y OpenAPI;
- headings estructurales existentes cuando ayuden a la compatibilidad.

Debe generar en español:

- historias, requisitos, criterios, supuestos y decisiones;
- preguntas y recomendaciones;
- contenido del Plan;
- descripciones de tareas y pruebas;
- hallazgos, severidades explicadas, recomendaciones y bloqueos;
- reportes de implementación y revisión.

### 7. El paquete de evidencia debe viajar con la modalidad

La Constitución instalada usa referencias cuyo registro original vive fuera de un proyecto
consumidor. El preset debe incorporar al menos:

```text
references/decision-registry.md
references/traceability-index.md
references/glossary.md
```

No se copiarán fuentes confidenciales o dossiers completos sin una decisión explícita. El índice
portable debe explicar el significado y alcance de cada identificador y señalar la autoridad
original sin requerir rutas absolutas del equipo autor.

También debe corregirse la ambigüedad detectada alrededor de `DEC-012`: esa decisión respalda la
validación de host keys SFTP, no todas las reglas de archivos y Blob agrupadas en la misma sección.

## Diseño recomendado

### Componente A — Preset `santander-banking`

Responsabilidades:

- sembrar la Constitución bancaria;
- distribuir referencias portables;
- reemplazar templates Spec/Plan/Tasks/Checklist;
- adaptar comandos del ciclo SDD;
- declarar que la Constitución prevalece sobre contenido core opcional;
- exigir contenido humano en español.

### Componente B — Validación bancaria determinista

Responsabilidades previstas:

- inspeccionar artefactos Markdown generados;
- comprobar headings y campos constitucionales;
- verificar perfil permitido y prohibir híbridos;
- reportar errores en español;
- exponer un comando de diagnóstico reutilizable;
- integrarse en los puntos previos a Plan, Tasks, Analyze e Implement.

Durante la Etapa 2 se decidirá si esta validación debe vivir en una extensión bancaria instalada
por bundle o en scripts declarados por el preset. El criterio será minimizar cambios al core y
mantener instalación offline y reproducible.

### Componente C — Bundle opcional de distribución

Un bundle puede agrupar preset, extensión y workflow cuando estén maduros. No es necesario para el
primer vertical funcional porque `specify init --preset` ya cubre la instalación inicial, pero es
el mecanismo apropiado si la validación termina implementada como extensión separada.

## Puntos de cambio previstos

| Área | Archivos o módulos |
|---|---|
| Preset | `presets/santander-banking/` |
| Catálogo | `presets/catalog.json` |
| Wheel | `pyproject.toml` |
| Resolución | `src/specify_cli/presets/` solo si aparece una brecha no resoluble por preset |
| Init | `src/specify_cli/commands/init.py` solo si se necesita activación adicional |
| Agentes | generación vía `CommandRegistrar`, sin lógica específica por agente |
| Tests | `tests/test_presets.py`, tests contractuales del wheel y nuevos tests bancarios |
| Documentación | `docs/santander-banking/` |

## Riesgos y mitigaciones

| Riesgo | Mitigación |
|---|---|
| Drift frente a templates core | Tests de estructura y actualización deliberada del preset |
| Overrides locales eluden política | Validador detecta origen/estructura y falla explícitamente |
| Prompt afirma cumplimiento falso | Inspección del artefacto real después de cada comando |
| Mezcla Arsenal/SSB | Campo de perfil exclusivo y validación determinista |
| Referencias no portables | Registro, índice y glosario incluidos en el preset |
| Inglés en contenido humano | Regla común de idioma y pruebas sobre resultados de humo |
| Cambios invasivos al upstream | Mantener el core genérico y concentrar cambios en componentes opt-in |

## Criterios de salida de la Etapa 1

- Arquitectura y puntos de integración documentados.
- Estrategia de commits y no-push registrada.
- Diseño que separa distribución, guía y enforcement.
- Riesgos conocidos documentados.
- Sin cambios funcionales al CLI o templates core.

