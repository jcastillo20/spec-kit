# Observer, Command y Mapper

**Madurez:** IMPLEMENTABLE.

## Observer

Publica una notificación a interesados desacoplados. Útil para eventos internos; si cruza procesos, requiere broker, contrato, Outbox e idempotencia. No confundir evento de dominio, evento de integración y telemetría. En Spring, eventos in-process no son automáticamente durables. Ejemplo: tras aprobar onboarding, handlers internos preparan notificación/auditoría; publicación externa sale por Outbox. Probar múltiples observers, fallo, orden no garantizado y transacción.

## Command

Representa una intención ejecutable con datos validados. Ayuda en colas, auditoría, retry y separación de invocación/ejecución. Un comando bancario lleva command/idempotency ID, actor autorizado, timestamp y payload mínimo; no debe ser un DTO mutable genérico. Handler único procesa y devuelve resultado/estado. SSB: command/caso de uso en Application. Arsenal: delegate/resource traduce a Service/UseCase. Probar autorización, duplicado, expiración y resultado incierto.

## Mapper

Traduce modelos entre contrato, dominio, persistencia y proveedor. Evita acoplamiento, pero mapping no debe ocultar reglas de negocio. MapStruct es candidato para campos mecánicos; conversiones Money, fechas, estados y PII requieren métodos explícitos y pruebas. No exponer entity ni editar mapper generado. SSB: mappers en adapters. Arsenal: usar paquetes/convenios oficiales.

## Seguridad, rendimiento y observabilidad

Observers/commands no propagan secretos; mappers aplican allowlist y evitan mass assignment. Eventos remotos tienen retry/DLQ/idempotencia. Mapear en lotes con memoria medida. Telemetría identifica tipo/resultado, no payload.

## Antipatrones, relaciones y checklist

Observer síncrono usado como transacción distribuida, command bus para CRUD trivial y mapper con acceso DB. Event Grid/Kafka son infraestructura, no patrón Observer puro; Adapter traduce proveedor, Mapper traduce datos.

- [ ] Evento/command y garantía de entrega definidos.
- [ ] Handler ownership e idempotencia.
- [ ] Mapping explícito de campos sensibles/financieros.
- [ ] Pruebas de compatibilidad, duplicado y errores.

`DEC-005/006/009`; verificar MapStruct/Spring por versión.
