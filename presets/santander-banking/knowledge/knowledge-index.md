# Índice neutral de conocimiento bancario

**Naturaleza:** enrutamiento documental no normativo
**Compatibilidad:** cualquier integración o modelo capaz de leer Markdown
**Autoridad superior:** [Constitución bancaria](../templates/constitution-template.md)

Este índice determina qué conocimiento debe consultarse. No activa tecnologías, no crea requisitos
y no convierte recomendaciones o casos de estudio en obligaciones. El perfil y las capacidades se
obtienen primero de la Specification y de evidencia real del repositorio.

## Lectura mínima común

Todos los flujos bancarios deben conocer:

1. [Gobierno y autoridad documental](../governance/governance.md).
2. [Matriz de trazabilidad](../governance/traceability.md).
3. [Base factual de los arquetipos](knowledge-base.md).
4. [Conocimiento curado](curated-knowledge.md).
5. [Método de decisión técnica](software-engineering/decision-method.md).

La Specification usa esta lectura para identificar contexto y preguntas. Plan añade los módulos del
perfil y capacidades activas. Tasks, Analyze e Implement conservan la misma selección documentada
por Plan.

## Selección por perfil

| Perfil detectado | Lectura obligatoria | Límite |
|---|---|---|
| `santander-spring-boot` | `knowledge-base.md` §1 y `curated-knowledge.md` secciones SSB | No aplicar estructura Arsenal |
| `arsenal` | `knowledge-base.md` §2 y `curated-knowledge.md` secciones Arsenal | No declarar equivalencia hexagonal SSB sin evidencia |

La versión, variante y estructura reales prevalecen sobre los árboles documentales. Una etiqueta
`current` no es una versión técnica.

## Selección por capacidad

| Capacidad demostrada | Módulos que deben consultarse |
|---|---|
| Diseño o alternativa todavía no resuelta | `architecture-and-design.md`, `decision-method.md` |
| HTTP, REST u OpenAPI | `integration-and-messaging.md`, `resilience-observability.md`, `banking-security.md` |
| Kafka, Service Bus, Event Hubs, Event Grid o MQ | `integration-and-messaging.md`, `distributed-systems-patterns.md`, `resilience-observability.md` |
| JDBC, JPA, SQL o transacciones | `data-and-storage.md`, `java-spring-quality.md` |
| Redis o cualquier caché | `data-and-storage.md`, `banking-security.md`, `resilience-observability.md` |
| Blob, SFTP o procesamiento de archivos | `data-and-storage.md`, `integration-and-messaging.md`, `banking-security.md` |
| Reactive, concurrencia o batch | `java-spring-quality.md`, `resilience-observability.md` |
| Azure solicitado o demostrado | `azure-components.md`, además del módulo funcional correspondiente |
| Seguridad, JWT, PII o transacciones sensibles | `banking-security.md` |
| Pruebas, revisión o calidad | `testing-strategy.md`, `java-spring-quality.md` |
| Pipeline, dependencias, codegen o despliegue | `delivery-and-supply-chain.md` |
| Outbox, Inbox, Saga, CQRS, CDC o conciliación | `distributed-systems-patterns.md` |
| Patrón de diseño propuesto | ficha exacta en `software-engineering/design-patterns/` |

Todos los módulos están dentro de `knowledge/software-engineering/`. No se debe cargar Azure, una
base de datos, mensajería, caché o un patrón cuando el requerimiento y el repositorio no demuestran
esa necesidad.

## Casos de estudio

Los [casos anonimizados](case-studies/README.md) son opcionales. Plan o Analyze puede consultarlos
cuando coinciden tipo de solución, perfil y capacidades. Nunca son fuente de una regla `MUST`:

- `arsenal-bs.md`: BS Arsenal con integraciones empresariales.
- `arsenal-bff.md`: BFF Arsenal con JWT, Redis, HTTP, Kafka productor, Blob y reactive.

## Registro en Plan

Plan debe registrar:

```markdown
## Knowledge Context

- **Archetype knowledge**: [perfil y secciones consultadas]
- **Activated modules**: [módulos y capacidad que los activa]
- **Case studies**: [caso y motivo, o NONE]
- **Rejected modules**: [módulos considerados pero no aplicables y motivo]
```

Una selección no justificada no debe introducir dependencias ni infraestructura. Si un módulo
contradice la Constitución, prevalece la Constitución y se reporta la contradicción.
