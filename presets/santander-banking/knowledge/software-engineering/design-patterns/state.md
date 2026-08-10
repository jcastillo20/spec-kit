# State

**Madurez:** IMPLEMENTABLE.

## Definición y finalidad

State encapsula comportamiento que cambia según el estado de una entidad y hace explícitas transiciones válidas. Evita `switch(status)` dispersos en pagos, solicitudes, disputas o conciliaciones.

## Señales y límites

Aplicar cuando varios comportamientos dependen del mismo ciclo de vida y las transiciones tienen reglas. Evitar para dos flags triviales o cuando una máquina de estados declarativa/plataforma aprobada ofrece mejor gobierno.

## Participantes y flujo

Contexto/agregado mantiene estado; interfaz State define operaciones; estados concretos validan transición y producen el siguiente estado/evento. Persistir estado y versión de forma atómica; proteger concurrencia con optimistic locking o serialización por clave.

## Java/Spring, SSB y Arsenal

Usar enum + tabla de transición para casos simples o clases State para comportamiento rico. No hacer cada estado bean mutable. SSB: transiciones/invariantes en Domain. Arsenal: lógica en UseCase/Service o modelo apropiado, no Resource/Entity desnuda.

## Ejemplo bancario

Transferencia: `CREATED → VALIDATED → AUTHORIZED → SENT → SETTLED`; fallos permiten `REJECTED` o compensación. Nunca regresar a `AUTHORIZED` desde `SETTLED`. Cada comando usa idempotency key y versión.

## Seguridad, operación y pruebas

Autorizar transición por actor; auditar anterior/nuevo/motivo sin PII. Métrica por transición/resultados con estados finitos. Probar matriz completa, transiciones inválidas, concurrencia, replay y persistencia.

## Antipatrones/checklist

Estados como strings libres, transición en controllers, setStatus público y side effects no atómicos. Strategy selecciona algoritmo sin representar ciclo de vida; Saga coordina estados distribuidos.

- [ ] Estados/transiciones explícitos.
- [ ] Invariantes y autorización.
- [ ] Concurrencia/idempotencia.
- [ ] Auditoría y pruebas de matriz.

`DEC-009`; relacionado con DDD Aggregate, Saga y optimistic locking.
