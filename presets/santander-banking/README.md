# Gobierno bancario Santander

Preset organizacional opt-in para proyectos basados en `santander-spring-boot` o `arsenal`.
Instala una Constitución bancaria portable y versionada sin cambiar el comportamiento genérico de
Spec Kit para proyectos que no activen esta modalidad.

## Activación

Proyecto nuevo:

```text
specify init <proyecto> --integration <agente> --preset santander-banking
```

Para GitHub Copilot no se requieren opciones adicionales: el preset selecciona automáticamente el
modo skills vigente. Una opción explícita del usuario siempre prevalece sobre este default.

Proyecto ya inicializado:

```text
specify preset add santander-banking
specify banking adopt
```

La instalación sobre un proyecto existente conserva `.specify/memory/constitution.md`. La adopción
de la Constitución bancaria debe realizarse mediante el flujo de migración documentado; nunca se
sobrescribe silenciosamente una Constitución preexistente.

Si ya existe otra Constitución, la adopción exige confirmación explícita y crea un respaldo UTC:

```text
specify banking adopt --force
```

## Validación bloqueante

El preset combina instrucciones para el agente con un validador determinista. Los comandos
gobernados ejecutan progresivamente:

```text
specify banking validate --stage constitution --json
specify banking validate --stage specify --json
specify banking validate --stage plan --json
specify banking validate --stage tasks --json
specify banking validate --stage implement --json
```

Un código de salida distinto de cero significa que el siguiente handoff está bloqueado. El JSON
incluye código, mensaje y ruta de cada incumplimiento para que CI, scripts y agentes puedan usar el
mismo contrato sin interpretar lenguaje natural.

## Perfiles permitidos

- `santander-spring-boot`
- `arsenal`

Los perfiles son excluyentes. La versión técnica se detecta desde el proyecto, sus POM,
dependencias, plugins y metadatos; no se infiere desde una etiqueta editorial.

## Contenido portable

- `templates/constitution-template.md`: Constitución normativa que se materializa durante init.
- `references/decision-registry.md`: decisiones `DEC-*` citadas por la Constitución.
- `references/traceability-index.md`: significado y autoridad de evidencias `SSB-*`, `ARS-*` y
  evaluaciones `PRJ-*`.
- `references/glossary.md`: acrónimos técnicos y bancarios usados por los artefactos.

## Flujos gobernados

El preset compone reglas bancarias sobre los comandos core sin cambiar sus nombres:

- `specify`, `clarify`, `plan`, `tasks`, `analyze` e `implement`;
- `checklist`, `constitution`, `converge` y `taskstoissues`.

Los templates bancarios reemplazan Specification, Plan, Tasks y Checklist porque su orden de
secciones obligatorio no puede expresarse de forma segura mediante un simple append/prepend.

## Conocimiento empresarial

El preset 2.4.0 incorpora una biblioteca completa y neutral respecto del modelo de IA:

- `governance/`: autoridad, clasificación, trazabilidad e inventario de fuentes;
- `knowledge/knowledge-base.md`: información factual completa de ambos arquetipos;
- `knowledge/curated-knowledge.md`: interpretación temática no normativa;
- `knowledge/software-engineering/`: ingeniería bancaria, Java/Spring, seguridad, datos,
  integración, Azure, resiliencia, pruebas, entrega y patrones;
- `knowledge/case-studies/`: casos Arsenal BS y BFF anonimizados.

`knowledge/knowledge-index.md` selecciona la lectura según perfil y capacidades demostradas. La
biblioteca no activa tecnologías ni reemplaza la Constitución. Plan registra la selección en
`Knowledge Context` y el validador comprueba su coherencia con la Specification.

La biblioteca está escrita en Markdown estándar y no contiene instrucciones exclusivas para Codex,
Gemini, Copilot ni otro proveedor. Cada integración normal de Spec Kit renderiza los mismos comandos
neutrales en su formato.

## Política de idioma

Los comandos, nombres de archivos, identificadores y headings estructurales pueden mantenerse en
inglés. Todo contenido generado para personas —historias, requisitos, preguntas, decisiones,
tareas, pruebas, hallazgos, recomendaciones y bloqueos— debe redactarse en español.
