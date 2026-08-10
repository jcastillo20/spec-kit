# Etapa 7 — Adopción multiagente y auditoría acumulativa

## Objetivo

Eliminar conocimiento accidental del usuario durante init y demostrar que las siete etapas forman
un solo sistema: gobierno bancario opt-in, profundo, verificable y compatible con el Spec Kit
genérico.

## Default declarativo de integración

Un preset puede declarar opciones por integración:

```yaml
integration_defaults:
  copilot:
    options: "--skills"
```

`specify init` aplica el valor solamente cuando el usuario no proporcionó
`--integration-options`. El valor pasa por el parser y validación normales de la integración. El
contrato funciona para presets locales y bundled y no contiene lógica especial por ID de preset.

Para Santander, el comando suficiente es:

```text
specify init MiProyecto --integration copilot --preset santander-banking
```

El proyecto queda en `.github/skills/`, registra `ai_skills=true` y no muestra la advertencia del
modo Markdown legacy. Un usuario experto aún puede proporcionar opciones explícitas; estas
prevalecen.

## Auditoría de coherencia de las siete etapas

| Etapa | Responsabilidad | Relación con las demás | Resultado |
|---|---|---|---|
| 1. Auditoría | Define arquitectura opt-in y precedencia | Evita modificar el comportamiento core | Conforme |
| 2. Paquete constitucional | Distribuye Constitución, DEC, trazabilidad y glosario | Fuente obligatoria para todos los gates bancarios | Conforme |
| 3. Flujos | Propaga reglas a Specify, Clarify, Plan, Tasks, Analyze e Implement | Conserva comandos core y añade override bancario | Conforme |
| 4. Enforcement | Convierte reglas inequívocas en validación determinista | Bloquea handoffs sin depender solo del modelo | Conforme |
| 5. Humo | Comprueba init, perfiles e integraciones | Demuestra instalación y materialización reales | Conforme |
| 6. Conocimiento | Añade diseño profundo, gobierno y casos anonimizados | Orienta sin reemplazar Constitución ni activar tecnología | Conforme |
| 7. Multiagente | Elimina opciones ocultas y prueba aislamiento genérico | Mejora adopción sin acoplar el core a Santander | Conforme |

No se encontró una etapa fuera de alcance. La separación de responsabilidades queda estable:

- Constitución: qué es obligatorio.
- Perfil/arquetipo: estructura y límites aplicables.
- Biblioteca: cómo evaluar y diseñar opciones justificadas.
- Templates/comandos: cómo producir artefactos.
- Validador: qué incumplimientos objetivos bloquean.
- Integración: cómo renderizar el mismo flujo para cada agente.
- Spec Kit core: comportamiento genérico cuando no se selecciona el preset.

## Escenario Arsenal diseñado

Se inicializó un proyecto real temporal con Codex y `santander-banking`. Se creó una Specification de
consulta de saldo con perfil `arsenal`, versión evidenciada por POM y capacidad HTTP/OpenAPI. Plan
seleccionó integración, resiliencia y seguridad, rechazó datos/storage y registró la estructura:

```text
Resource/delegate → Service/UseCase → Provider/DataProvider
```

Specification, Plan, Tasks y checklist pasaron `constitution`, `specify`, `plan`, `tasks` e
`implement`.

## Escenario Santander Spring Boot diseñado

Se repitió el flujo con perfil `santander-spring-boot`, conservando el mismo requisito pero usando el
límite arquitectónico:

```text
Infrastructure adapter → Application port/use case → Domain
```

El Knowledge Context cambió al perfil SSB sin mezclar estructura Arsenal. Los cinco stages pasaron.

## Escenario Spec Kit genérico

Se inicializó un proyecto con Codex sin `--preset santander-banking`. Se comprobó:

- no existe el preset bancario instalado;
- la Constitución core no contiene la Constitución Santander;
- el comando Specify no contiene `Santander Banking Mandatory Override`;
- no existe `knowledge/knowledge-index.md` bancario;
- no se ejecuta enforcement bancario automáticamente.

Por tanto, la integración continúa siendo opt-in y Spec Kit conserva su finalidad genérica.

## Límites de la prueba

La prueba de diseño crea y valida artefactos deterministas representativos; no invoca un servicio de
IA externo. Esto permite reproducibilidad y demuestra templates, estructura, conocimiento, gates y
aislamiento. La calidad lingüística o razonamiento de un modelo concreto requiere una evaluación de
modelo separada y no cambia el contrato del preset.

## Resultado final

- 193 pruebas aprobadas.
- Init Santander Copilot automático: skills, sin warning legacy.
- Init explícitamente legacy y pruebas core de compatibilidad: warning esperado.
- Diseño Arsenal: cinco stages aprobados.
- Diseño Santander Spring Boot: cinco stages aprobados.
- Spec Kit genérico: sin propagación bancaria.
