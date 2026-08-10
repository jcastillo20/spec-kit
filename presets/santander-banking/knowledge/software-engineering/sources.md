# Fuentes oficiales de la biblioteca

**Consulta:** 2026-07-17. Las versiones y ciclos de vida deben verificarse nuevamente antes de una implementación real.

## Java y Spring

- [Spring Framework: Transaction Management](https://docs.spring.io/spring-framework/reference/data-access/transaction.html)
- [Spring Framework: `@Transactional`](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html)
- [Spring Framework Reference](https://docs.spring.io/spring-framework/reference/)
- [Spring Framework: REST Clients](https://docs.spring.io/spring-framework/reference/integration/rest-clients.html)
- [Resilience4j: CircuitBreaker](https://resilience4j.readme.io/docs/circuitbreaker)

## Seguridad

- [OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP API Security](https://owasp.org/www-project-api-security/)
- [IETF RFC 8725: JWT Best Current Practices](https://datatracker.ietf.org/doc/html/rfc8725)
- [IETF RFC 9700: OAuth 2.0 Security Best Current Practice](https://datatracker.ietf.org/doc/html/rfc9700)

## Azure: eventos, mensajería y almacenamiento

- [Azure Service Bus overview](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-messaging-overview)
- [Service Bus: pérdida y procesamiento duplicado](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-message-loss-and-duplicates)
- [Service Bus: detección de duplicados](https://learn.microsoft.com/en-us/azure/service-bus-messaging/duplicate-detection)
- [Service Bus: sesiones y FIFO](https://learn.microsoft.com/en-us/azure/service-bus-messaging/message-sessions)
- [Service Bus: timeouts y retries](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-timeouts-retries)
- [Service Bus: dead-letter queues](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-dead-letter-queues)
- [Azure Event Grid handlers](https://learn.microsoft.com/en-us/azure/event-grid/event-handlers)
- [Azure Event Grid reliability](https://learn.microsoft.com/en-us/azure/reliability/reliability-event-grid)
- [Azure Event Hubs overview](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-about)
- [Azure Blob Storage para Java](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-quickstart-blobs-java)
- [Autorizar Blob con Microsoft Entra ID](https://learn.microsoft.com/en-us/azure/storage/blobs/authorize-access-azure-active-directory)
- [Eventos de Blob Storage](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blob-event-overview)

## Azure: datos y caché

- [Azure Database for PostgreSQL: alta disponibilidad](https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/concepts-high-availability)
- [PostgreSQL Flexible Server: rendimiento](https://learn.microsoft.com/en-us/azure/postgresql/compute-storage/concepts-optimal-performance)
- [Azure Managed Redis: arquitectura](https://learn.microsoft.com/en-us/azure/redis/architecture)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure: recomendaciones para fallos transitorios](https://learn.microsoft.com/en-us/azure/well-architected/design-guides/handle-transient-faults)
- [HikariCP: configuración oficial](https://github.com/brettwooldridge/HikariCP)
- [HikariCP: pool sizing](https://github.com/brettwooldridge/HikariCP/wiki/About-Pool-Sizing)

## Criterio de uso de fuentes

- Priorizar documentación oficial vigente y versionada.
- Conservar diferencias entre documentación oficial del producto, evidencia del proyecto y decisión local.
- No copiar ejemplos como obligaciones universales.
- Registrar retiros: antes de usar un SDK o servicio Azure se debe comprobar su ciclo de soporte actual.
