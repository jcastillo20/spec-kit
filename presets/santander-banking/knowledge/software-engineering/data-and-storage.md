# Datos, bases de datos, caché y almacenamiento

**Madurez:** IMPLEMENTABLE.

## Selección del modelo de datos

La base de datos es una decisión de consistencia, acceso, operación y gobierno. No se elige solo por familiaridad.

| Necesidad dominante | Candidato | Aporta | Riesgo a controlar |
|---|---|---|---|
| Relaciones, constraints y transacciones | PostgreSQL/Azure SQL | integridad y consultas expresivas | esquema, locks, índices y pool |
| Clave-valor de baja latencia | Redis | caché, TTL, contadores, locks con cautela | pérdida, staleness y stampede |
| Documentos con esquema flexible | Document DB/Cosmos DB | escala y acceso por partición | modelado de partition key y coste |
| Objetos/archivos grandes | Blob Storage | almacenamiento durable y económico | metadatos, permisos, lifecycle y malware |
| Analítica histórica | Data Lake/Warehouse | consultas y procesamiento analítico | gobierno, linaje y exposición de PII |

## Base de datos relacional

### Finalidad y aplicación

Úsala cuando el dominio necesita integridad referencial, constraints, transacciones ACID o consultas relacionales. En banca es frecuente para cuentas, operaciones, conciliación, límites y estados que requieren una fuente de verdad auditable.

### Diseño

- El microservicio es propietario de sus datos; otros servicios consumen contratos, no sus tablas.
- Modelar constraints en aplicación y base cuando protejan integridad.
- Versionar migraciones y hacerlas backward-compatible durante despliegues progresivos.
- Definir índices desde patrones de consulta medidos; evitar indexar indiscriminadamente.
- Separar entidad persistente, modelo de dominio y DTO.
- Definir aislamiento y locking según el conflicto real; optimistic locking es candidato cuando las colisiones son infrecuentes.

### Transacciones

`@Transactional` expresa semántica transaccional, pero sus defaults deben conocerse: propagación requerida, aislamiento del sistema y rollback automático principalmente ante excepciones runtime. Mantener transacciones pequeñas; no incluir llamadas HTTP/MQ dentro de una transacción DB salvo diseño explícito. Para DB + mensaje evaluar Outbox, no una falsa transacción distribuida.

### Azure PostgreSQL/Azure SQL

- Evaluar alta disponibilidad por zona, backups, point-in-time restore, geo-recuperación, RTO/RPO y pruebas de failover.
- Preferir identidad administrada/Entra cuando la plataforma y driver lo soporten; TLS siempre.
- Hikari se dimensiona por presupuesto total: `réplicas × pool por réplica`, capacidad DB, latencia y concurrencia. Medir active, idle, pending, timeout y acquisition time.
- Baseline `DEC-016`: `maximumPoolSize=10`, no declarar `minimumIdle` para pool fijo, `connectionTimeout=3s`, `validationTimeout=1s`; reservar capacidad administrativa/batch y limitar la suma de pools de todas las réplicas a 80% de conexiones disponibles después de esas reservas. `maxLifetime` queda al menos 30 s por debajo del límite de red/DB. Ajustar solo con load test y métricas.
- Un failover puede cortar conexiones; el cliente debe reconstruirlas y la operación debe tolerar resultado incierto.

### Pruebas

Testcontainers o instancia compatible, migraciones desde cero, constraints, concurrencia, rollback, locking, queries críticas, failover y restauración.

## Caché y Redis

### Qué resuelve

Reduce latencia y carga sobre una fuente de verdad para datos leídos repetidamente. También puede ofrecer contadores, rate limiting, sesiones o coordinación, pero cada uso tiene garantías distintas.

### Cuándo aplicarla

- Lecturas costosas y repetidas con tolerancia a cierta antigüedad.
- Datos recomputables o recuperables desde la fuente de verdad.
- Objetivo de latencia demostrado y tasa de hit medible.

### Cuándo evitarla

- Como única copia de una transacción financiera.
- Cuando no existe estrategia de invalidez.
- Cuando la coherencia inmediata es obligatoria y el coste de datos obsoletos es alto.

### Patrones

- Cache-aside: aplicación consulta caché, luego fuente y rellena; requiere TTL e invalidez.
- Read-through/write-through: el proveedor media accesos; evaluar acoplamiento.
- Write-behind: mayor riesgo; no usar para ledger sin diseño formal.
- Protección contra stampede: jitter de TTL, single-flight o refresh anticipado.
- Negative caching: útil para ausencias estables, con TTL corto.

### Redis en Azure

Diseñar para failover y desconexiones. Reutilizar conexiones, usar timeout, backoff acotado y circuit breaker si corresponde. Azure Managed Redis distribuye shards y réplicas; la topología y tier afectan disponibilidad y rendimiento. No asumir que una escritura confirmada en caché equivale a persistencia bancaria durable.

### JWT y Redis en BFF

Redis puede apoyar revocación, sesiones o metadata de token si el contrato lo exige. Definir key, TTL alineado a expiración, cifrado/datos mínimos, comportamiento si Redis falla y protección contra enumeración. El JWT se valida criptográficamente; encontrarlo en caché no sustituye firma, issuer, audience, expiry y autorización.

Por `DEC-015`, no se almacena el JWT en claro: usar identificador `jti` o hash no reversible con namespace. El TTL nunca supera la vigencia restante. Si Redis es obligatorio para revocación/sesión, una indisponibilidad falla cerrado; si es solo caché optimizadora, se consulta la fuente autorizada sin debilitar validación.

## Blob Storage y archivos

### Qué resuelve

Almacena documentos, lotes, reportes, extractos, evidencias, adjuntos y payloads grandes que no deben viajar dentro de mensajes.

### Diseño seguro

- Preferir Microsoft Entra ID y Managed Identity sobre account keys.
- Separar containers por clasificación/retención cuando facilite RBAC y lifecycle.
- Usar referencias en mensajes, no contenido binario grande.
- Validar nombre, tipo real, tamaño y hash; escanear malware antes de consumo.
- Cifrar, controlar acceso privado, registrar operaciones y definir retención/borrado legal.
- Para cargas grandes, usar bloques, reanudación e idempotencia.
- Un evento `BlobCreated` puede iniciar procesamiento; el consumidor debe ser idempotente y verificar que el objeto está completamente disponible.

### Pruebas

Autorización negativa, archivos corruptos, duplicados, tamaño límite, reintento de bloques, checksum, evento repetido, lifecycle y recuperación.

## Adaptación por arquetipo

### Santander Spring Boot

Repositorios, Redis y Blob son adaptadores de salida que implementan puertos definidos hacia el núcleo. Domain no conoce SDK Azure, JPA ni Redis.

### Arsenal

Encapsular acceso mediante Provider/DataProvider, repository y mapper según la estructura/versiones oficiales. Resource y código generado no acceden directamente a SDKs o entidades.

## Antipatrones bancarios

- Usar caché como ledger.
- Compartir una base entre microservicios sin ownership.
- Guardar PAN, tokens o PII sin clasificación/cifrado.
- Confiar en exactamente-una-vez sin idempotencia de negocio.
- Pool por instancia que excede conexiones globales al escalar.
- Blob público o SAS excesivamente amplio/largo.
