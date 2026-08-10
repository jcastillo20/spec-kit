# Patrones de sistemas distribuidos

**Madurez:** IMPLEMENTABLE.

## Problema

Entre DB, broker y servicios no existe atomicidad gratuita. La red puede fallar después de producir efecto y antes de responder. Esta ficha permite elegir consistencia, entrega y recuperación.

## Outbox e Inbox

Outbox guarda cambio de negocio y evento en una transacción DB local; relay publica y marca. Aporta no perder el evento, pero puede duplicar: consumidor idempotente. Inbox registra `messageId/businessKey` junto al efecto del consumidor. Definir retención, partición, locking, orden y observabilidad.

SSB: interfaces/coordination en Application, persistencia/publicador en adapters. Arsenal: Service/UseCase + repository/Provider. Probar crash antes/después de publish, duplicados y backlog.

## Saga

Coordina pasos locales y compensaciones. Orquestación centraliza estado; coreografía desacopla pero dificulta visión. Compensación es acción de negocio, no rollback técnico. Ejemplo: reservar fondos → registrar pago → enviar al rail; si falla antes del envío, liberar reserva. Tras settlement quizá corresponde reverso, no simple undo.

Definir estados, timeouts, idempotencia, mensajes tardíos, manual intervention y conciliación. Probar todas las rutas y replays.

## CQRS y Event Sourcing

CQRS separa modelos de lectura/escritura cuando divergen materialmente; introduce sincronización y consistencia eventual. Event Sourcing usa eventos como fuente de verdad; exige evolución, snapshots, replay, privacidad y operación compleja. No aplicar a CRUD por moda.

## CDC y conciliación

CDC captura cambios técnicos del log; traducirlos a contratos gobernados. Conciliación compara fuentes independientes y genera excepciones/reproceso: control esencial en banca, incluso con mensajería confiable.

## Strangler y Anti-Corruption Layer

Strangler migra legado por capacidades/rutas graduales. ACL traduce semántica de AS400/MQ/core al modelo nuevo. Definir ownership, coexistencia, reversibilidad y métricas de tráfico.

## Garantías y operación

No prometer exactamente-una-vez extremo a extremo sin demostrarla; diseñar at-least-once + idempotencia. Métricas: outbox backlog/age, duplicates, saga state/timeout, compensation, reconciliation breaks y DLQ. Alertas tienen runbook y replay autorizado.

## Checklist

- [ ] Fuente de verdad y límite transaccional.
- [ ] Garantía de entrega/orden y clave idempotente.
- [ ] Estados, compensaciones y resultado incierto.
- [ ] Retención, replay y conciliación.
- [ ] Seguridad/PII y telemetría.
- [ ] Pruebas de crash y duplicado.

## Fuentes/decisiones

`DEC-002/003/005/006`; integrar con documentación oficial del broker/DB vigente.
