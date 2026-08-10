# Registro de implementación — modalidad bancaria Santander

Este documento registra, por etapa y commit local, los cambios realizados para integrar la
Constitución bancaria en Spec Kit. Ningún cambio de esta línea de trabajo se publica ni se envía a
un remoto sin autorización expresa.

## Convenciones

- Rama local: `codex/santander-bank-integration`.
- Cada etapa termina con validaciones y un commit independiente.
- Cada commit incluye el trailer `Assisted-by` exigido por este repositorio.
- Los nombres de comandos, archivos y encabezados estructurales pueden permanecer en inglés.
- Todo texto generado para personas en la modalidad bancaria debe redactarse en español.
- La Constitución prevalece sobre defaults, ejemplos y contenido opcional de Spec Kit.

## Etapas

| Etapa | Estado | Commit | Alcance |
|---|---|---|---|
| 1. Auditoría y diseño | Completada | Este commit | Arquitectura, precedencia, riesgos y puntos de cambio |
| 2. Paquete constitucional | Completada | Este commit | Preset, Constitución, decisiones, trazabilidad y glosario |
| 3. Flujos bancarios | Completada | Este commit | Specify, Clarify, Plan, Tasks, Analyze e Implement |
| 4. Enforcement y pruebas | Completada | Este commit | Gates, migración, manifiestos y pruebas automatizadas |
| 5. Pruebas de humo | Completada | Este commit | Arsenal, Santander Spring Boot y documentación operativa |
| 6. Conocimiento empresarial | Completada | Este commit | Gobierno, biblioteca profunda, casos anonimizados y enrutamiento neutral |
| 7. Adopción multiagente | Completada | Este commit | Defaults declarativos, auditoría acumulativa y escenarios bancarios/genéricos |

## Registro detallado

### Etapa 1 — Auditoría y diseño

Acciones realizadas:

- Se confirmó un árbol de trabajo limpio sobre `main` antes de crear la rama local.
- Se creó la rama `codex/santander-bank-integration` sin configurar ni ejecutar ningún push.
- Se leyeron las reglas de contribución de `AGENTS.md`, incluida la obligación de trailers de
  autoría asistida en cada commit.
- Se inspeccionaron presets, bundles, extensiones, resolución de templates, instalación durante
  `specify init`, integración de agentes, comandos core, scripts y tests relevantes.
- Se identificó que `specify init --preset <id>` instala el preset antes de materializar
  `.specify/memory/constitution.md`.
- Se confirmó que la resolución normal es: override local, preset, extensión y core.
- Se confirmó que los comandos de presets se registran para la integración activa y se renderizan
  en su formato correspondiente, incluidos skills de Codex y TOML de Gemini.
- Se detectó que el comando core `tasks` todavía declara las pruebas como opcionales, por lo que la
  modalidad bancaria debe reemplazar expresamente esa regla.
- Se detectó que los comandos core leen la Constitución, pero no validan por sí solos la existencia
  local del registro `DEC-*`, la trazabilidad `SSB-*`/`ARS-*` ni el glosario.

Decisiones de diseño:

- Mantener el comportamiento genérico de Spec Kit sin cambios para usuarios que no activen la
  modalidad bancaria.
- Implementar la experiencia bancaria como paquete opt-in versionado y distribuido con Spec Kit.
- Usar un preset bancario para Constitución, templates y comandos compuestos/reemplazados.
- Incorporar validación determinista para requisitos que no deben depender solo de instrucciones al
  agente, especialmente perfil, secciones obligatorias y gates previos a Tasks/Implement.
- Mantener separados `santander-spring-boot` y `arsenal`; se prohíbe el perfil híbrido.
- Conservar identificadores técnicos y estructura compatible, generando en español el contenido
  destinado a personas.

Validaciones de la etapa:

- Mapa de arquitectura y puntos de cambio documentado en `STAGE-1-AUDIT.md`.
- Markdown validado estructuralmente y sin enlaces locales rotos.
- `git diff --check` ejecutado antes del commit.
- No se modificó comportamiento del CLI, templates core ni tests en esta etapa.

