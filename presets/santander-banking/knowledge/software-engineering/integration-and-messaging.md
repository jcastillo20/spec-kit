# Integración, mensajería y transferencia de información

**Madurez:** IMPLEMENTABLE.

## API HTTP y OpenAPI

### Finalidad

HTTP sirve para interacción síncrona cuando el consumidor necesita respuesta inmediata. OpenAPI formaliza contrato, generación, validación y compatibilidad.

### Implementación

- Versionar la especificación; generar código en build y no editarlo.
- Separar DTO contractual de dominio/persistencia.
- Definir connection timeout, response/read timeout y tamaño máximo.
- Retry solo para fallos transitorios y operaciones idempotentes; usar idempotency key para comandos críticos.
- Circuit breaker según criticidad, volumen y modo de degradación.
- Propagar correlation/trace ID sin confiar en valores externos no validados.
- Definir errores, paginación, compatibilidad y deprecación.

### Pruebas

Lint/diff OpenAPI, contract tests, timeout, retry, seguridad, límites, idempotencia y compatibilidad hacia atrás.

## Mensajería: garantías comunes

Todo broker puede entregar nuevamente, perder orden global o dejar un resultado incierto ante timeout. Diseñar:

- identificador de mensaje y clave de negocio;
- idempotencia persistente del consumidor;
- retries con backoff y máximo;
- DLQ con motivo, metadata, alertas, runbook y replay controlado;
- TTL, tamaño, esquema versionado y compatibilidad;
- trazabilidad y protección de PII;
- orden solo donde el negocio lo exige;
- poison messages separados de fallos transitorios.

### Baseline aprobado (`DEC-013`)

- Retry del SDK/transporte: hasta 3 intentos adicionales, backoff exponencial con jitter y respeto de señales de throttling/`Retry-After`.
- Procesamiento: máximo 5 entregas totales antes de DLQ; no mezclar este contador con retries internos del SDK.
- Idempotencia: persistir la clave al menos 30 días o durante toda la ventana de replay/conciliación si es mayor.
- DLQ: motivo, excepción sanitizada, contador, timestamps, versión de contrato, alerta, owner, runbook y replay autorizado.
- Un retry no aplica a errores permanentes de esquema, validación, autenticación o autorización.

## Azure Service Bus

### Cuándo usarlo

Mensajería empresarial durable: comandos, trabajo en cola, pub/sub mediante topics, sesiones FIFO por clave, transacciones locales del broker, scheduling, deferral y DLQ.

### Decisiones

- Queue: un trabajo procesado por un consumidor del grupo.
- Topic/subscription: varias vistas independientes del mismo mensaje.
- Peek-lock: evita pérdida a costa de posible redelivery; completar solo después del efecto durable.
- Receive-and-delete: riesgo de pérdida; no apropiado para operación financiera crítica.
- Sessions: orden por `SessionId`, no orden global gratuito.
- Duplicate detection: reduce duplicados de envío dentro de una ventana, pero no reemplaza idempotencia del consumidor.
- DLQ no se limpia sola: requiere ownership, alertas, diagnóstico y replay.
- Para Service Bus se conserva el modo exponencial y máximo 3 retries del SDK como baseline; el `TryTimeout` se configura por operación y no reemplaza el deadline de negocio.

### Java/Spring

Usar SDK Azure vigente o integración aprobada por la plataforma. Configurar identidad administrada, prefetch, concurrencia, lock renewal, timeout y settlement. No reconocer el mensaje antes de confirmar DB/efecto. Para DB + publicación aplicar Outbox; para consumo + DB aplicar Inbox/idempotency table cuando el riesgo lo exija.

## Event Grid

### Cuándo usarlo

Enrutamiento reactivo de eventos discretos, especialmente cambios de recursos Azure como Blob creado/eliminado. Es push-based, soporta filtros y múltiples handlers.

### Límites

No reemplaza una cola de comandos ni un stream con replay prolongado. Puede reintentar y entregar duplicados; handlers idempotentes. Configurar dead-letter destination, filtros, validación del origen y observabilidad.

## Event Hubs y Kafka

### Cuándo usarlos

Streams de alto volumen, telemetría, auditoría técnica, cambios, analítica/fraude en tiempo real y consumidores independientes con replay por retención.

### Diseño

- Partition key controla orden local y distribución; una mala clave crea hot partitions.
- Consumer groups representan aplicaciones independientes.
- Offset/checkpoint no demuestra que el efecto de negocio sea único.
- Versionar Avro/JSON Schema/Protobuf y definir compatibilidad.
- Controlar lag, throughput, retención, replay y tamaño.
- Para Kafka: acks, replication, ISR, retries, idempotent producer y transacciones se ajustan al caso; aun así el consumidor protege idempotencia de negocio.

### Service Bus vs Event Hubs/Kafka vs Event Grid

| Necesidad | Servicio preferente |
|---|---|
| Comando durable, DLQ, sesión, transacción broker | Service Bus |
| Stream de alto volumen y replay | Event Hubs/Kafka |
| Notificación reactiva y filtrada de recursos | Event Grid |

## IBM MQ / MQ empresarial

### Uso

Integración durable con core bancario, mainframe o sistemas legados. Definir queue manager, channel, TLS/mTLS, cipher suite, autenticación, autorización, message format, correlation ID y backout queue.

### Implementación

- Encapsular JMS/MQ en adaptador o Provider.
- No exponer headers propietarios al dominio.
- Configurar acknowledgment/transacción según efecto.
- Definir backout threshold, DLQ, reconexión, límites y encoding.
- Correlacionar request/reply con timeout y limpieza de respuestas tardías.
- Probar caída de queue manager, reconexión, duplicado, orden, backout y formato legado.

## SFTP y procesamiento de archivos

### Cuándo usarlo

Intercambio B2B o legado basado en archivos, cierres, conciliación, clearing o lotes cuando el contrato externo lo exige.

### Seguridad y confiabilidad

- Validar host key con `known_hosts`; `allowUnknownKeys(true)` está prohibido en producción.
- Usar claves administradas/rotadas, mínimo privilegio y directorios aislados.
- Subir con nombre temporal y rename atómico; consumidor procesa solo archivos completos.
- Validar tamaño, patrón, encoding, trailer/header, conteos, checksum y firma si aplica.
- Registrar idempotencia por hash/nombre + fecha de negocio; mover a processed/error con retención.
- Cifrar contenido adicionalmente con PGP cuando el acuerdo lo exija.
- Escanear malware y evitar path traversal.

## Patrones de consistencia

- Outbox: confirma estado DB y evento en una transacción local; un relay publica después.
- Inbox/idempotent consumer: registra mensaje procesado junto con el efecto.
- Saga: coordina transacciones distribuidas mediante eventos/comandos y compensaciones explícitas.
- CDC: publica cambios del log; no sustituye contrato de negocio ni gobierno de esquema.
- Reconciliation: detecta divergencias posteriormente; esencial cuando no existe atomicidad extremo a extremo.

## Adaptación

### SSB

Clientes HTTP, brokers, SFTP y SDKs viven en adaptadores. Los puertos expresan intención de negocio, no detalles del proveedor.

### Arsenal

Usar Resource/delegate para entrada y Provider/DataProvider para salidas según versión. Message Driven y Application son artefactos distintos; no inventar estructura compartida.
