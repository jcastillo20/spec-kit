# Glosario bancario y técnico

| Término | Explicación en español |
|---|---|
| Arsenal | Arquetipo empresarial con perfiles Application, Message Driven y Starter. |
| Santander Spring Boot | Framework/arquetipo empresarial con variantes y arquitectura definidas por versión. |
| BFF | Backend for Frontend; backend adaptado a las necesidades de un canal o interfaz. |
| JWT | JSON Web Token utilizado para transportar identidad y claims firmados. |
| `jti` | Identificador único de un JWT; extraerlo no valida ni autentica el token. |
| PAN | Número principal de una tarjeta; dato bancario sensible. |
| CVV | Código de verificación de tarjeta; nunca debe registrarse ni persistirse indebidamente. |
| PII | Información de identificación personal. |
| TLS | Cifrado de comunicaciones en tránsito. |
| SAST | Análisis estático de seguridad del código. |
| SCA | Análisis de composición y dependencias de software. |
| SBOM | Inventario de componentes incluidos en un artefacto de software. |
| DTO | Objeto de transferencia de datos, separado del dominio y de las entidades persistentes. |
| SDK | Kit de desarrollo utilizado para integrar una plataforma o servicio. |
| SLO | Objetivo medible de nivel de servicio. |
| DLQ | Cola de mensajes no procesables después de aplicar la política de entrega/retry. |
| TTL | Tiempo durante el cual un dato, cache o mensaje permanece vigente. |
| OpenAPI | Especificación versionada de un contrato HTTP/API. |
| Avro | Formato y schema contractual usado habitualmente en mensajería. |
| JDBC/JPA | Tecnologías Java de acceso y persistencia de datos relacionales. |
| SFTP | Transferencia segura de archivos sobre SSH. |
| Hikari | Pool de conexiones JDBC configurable por capacidad y ambiente. |
| Idempotencia | Propiedad que evita efectos adicionales al repetir una misma operación. |
| Outbox/Inbox | Patrones para coordinar persistencia y mensajería sin asumir atomicidad distribuida. |
| Saga | Coordinación de una operación distribuida mediante pasos y compensaciones. |
| Circuit breaker | Protección que interrumpe temporalmente llamadas a una dependencia degradada. |
| Bulkhead | Aislamiento de recursos para limitar la propagación de fallos. |
| Fail-closed | Comportamiento que deniega o detiene la operación cuando no puede comprobar seguridad. |
| Codegen | Generación reproducible de código desde contratos o schemas versionados. |
| Drift | Divergencia entre la fuente contractual y el artefacto generado o implementado. |
| `MUST` | Obligación normativa sin excepción local. |
| `SHOULD` | Recomendación fuerte cuya desviación requiere una razón documentada. |
| `MAY` | Capacidad permitida, no obligatoria, que requiere una necesidad real cuando añade complejidad. |

