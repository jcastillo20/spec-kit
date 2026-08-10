# Diseño, patrones y arquitectura

**Madurez:** IMPLEMENTABLE.

## Principios base

Código limpio, SOLID, DRY, KISS y YAGNI son herramientas de juicio, no objetivos aislados. La prioridad es que el modelo exprese el negocio, preserve invariantes y pueda cambiar sin efectos inesperados.

- SRP: una unidad tiene una razón coherente de cambio.
- OCP: extender sin reescribir zonas estables cuando existe variabilidad real.
- LSP: una implementación cumple las expectativas del contrato.
- ISP: consumidores no dependen de operaciones que no usan.
- DIP: el negocio depende de abstracciones propias, no SDKs o frameworks.
- DRY elimina duplicación de conocimiento, no toda semejanza textual.
- KISS favorece la solución más simple que conserva calidad.
- YAGNI evita infraestructura y abstracciones sin necesidad demostrada.

## Señales para patrones de diseño

| Señal del problema | Patrón candidato | Aporta | Evitar si... |
|---|---|---|---|
| Algoritmos intercambiables | Strategy | selección sin condicionales crecientes | solo existe una variante estable |
| Creación compleja por familia | Factory/Abstract Factory | centraliza construcción compatible | el constructor es trivial |
| Construcción con muchos opcionales | Builder | legibilidad e invariantes de creación | oculta un modelo mal diseñado |
| API externa incompatible | Adapter | traducción y aislamiento | solo renombra métodos sin desacoplar |
| Subsistema complejo | Facade | punto de entrada simple | se convierte en clase dios |
| Comportamiento transversal combinable | Decorator | composición dinámica | AOP/configuración simple basta |
| Comportamiento por estado | State | elimina condicionales de estado | hay dos estados triviales |
| Flujo de validadores/procesadores | Chain of Responsibility | composición y orden | el flujo necesita transacción simple y explícita |
| Esqueleto estable con pasos variables | Template Method | reutilización controlada | herencia crea acoplamiento; preferir composición |
| Notificación desacoplada | Observer/event | múltiples interesados | se requiere respuesta transaccional inmediata |
| Conversión de modelos | Mapper | desacopla contratos/capas | copia ciega sin reglas ni necesidad |

Cada uso debe documentar problema, alternativa simple, consecuencias y pruebas. No se obliga un patrón por catálogo.

## Arquitectura hexagonal

### Finalidad

Protege negocio de detalles de transporte, datos y proveedores. Los puertos representan capacidades que el núcleo ofrece o necesita; los adaptadores traducen HTTP, DB, MQ, SFTP o Azure.

### Aplicación SSB

- Domain: entidades, value objects, reglas e invariantes sin dependencias técnicas.
- Application: casos de uso y coordinación de puertos.
- Infrastructure: controladores, repositorios, clientes, brokers, configuración y SDKs.
- Las dependencias apuntan hacia Domain/Application.

### Aplicación Arsenal

No declarar Arsenal hexagonal universalmente. Respetar Resource, Service/ServiceImpl, UseCase, Provider/DataProvider, repository, entities y mapper según documentación/versiones. Si un proyecto Arsenal real usa puertos/adaptadores, registrarlo como decisión/evidencia de ese proyecto.

## DDD

### Cuándo ayuda

Dominios con reglas complejas, vocabulario especializado y cambios frecuentes: pagos, transferencias, límites, comisiones, conciliación, fraude o onboarding.

- Entity: identidad estable a través del tiempo.
- Value Object: valor inmutable definido por atributos; ideal para Money, AccountId, Currency, DateRange.
- Aggregate: límite de consistencia; una raíz protege invariantes.
- Domain Service: regla que no pertenece naturalmente a una entidad/value object.
- Repository: colección conceptual de agregados, no DAO genérico universal.
- Domain Event: hecho de negocio ocurrido; diferenciarlo de mensaje de integración.
- Bounded Context: límite de lenguaje/modelo; evita un modelo empresarial gigante.

No usar DDD táctico por ceremonia. CRUD simple puede permanecer simple.

## Microservicios

Un microservicio debe representar una capacidad/ownership coherente, desplegarse y operarse de forma independiente. Costes: red, consistencia eventual, observabilidad, despliegue y fallos distribuidos. Evitar dividir por tablas o capas técnicas.

### Patrones útiles

- API Gateway/BFF: contrato por canal, seguridad y agregación controlada.
- Anti-Corruption Layer: protege el modelo frente a AS400/core/terceros.
- Saga: transacción distribuida con compensaciones de negocio.
- Outbox/Inbox: consistencia entre DB y mensajes.
- CQRS: separar modelos de lectura/escritura solo si sus necesidades divergen materialmente.
- Event sourcing: usar únicamente si el historial de eventos es fuente de verdad y se acepta su complejidad.
- Strangler: migración progresiva de legado.

## Modelado bancario

- Dinero usa tipo decimal y moneda explícita; nunca `double` para importe.
- Fecha de negocio, timestamp técnico y zona horaria son conceptos diferentes.
- Identificadores de cuenta/tarjeta/documento se tratan como datos sensibles y no como números aritméticos.
- Una transacción financiera necesita estado explícito, idempotency key, evidencia auditable y reglas de reverso/compensación.
- Los límites y autorizaciones deben evaluarse de forma consistente ante concurrencia.
- Conciliación no es un parche: es un control independiente para detectar diferencias.

## Pruebas de arquitectura y diseño

ArchUnit para dependencias/naming, unitarias para invariantes, contract tests para puertos, integration tests para adaptadores, mutation testing en reglas críticas y ADRs para decisiones de alto impacto.
