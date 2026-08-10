# Factory Method y Abstract Factory

**Madurez:** IMPLEMENTABLE.

## Definición y finalidad

Factory centraliza qué objeto concreto crear. Factory Method delega la creación de un producto; Abstract Factory produce familias compatibles. Ayuda cuando construcción y selección cambian, requieren dependencias/configuración o no deben filtrarse al consumidor.

## Señales, límites y participantes

Señales: `new` repetidos con reglas, familias por proveedor/canal, construcción que depende de versión o entorno. No usar para constructores triviales ni ocultar service locator. Participan producto/contrato, implementaciones, factory y consumidor. La factory valida una clave y crea/devuelve una implementación compatible; no debe ejecutar el caso de negocio.

## Java/Spring y adaptación

En Java usar factory tipada o `Map<Key, Supplier<Product>>`; en Spring preferir inyección de beans y registry inmutable. No consultar `ApplicationContext` durante la operación. SSB: factory/contrato en Application/Domain si la decisión es de negocio; wiring concreto en Infrastructure. Arsenal: Service/UseCase decide y Provider/DataProvider encapsula cliente externo.

## Ejemplo bancario

Crear una familia `PaymentConnector` compuesta por authorizer, mapper y validator compatibles para rail `INTERNAL`, `SWIFT` o `ISO20022`. Abstract Factory impide combinar mapper SWIFT con authorizer interno.

## Calidad operativa

No incluir secretos en la clave; errores de proveedor no soportado son explícitos. Construcción pesada se hace al inicio/reutiliza clientes thread-safe. Métrica de proveedor seleccionada con cardinalidad fija. Probar cada producto, clave desconocida, familias incompatibles y contexto Spring.

## Antipatrones, alternativas y checklist

God factory, reflection por nombre, fallback silencioso y factory que contiene negocio. Builder sirve para ensamblar un objeto; Strategy para ejecutar algoritmo; DI puede bastar si no hay selección dinámica.

- [ ] Variación de creación real.
- [ ] Productos/familias tipados.
- [ ] Selección validada y auditable.
- [ ] Sin service locator ni secretos.
- [ ] Pruebas de compatibilidad y faltantes.

## Fuentes/decisiones

`DEC-009`; concepto estable. Verificar APIs del contenedor Spring por versión.
