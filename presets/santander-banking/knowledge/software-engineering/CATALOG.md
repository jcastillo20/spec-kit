# Catálogo maestro y madurez

El nivel requerido es `IMPLEMENTABLE` o `VERIFIED`, definido en [KNOWLEDGE-STANDARD](KNOWLEDGE-STANDARD.md). Los módulos pueden contener varias unidades relacionadas, pero cada concepto debe cubrir selección, implementación, adaptación y validación.

## Las 31 áreas originales

| # | Área | Referencia profunda | Nivel |
|---:|---|---|---|
| 1 | Fundamentos de diseño | [Diseño y arquitectura](architecture-and-design.md) | IMPLEMENTABLE |
| 2 | Código limpio | [Fundamentos y principios](fundamentals-and-principles.md) | IMPLEMENTABLE |
| 3 | SOLID | [Fundamentos y principios](fundamentals-and-principles.md) | IMPLEMENTABLE |
| 4 | DRY, KISS, YAGNI, SoC | [Fundamentos y principios](fundamentals-and-principles.md) | IMPLEMENTABLE |
| 5 | Orientación a objetos | [Fundamentos y principios](fundamentals-and-principles.md) | IMPLEMENTABLE |
| 6 | Diseño de clases y métodos | [Fundamentos y principios](fundamentals-and-principles.md) | IMPLEMENTABLE |
| 7 | Datos, inmutabilidad y estado | [Fundamentos](fundamentals-and-principles.md) y [datos](data-and-storage.md) | IMPLEMENTABLE |
| 8 | Manejo de errores | [Java/Spring y calidad](java-spring-quality.md) | IMPLEMENTABLE |
| 9 | Patrones de diseño | [Índice de patrones](design-patterns/README.md) | IMPLEMENTABLE |
| 10 | Patrones arquitectónicos | [Diseño](architecture-and-design.md) y [distribuidos](distributed-systems-patterns.md) | IMPLEMENTABLE |
| 11 | DDD | [Diseño y arquitectura](architecture-and-design.md) | IMPLEMENTABLE |
| 12 | Microservicios | [Diseño](architecture-and-design.md) y [distribuidos](distributed-systems-patterns.md) | IMPLEMENTABLE |
| 13 | Integración | [Integración y mensajería](integration-and-messaging.md) | IMPLEMENTABLE |
| 14 | APIs | [Integración y mensajería](integration-and-messaging.md) | IMPLEMENTABLE |
| 15 | Programación reactiva | [Java/Spring y calidad](java-spring-quality.md) | IMPLEMENTABLE |
| 16 | Concurrencia | [Java/Spring y calidad](java-spring-quality.md) | IMPLEMENTABLE |
| 17 | Seguridad | [Seguridad bancaria](banking-security.md) | IMPLEMENTABLE |
| 18 | Rendimiento | [Resiliencia y operación](resilience-observability.md) | IMPLEMENTABLE |
| 19 | Resiliencia | [Resiliencia y operación](resilience-observability.md) | IMPLEMENTABLE |
| 20 | Observabilidad | [Resiliencia y operación](resilience-observability.md) | IMPLEMENTABLE |
| 21 | Pruebas | [Pruebas profundas](testing-strategy.md) | IMPLEMENTABLE |
| 22 | Configuración | [Java/Spring](java-spring-quality.md) y [Azure](azure-components.md) | IMPLEMENTABLE |
| 23 | Persistencia | [Datos y almacenamiento](data-and-storage.md) | IMPLEMENTABLE |
| 24 | Mensajería y eventos | [Integración](integration-and-messaging.md) y [distribuidos](distributed-systems-patterns.md) | IMPLEMENTABLE |
| 25 | Calidad estática | [Java/Spring y calidad](java-spring-quality.md) | IMPLEMENTABLE |
| 26 | Revisión de código | [Pruebas profundas](testing-strategy.md) | IMPLEMENTABLE |
| 27 | Dependencias | [Java/Spring y calidad](java-spring-quality.md) | IMPLEMENTABLE |
| 28 | DevOps/CI/CD | [Entrega y supply chain](delivery-and-supply-chain.md) | IMPLEMENTABLE |
| 29 | Documentación | [Estándar](KNOWLEDGE-STANDARD.md) y gobierno | VERIFIED |
| 30 | Antipatrones | Todas las fichas + [fundamentos](fundamentals-and-principles.md) | IMPLEMENTABLE |
| 31 | Java y Spring | [Java/Spring y calidad](java-spring-quality.md) | IMPLEMENTABLE |

## Ampliaciones bancarias

Datos SQL/NoSQL, Azure SQL/PostgreSQL, Redis, Blob, Cosmos DB, Data Lake, HTTP/OpenAPI, Kafka, Event Hubs, Service Bus, Event Grid, IBM MQ, SFTP, AS400, Key Vault, Managed Identity, APIM, Functions, AKS, seguridad, fraude, pagos, conciliación, Saga, Outbox/Inbox, CDC, DR y observabilidad están enlazados desde el [catálogo de oportunidades](banking-opportunity-catalog.md).

## Regla de cierre

Una fila no puede declararse `IMPLEMENTABLE` si una actualización elimina criterios de selección, implementación, SSB/ARS, ejemplo, pruebas o consecuencias operativas. Las tecnologías versionadas suben a `VERIFIED` tras comprobar fuentes oficiales actuales.
