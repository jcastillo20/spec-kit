# Resiliencia, observabilidad y operación

**Madurez:** IMPLEMENTABLE.

## Resiliencia

### Timeout

Toda llamada remota debe terminar. Definir connection, read/response y total deadline desde el presupuesto de latencia extremo a extremo. Un timeout no demuestra que la operación falló: puede haber terminado sin respuesta; por eso los comandos críticos requieren idempotencia/consulta de estado.

### Retry y backoff

Reintentar solo fallos transitorios, con máximo, exponential backoff y jitter. No reintentar validaciones, autorización ni operaciones no idempotentes sin clave. Respetar `Retry-After` cuando corresponda. Cada retry consume presupuesto y puede amplificar una caída.

Baseline HTTP interactivo (`DEC-014`): connection timeout 2 s, response timeout 5 s, deadline total 10 s y máximo 2 retries adicionales. Los delays iniciales son 200 ms y 500 ms con jitter. Aplican a errores de conexión/timeout, `408`, `429`, `502`, `503` y `504`; `429` respeta `Retry-After`. `POST/PATCH` solo se reintentan con idempotency key y contrato que admita repetición.

### Circuit breaker y bulkhead

Circuit breaker evita insistir sobre una dependencia degradada; bulkhead limita que una falla agote todos los recursos. Configurar umbrales con métricas y probar half-open. Fallback no debe devolver datos engañosos en operaciones financieras.

Baseline (`DEC-014`): ventana count-based de 20 llamadas, mínimo 10 antes de calcular, apertura con 50% de fallos o 50% de llamadas lentas, llamada lenta a partir de 80% del response timeout, 30 s abierto y 5 llamadas permitidas en half-open. El Plan ajusta con SLA/load test, nunca elimina el límite.

### Idempotencia

Una misma intención repetida produce un único efecto de negocio. La clave debe tener alcance, owner, retención y respuesta repetible. Guardarla atómicamente con el efecto. Detección de duplicados del broker no reemplaza idempotencia del consumidor.

### DLQ y replay

DLQ requiere motivo estructurado, payload protegido, contador, timestamp, versión de esquema, alerta, owner, runbook y herramienta de replay con autorización. Corregir causa antes de reinyectar y conservar idempotencia.

## Disponibilidad y recuperación

- Definir SLO/SLI y error budget por journey crítico.
- RTO: tiempo máximo de recuperación; RPO: pérdida máxima tolerable.
- Identificar dependencias, zonas/regiones, backups y restauración.
- Probar restore y failover; un backup no probado no garantiza recuperación.
- Diseñar graceful shutdown, readiness y draining para despliegues.
- Capacity planning incluye pools DB, threads, conexiones broker, partitions y límites Azure.

## Observabilidad

El baseline de `DEC-019` es logging seguro a consola. Antes de diseñar telemetría adicional,
Specification consulta al cliente si requiere métricas, tracing distribuido, health probes,
dashboards o alertas. Solo las capacidades aceptadas pasan a Plan, Tasks y pruebas.

### Logs

Emitir a consola logs estructurados con timestamp, nivel, servicio, versión, ambiente, operación, resultado y código de error. Propagar correlation/trace ID cuando exista. No registrar tokens, contraseñas, PAN, CVV, documentos completos ni payloads bancarios. Enmascarar por allowlist, no por esperanza. El error conserva causa diagnóstica sanitizada; imprimir solamente un mensaje genérico no es suficiente.

### Métricas

Capacidad opcional: aplicar únicamente cuando el cliente, contrato o plataforma la solicite.

- RED para servicios: rate, errors, duration.
- USE para recursos: utilization, saturation, errors.
- Negocio: operaciones aprobadas/rechazadas, monto agregado solo si gobierno lo permite, conciliaciones, duplicados y fraude.
- Dependencias: pool DB, cache hit/miss, broker lag, DLQ, retries, circuit state y SFTP backlog.

### Trazas

Capacidad opcional. Si se activa, propagar contexto por HTTP y mensajería; crear spans por dependencia sin incluir datos sensibles. En procesamiento batch/archivo, correlacionar lote, archivo y registros mediante identificadores no sensibles. Sin tracing distribuido, conservar correlation/trace ID disponible en los logs de consola.

### Health checks

Capacidad opcional según cliente/plataforma. Si se activa:

- Liveness: proceso puede continuar; no debe depender de todos los externos.
- Readiness: instancia puede recibir tráfico; reflejar dependencias indispensables.
- Startup: protege inicializaciones largas.
- No convertir un fallo opcional en reinicio infinito.

## Alertas y runbooks

Capacidad opcional según cliente/plataforma. Si se activa, alertar síntomas que requieren acción, no cada excepción. Toda alerta crítica indica impacto, owner, pasos de diagnóstico, mitigación y escalamiento; dashboard y rollback/replay se incluyen cuando correspondan. Correlacionar con SLO y evitar cardinalidad descontrolada.

## Pruebas

Fault injection, latencia, desconexión, failover, duplicados, orden, poison messages, saturación, restart, restore, expiración de credenciales y región degradada. Validar que telemetría permite explicar el resultado sin exponer información.
