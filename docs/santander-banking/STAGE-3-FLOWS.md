# Etapa 3 — Templates y flujos bancarios

## Resultado

El preset `santander-banking` versión 2.1.0 gobierna los artefactos y comandos principales del
ciclo SDD. El core permanece intacto para instalaciones que no activen el preset.

## Templates reemplazados

### Specification

Agrega `Santander Context` antes de Functional Requirements con:

- perfil exclusivo y versión con evidencia;
- tipo de aplicación;
- capacidades activadas y reglas asociadas;
- decisiones de seguridad/JWT, HTTP, mensajería, datos/cache y observabilidad;
- clasificación de datos sensibles;
- aceptación constitucional medible.

### Plan

Reemplaza el Constitution Check genérico por nueve gates bancarios:

- contexto;
- trazabilidad;
- arquitectura;
- contratos y datos;
- seguridad;
- calidad;
- resiliencia/consistencia;
- operación;
- simplicidad.

### Tasks

Inserta `Constitutional Task Coverage` antes de las fases. Las pruebas unitarias de cambios de
comportamiento son obligatorias y las pruebas de integración, contrato y arquitectura se agregan
según riesgo y límites afectados.

### Checklist

Exige controles redactados en español, vinculados a requisito, principio, perfil o capacidad. Los
controles genéricos quedan después de los constitucionales aplicables.

## Comandos compuestos

Se agregaron wrappers `strategy: wrap` para:

```text
specify
clarify
plan
tasks
analyze
implement
checklist
constitution
converge
taskstoissues
```

Cada wrapper conserva el comando core y añade una sección final
`Santander Banking Mandatory Override`. La sección final declara precedencia sobre defaults o
ejemplos contradictorios.

## Política de idioma implementada

Los nombres técnicos, comandos, archivos, IDs y headings estructurales pueden conservarse en
inglés. El texto redactado para personas debe generarse en español:

- historias, requisitos, criterios y supuestos;
- preguntas, alternativas y recomendaciones;
- research, decisiones y justificaciones;
- tareas, pruebas y checkpoints;
- hallazgos, errores, bloqueos y acciones correctivas.

## Reglas específicas relevantes

- Specify debe inspeccionar el archivo real después de escribirlo.
- Clarify solo pregunta por alternativas materialmente incompatibles.
- Plan ejecuta gates antes de research y después del diseño.
- Tasks reemplaza explícitamente la regla core de pruebas opcionales.
- Analyze mantiene comportamiento no destructivo y reporta en español.
- Implement ejecuta un preflight constitucional y no acepta excepciones locales.
- Constitution no puede sustituir la Constitución ratificada por una genérica.

## Validación

- Los cinco templates declarados se resuelven desde el preset.
- Los diez comandos se componen con el core y sustituyen `{CORE_TEMPLATE}`.
- Los templates contienen sus secciones en el orden constitucional requerido.
- Las instrucciones que hacen opcionales las pruebas no sobreviven en el template bancario.
- Tests focalizados aprobados antes del commit de esta etapa.

## Pendiente para Etapa 4

Los wrappers establecen política para el agente, pero el enforcement fuerte requiere validadores
deterministas que inspeccionen artefactos y bloqueen transiciones inválidas. Esa capa se mantiene
separada para poder probarla y revertirla independientemente.

