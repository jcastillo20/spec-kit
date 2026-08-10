# Chain of Responsibility

**Madurez:** IMPLEMENTABLE.

## Definición y finalidad

Chain pasa una solicitud por handlers ordenados, permitiendo continuar, detener o producir resultado. Sirve para validaciones, enriquecimiento o controles configurables.

## Señales y límites

Aplicar cuando pasos independientes se agregan/reordenan y comparten contrato. Evitar si el flujo es corto/fijo, el orden es crítico pero implícito, o se necesita una única transacción fácil de leer.

## Diseño e implementación

Definir `Handler.handle(Context): Outcome` con `continue/reject`. Orden explícito mediante lista/configuración validada; handlers stateless. En Spring inyectar lista y ordenar con clave estable, no depender accidentalmente del scan.

## Adaptación y ejemplo bancario

SSB: pipeline en Application, reglas puras en Domain y consultas externas por puertos. Arsenal: Service/UseCase coordina handlers; Provider accede externos. Ejemplo: transferencia pasa por formato, cuenta activa, saldo, límites, sanciones y fraude; rechazo incluye código seguro y auditable.

## Calidad operativa

No ejecutar débito antes de terminar validaciones; separar checks puros de side effects. Timeouts/bulkheads por handler remoto. Métricas por handler/resultado con cardinalidad finita. Probar orden, short-circuit, todos los rechazos, excepción y configuración duplicada.

## Antipatrones/alternativas/checklist

Cadena con side effects parciales, orden mágico, contexto mutable ilimitado y handler que llama al siguiente ocultamente. Strategy elige uno; pipeline ejecuta varios; Workflow/Saga para procesos duraderos.

- [ ] Orden explícito.
- [ ] Resultado/short-circuit tipado.
- [ ] Side effects separados.
- [ ] Fallos y telemetría definidos.

`DEC-009`; capacidades seguridad/fraude requieren política aprobada.
