# Biblioteca de ingeniería para soluciones bancarias

## Propósito

Esta biblioteca es memoria técnica local para analizar, diseñar, implementar y revisar software. Explica qué es cada práctica o tecnología, qué problema resuelve, cómo reconocer cuándo aporta valor, cómo implementarla y cómo probarla. No obliga a usar ninguna opción: una capacidad se activa por solicitud explícita o porque el requerimiento demuestra su necesidad y la propuesta es aceptada.

La [Constitución bancaria](../../templates/constitution-template.md) seguirá siendo la única fuente
normativa. La biblioteca aporta alternativas y razonamiento; no sustituye requisitos, arquitectura,
políticas corporativas ni decisiones del proyecto.

## Regla de selección

Antes de escoger una técnica o componente:

1. Identificar el problema de negocio, datos, volumen, latencia, consistencia, seguridad, disponibilidad y operación.
2. Detectar restricciones del contrato, arquetipo, versión, plataforma y capacidades existentes.
3. Buscar opciones en esta biblioteca y comparar beneficios, costes, riesgos y alternativas más simples.
4. No activar una tecnología solo porque está disponible.
5. Si el usuario solicita una tecnología concreta, aplicarla dentro de sus límites y advertir incompatibilidades demostrables.
6. Adaptar la solución a `SSB` o `ARS`; un perfil híbrido necesita decisión explícita.
7. Definir contrato, configuración, seguridad, resiliencia, observabilidad, pruebas y operación antes de cerrar el diseño.

## Navegación

El [catálogo maestro](CATALOG.md) muestra cobertura y madurez. Toda ficha se mantiene con el [estándar obligatorio de profundidad](KNOWLEDGE-STANDARD.md).

| Módulo | Contenido |
|---|---|
| [Método de decisión](decision-method.md) | Cómo pasar de un requerimiento a una selección técnica justificada |
| [Diseño y arquitectura](architecture-and-design.md) | Clean code, SOLID, patrones, hexagonal, DDD, microservicios y consistencia |
| [Patrones de diseño](design-patterns/README.md) | Strategy, factories, builder, adapter, state, chain y demás patrones implementables |
| [Patrones distribuidos](distributed-systems-patterns.md) | Outbox/Inbox, Saga, CQRS, CDC, conciliación y migración de legado |
| [Datos y almacenamiento](data-and-storage.md) | SQL/NoSQL, JPA, PostgreSQL/Azure SQL, Redis, Blob, cifrado y migraciones |
| [Integración y mensajería](integration-and-messaging.md) | HTTP, OpenAPI, Kafka, MQ, Service Bus, Event Grid, Event Hubs, SFTP y archivos |
| [Azure](azure-components.md) | Identidad, Key Vault, Functions, APIM, Storage, redes, monitorización y selección de servicios |
| [Seguridad bancaria](banking-security.md) | Authn/authz, JWT, secretos, PII, OWASP, auditoría, fraude y controles transaccionales |
| [Resiliencia y operación](resilience-observability.md) | Timeout, retry, circuit breaker, idempotencia, SLO, logs, métricas, trazas y DR |
| [Java, Spring y calidad](java-spring-quality.md) | Implementación idiomática, `null`, validación, transacciones, testing y CI/CD |
| [Estrategia de pruebas](testing-strategy.md) | Niveles, riesgo, cobertura, mutación, resiliencia y revisión |
| [Entrega y supply chain](delivery-and-supply-chain.md) | CI/CD, SBOM, codegen, migraciones y despliegue seguro |
| [Catálogo de oportunidades](banking-opportunity-catalog.md) | Capacidades opcionales que pueden solicitarse o recomendarse según el caso |
| [Fuentes oficiales](sources.md) | Documentación oficial utilizada y fecha de consulta |

## Ficha obligatoria para futuras incorporaciones

Cada unidad nueva debe explicar:

- definición, finalidad y problema que resuelve;
- beneficios, costes y limitaciones;
- señales para aplicarla y señales para evitarla;
- alternativas y criterios de selección;
- diseño e implementación general, Java/Spring, `SSB` y `ARS`;
- configuración y secretos;
- seguridad, privacidad y cumplimiento;
- resiliencia, consistencia, rendimiento y observabilidad;
- pruebas unitarias, integración, contrato, arquitectura y operación;
- antipatrones, errores frecuentes y estrategia de migración;
- evidencia oficial, versión conocida y decisiones locales.

## Alcance abierto

El catálogo no es cerrado. Puede crecer con pagos, transferencias, conciliación, fraude, KYC/AML, límites, comisiones, FX, notificaciones, documentos, batch, mainframe/AS400, ISO 20022, SWIFT, biometría, tokenización, firma, auditoría, analítica y nuevas capacidades de plataforma.
