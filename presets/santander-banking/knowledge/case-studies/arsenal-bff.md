# Caso de estudio — BFF Arsenal con sesión y capacidades reactivas

**Naturaleza:** evidencia secundaria anonimizada; no normativa
**Tipo:** BFF WebFlux
**Perfil:** Arsenal 3.19.3 observado
**Plataforma observada:** Java 17 y Spring Boot 3.5.14 en reportes de prueba

## Contexto y capacidades

La solución presenta estructura `app/domain/infra` con Provider/DataProvider y adaptadores. Sus
capacidades observadas son:

- REST/OpenAPI con codegen server/client;
- clientes HTTP salientes;
- Kafka/Avro en rol productor;
- Redis para sesión/estado con TTL;
- Azure Blob;
- JWT y extracción de `jti`;
- WebFlux y ejecución asíncrona;
- JaCoCo, pruebas y validación arquitectónica.

No se detectaron JPA/JDBC, SFTP, SOAP, gRPC, IBM MQ, Azure Service Bus ni Event Grid. Por tanto,
esas capacidades no aplican al análisis del caso.

## Arquitectura

La evidencia muestra separación de entradas, dominio e infraestructura; providers definen contratos
y data providers encapsulan integraciones. La estructura es consistente con prácticas documentadas
de Arsenal. El caso no debe utilizarse para mezclar paquetes o reglas de Santander Spring Boot.

Los contratos y configuración están versionados, aunque la documentación operativa contenía
información pendiente. OpenAPI/Avro y plugins de generación estaban presentes; la evidencia de
validación automática de drift y compatibilidad era parcial.

## JWT y Redis

El responsable de la solución confirmó que el JWT se valida completamente antes del uso de negocio.
El componente observado que maneja `jti` únicamente deserializa y extrae ese identificador; esa
operación no autentica ni sustituye validación criptográfica.

Para un diseño equivalente:

- Specification y Plan identifican el responsable concreto de validación;
- se valida allowlist de algoritmos, firma, issuer, audience, `exp` y `nbf`;
- clock skew máximo es 60 segundos;
- el token no se almacena en claro en Redis;
- TTL no supera la vigencia del token;
- Redis falla cerrado cuando participa en revocación o sesión obligatoria;
- extracción de claims ocurre después del límite de confianza.

La evidencia confirmó comportamiento fail-closed con error de servicio ante indisponibilidad de
Redis. Ese comportamiento es apropiado para sesión/revocación obligatoria, pero debe documentarse en
el contrato y probarse.

## HTTP saliente

Los clientes HTTP estaban presentes, pero timeouts, retry y circuit breaker efectivos no quedaron
demostrados. El estado correcto de esa evidencia es `UNVERIFIED`, no cumplimiento ni incumplimiento
automático.

Un Plan nuevo debe definir connection timeout, response timeout, deadline total, operaciones
seguras/idempotentes, retry, backoff, jitter, circuit breaker y fallback. El baseline constitucional
puede ajustarse por SLA y carga, pero no permite timeouts ilimitados.

## Kafka productor

La solución produce eventos Kafka/Avro. Las reglas de DLQ y reentrega de consumidor son
`NOT_APPLICABLE` mientras no exista consumo. Deben resolverse:

- contrato Avro versionado;
- retry de transporte;
- relación entre operación de negocio y publicación;
- idempotencia o deduplicación del lado que corresponda;
- resultado ante fallo de publicación;
- observabilidad y reconciliación.

La evidencia de garantías completas del productor era parcial. No debe declararse `COMPLIANT` sin
demostrar el mecanismo efectivo.

## Blob

Blob estaba implementado. Un diseño equivalente debe especificar identidad/acceso, validación de
archivos, checksum, cifrado, retención, lifecycle, eliminación, duplicados, fallo parcial y
operación. La presencia de Blob en este caso no lo activa para otros BFF.

## Reactive y concurrencia

WebFlux y operaciones asíncronas estaban presentes. La implementación debe evitar bloqueo en el
event loop, acotar concurrencia, propagar contexto y errores y probar presión, cancelación y fallo de
dependencias. Reactive solo se justifica cuando el perfil, la versión y el problema lo requieren.

## Pruebas y calidad

La evidencia incluía JaCoCo, pruebas unitarias y validación arquitectónica, con reportes parciales.
La cobertura total y gates corporativos no estaban disponibles en la evidencia transferida. Sonar,
Fortify y pipeline pertenecen a plataforma corporativa; el equipo conserva build/test reproducible
y corrige resultados.

El diseño futuro debe incluir pruebas unitarias para cambios de comportamiento y pruebas de
integración, contrato, arquitectura, seguridad y resiliencia según los límites activados.

## Operación

Los logs seguros a consola son baseline. Métricas, tracing distribuido, dashboards, alertas y health
probes se registran como aceptados, rechazados, requeridos por plataforma o no aplicables. La
documentación operativa parcial del caso no debe repetirse en una nueva solución.

## Estados de evidencia utilizados

| Estado | Interpretación |
|---|---|
| `COMPLIANT` | Evidencia suficiente de alineación |
| `PARTIAL` | Parte del control está demostrada |
| `NON_COMPLIANT` | Existe evidencia positiva de incumplimiento |
| `UNVERIFIED` | La evidencia no permite concluir |
| `NOT_APPLICABLE` | Perfil, rol o capacidad no activa la regla |

## Uso correcto del caso

Este caso sirve para diseñar o revisar un BFF Arsenal con capacidades equivalentes. No identifica un
repositorio, no constituye plantilla universal y no autoriza activar JWT, Redis, Kafka, Blob o
WebFlux sin necesidad demostrada.