### Etapa 2 — Paquete constitucional

Acciones realizadas:

- Se creó el preset bundled `santander-banking` versión 2.0.1.
- Se incorporó la Constitución bancaria como `constitution-template` con estrategia de reemplazo.
- Se agregaron registro DEC-001..DEC-021, índice de trazabilidad y glosario en español.
- Se corrigió la atribución portable de DEC-012 sin cambiar la obligación normativa.
- Se registró el preset en el catálogo oficial local y en el `core_pack` del wheel.
- Se agregaron tests de manifest, referencias, catálogo, resolución y materialización durante init.

Validaciones de la etapa:

- Tests focalizados del preset y contrato de wheel: 7 pruebas aprobadas antes de la validación final.
- Materialización de `.specify/memory/constitution.md` verificada en un proyecto temporal.
- JSON, TOML, YAML, UTF-8, Markdown y diff se validan nuevamente antes del commit.

### Etapa 3 — Templates y flujos bancarios

Acciones realizadas:

- Se incorporaron templates bancarios de Specification, Plan, Tasks y Checklist.
- Se agregaron wrappers para diez comandos del ciclo SDD.
- Se estableció el español para todo contenido generado destinado a personas.
- Se declaró la precedencia constitucional sobre defaults y ejemplos core.
- Se reemplazó explícitamente la regla core que hacía opcionales las pruebas en Tasks.
- Se protegió la Constitución ratificada frente a sustituciones genéricas.

Validaciones de la etapa:

- Manifest y catálogo actualizados a preset 2.1.0, 5 templates y 10 comandos.
- Composición de todos los wrappers verificada sin placeholders residuales.
- Orden de Santander Context, Constitution Check y Constitutional Task Coverage verificado.
- Tests focalizados aprobados antes del commit.

### Etapa 4 — Enforcement determinista y migración

Acciones realizadas:

- Se agregó `specify banking validate` con etapas acumulativas `constitution`, `specify`, `plan`,
  `tasks` e `implement`.
- Se validan instalación del preset, versión constitucional, referencias portables, perfil único,
  criterio para versión `UNKNOWN`, secciones obligatorias, nueve gates, pruebas no opcionales y
  checklists completos.
- Se agregó `specify banking adopt`; ante una Constitución diferente exige `--force` y crea un
  respaldo con timestamp UTC antes de reemplazarla.
- Los wrappers del ciclo SDD invocan el validador en el punto correspondiente y bloquean el handoff
  cuando falla una regla obligatoria.
- Se actualizó el preset a 2.2.0. La Constitución permanece en 2.0.1 porque sus reglas normativas no
  cambiaron en esta etapa.

Validaciones de la etapa:

- Perfiles híbridos y `UNKNOWN` sin criterio de descubrimiento son rechazados.
- Gates pendientes, directivas que hacen opcionales las pruebas y checklists incompletos bloquean
  la etapa correspondiente.
- `feature_directory` no puede escapar del proyecto.
- Adopción con respaldo y salida JSON del CLI verificadas.
- Suite focalizada: 19 pruebas aprobadas.

### Etapa 5 — Pruebas de humo y operación

Acciones realizadas:

- Se inicializaron proyectos temporales reales con `--preset santander-banking` para las
  integraciones Codex y Gemini.
- Se verificó la instalación del preset, materialización de la Constitución 2.0.1, resolución del
  template bancario y composición del override en los comandos generados para ambos agentes.
- Se comprobó que el contenido destinado a personas exige español y que el comando generado llama
  al validador determinista.
- Se validaron de extremo a extremo artefactos sintéticos para los perfiles `arsenal` y
  `santander-spring-boot`.
- Se documentó el procedimiento operativo de creación, migración, ejecución y diagnóstico.

Validaciones de la etapa:

