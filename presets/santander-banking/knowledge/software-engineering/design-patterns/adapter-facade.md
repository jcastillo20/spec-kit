# Adapter y Facade

**Madurez:** IMPLEMENTABLE.

## Definición y finalidad

Adapter traduce una interfaz externa a un contrato propio; Facade ofrece una entrada simple a un subsistema. Adapter protege el modelo frente a IBM MQ, AS400, Blob, SFTP o APIs; Facade reduce coordinación visible, sin convertirse en dueño de todo el negocio.

## Señales y límites

Adapter: SDK/tipos externos aparecen en negocio, contratos incompatibles o proveedor reemplazable. Facade: consumidores repiten una secuencia estable de llamadas. No añadir wrappers que solo renombran métodos ni una facade gigantesca.

## Funcionamiento e implementación

Definir contrato desde la intención del dominio, implementar traducción de request/response/error y encapsular cliente/configuración. En Spring, adapter es bean con cliente inyectado; timeout/retry se configura en frontera. Facade coordina servicios con contrato estrecho y no oculta transacciones distribuidas.

## SSB, Arsenal y ejemplo

SSB: puerto de salida en Application/Domain e implementación en Infrastructure. Arsenal: Provider/DataProvider encapsula el SDK; mapper traduce modelos. Ejemplo: `CoreBankingAccountPort` oculta copybook/MQ de AS400 y expone `findAvailableBalance(AccountId)`.

## Seguridad, resiliencia y operación

Sanitizar errores, minimizar PII, mTLS/identidad, timeout, retry seguro, circuit breaker y correlation ID. Métricas por operación/resultado, no cuenta. Probar mapping, encoding, nulls del legado, timeout, duplicado, error codes y contract tests.

## Antipatrones y checklist

Leaky adapter, DTO externo atravesando capas, facade god-object y catch genérico. Anti-Corruption Layer puede usar varios adapters/mappers; Proxy controla acceso; Decorator agrega comportamiento.

- [ ] Contrato expresa negocio, no proveedor.
- [ ] Mapping/error/resiliencia definidos.
- [ ] Tipos externos no escapan.
- [ ] Pruebas de contrato y fallos.
- [ ] Telemetría sin PII.

Evidencia: `SSB-ARCH-*`, `ARS-STRUCT-001`, `DEC-003/009`.