- Init Codex con preset bancario: aprobado.
- Init Gemini con preset bancario: aprobado.
- Perfil Arsenal hasta `implement`: aprobado.
- Perfil Santander Spring Boot hasta `implement`: aprobado.
- Suite bancaria final focalizada: 22 pruebas aprobadas.
- Regresión final con integraciones Codex y Gemini: 92 pruebas aprobadas.
- No se ejecutó push ni se creó ninguna feature real en el repositorio.

### Etapa 6 — Conocimiento empresarial y diseño neutral

Acciones realizadas:

- Se incorporaron completos los documentos útiles de gobierno, base factual, conocimiento curado,
  prácticas y biblioteca de ingeniería de `speak-Santander`.
- Se preservó la profundidad de arquitectura, Java/Spring, seguridad, datos, integración,
  mensajería, Azure, resiliencia, pruebas, supply chain y patrones de diseño.
- Solo se realizaron ajustes editoriales de portabilidad, autoridad y enlaces; no se agregaron
  afirmaciones técnicas ni decisiones inexistentes.
- Se excluyeron backups, PDFs originales, historial operativo y evidencia cruda identificable.
- Se crearon casos BS y BFF anonimizados conservando estructura, capacidades, decisiones, brechas,
  estados de evidencia y lecciones técnicas.
- Se agregó `knowledge-index.md` para seleccionar conocimiento por perfil y capacidad sin depender
  de un proveedor o modelo de IA.
- Plan incorpora `Knowledge Context`; wrappers y validador propagan y comprueban la misma selección
  durante Specify, Clarify, Tasks, Analyze e Implement.
- El preset subió a 2.3.0. La Constitución permanece en 2.0.1 porque no cambió ninguna obligación.

Validaciones de la etapa:

- Biblioteca y gobierno: 37 documentos, aproximadamente 200 KB.
- Enlaces Markdown locales: cero rotos.
- Nombres o instrucciones específicas de modelos dentro de `knowledge/` y `governance/`: cero.
- Init y composición comprobados para Codex, Gemini y Copilot.
- Coherencia entre perfil de Specification y `Knowledge Context`: bloqueante.
- Módulos inexistentes o paquete incompleto: bloqueantes.
- Suite focalizada inicial: 26 pruebas aprobadas.
- Regresión final con formatos skills, TOML y Markdown: 151 pruebas aprobadas; las advertencias
  corresponden al modo Markdown legacy de Copilot ya deprecado por Spec Kit, no al preset.

### Etapa 7 — Defaults de integración y auditoría acumulativa

Acciones realizadas:

- Se añadió `integration_defaults` al contrato genérico de manifests de preset.
- `specify init` lee defaults de presets locales o bundled antes de configurar la integración.
- Las opciones explícitas del usuario conservan prioridad total.
- `santander-banking` 2.4.0 declara Copilot `--skills`; el comando simple de init ya no requiere
  conocimiento de `--integration-options` ni emite la advertencia legacy.
- No se codificó ninguna condición especial para Santander dentro del núcleo.
- Se verificó que cualquier preset pueda declarar defaults para Copilot, una integración genérica u
  otra integración registrada.
- Se diseñaron features representativas de consulta de saldo para Arsenal y Santander Spring Boot,
  con HTTP/OpenAPI, seguridad, resiliencia y Knowledge Context, y ambas pasaron los cinco stages.
- Se inicializó un proyecto Spec Kit sin preset y se confirmó que no recibe Constitución, templates,
  comandos, conocimiento ni enforcement bancario.

Validaciones de la etapa:

- Manifest rechaza defaults mal formados y acepta múltiples integraciones.
- Init Santander + Copilot usa `.github/skills/` y persiste `ai_skills=true`.
- Una opción explícita puede mantener el modo legacy; solo ese escenario intencional emite warning.
- Codex, Gemini y Copilot reciben el mismo gobierno bancario en sus formatos.
- Arsenal, Santander Spring Boot y Spec Kit genérico permanecen aislados.
- Regresión final: 193 pruebas aprobadas. Los 19 warnings corresponden a pruebas core que ejercitan
  deliberadamente el modo Copilot legacy; el init Santander normal no emite esa advertencia.
