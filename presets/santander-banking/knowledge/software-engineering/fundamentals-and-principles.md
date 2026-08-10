# Fundamentos, código limpio, SOLID y orientación a objetos

**Madurez:** IMPLEMENTABLE.

## Finalidad y criterios

El objetivo es reducir coste de cambio y defectos, no maximizar clases o abstracciones. Señales de deterioro: cambios pequeños que tocan muchos módulos, tests difíciles, condicionales duplicados, nombres técnicos sin negocio, estado mutable compartido y dependencias concretas desde reglas.

## Código limpio y diseño de unidades

Nombres expresan intención y lenguaje bancario; métodos realizan una tarea coherente; clases protegen invariantes. Evitar parámetros booleanos ambiguos, primitivas para conceptos como Money/AccountId, métodos con efectos ocultos y comentarios que contradicen código. Preferir constructor con obligatorios, objetos inmutables y resultados explícitos.

### Java/Spring

Records/value objects para datos inmutables compatibles con versión; inyección por constructor; Bean Validation en entradas; `Objects.requireNonNull` para invariantes; `Optional` para retorno opcional. No field injection, estado global ni entidades JPA expuestas.

## SOLID aplicado

- SRP: cálculo de comisión no autentica, persiste y notifica a la vez.
- OCP: Strategy agrega una política sin editar todas las existentes.
- LSP: todo `PaymentPort` respeta errores, idempotencia y semántica del contrato.
- ISP: separar lectura de saldo de ejecución de débito si consumidores difieren.
- DIP: UseCase depende de `CoreBankingPort`, no de IBM MQ SDK.

Coste: demasiadas interfaces y capas pueden ocultar un CRUD simple. Crear abstracción ante límite arquitectónico, prueba, proveedor o variación real.

## DRY, KISS, YAGNI y SoC

DRY elimina reglas duplicadas, pero dos mappings parecidos pueden divergir y no deben fusionarse prematuramente. KISS favorece flujo explícito. YAGNI impide añadir Kafka, Redis o un patrón sin necesidad. SoC mantiene transporte, negocio, persistencia y operación separados.

## Orientación a objetos

Encapsular comportamiento con datos. `Money` controla moneda/escala; `Transfer` controla transición; no permitir `setStatus`. Composición sobre herencia salvo Template Method justificado. Polimorfismo reemplaza ramas de tipo solo si variantes tienen contrato común.

## SSB y Arsenal

SSB: Domain expresa modelo/reglas sin Spring; Application coordina; Infrastructure adapta. Arsenal: Resource traduce, Service/UseCase procesa, Provider/DataProvider integra, mapper convierte y repository persiste según versión.

## Seguridad, concurrencia, rendimiento y observabilidad

Tipos sensibles no exponen `toString`; invariantes se validan antes de side effects. Inmutabilidad facilita concurrencia. No optimizar sin medir. Telemetría se coloca en límites/decorators y usa etiquetas finitas.

## Pruebas y revisión

Unitarias de invariantes y errores; property/mutation en Money, límites y comisiones; ArchUnit para límites; revisión comprueba nombres, cohesión, null, mutabilidad, dependencias y complejidad. Antipatrones: god class, modelo anémico universal, util class, primitive obsession y abstracción especulativa.

## Checklist

- [ ] El código expresa lenguaje del negocio.
- [ ] Invariantes impiden estados inválidos.
- [ ] Dependencias respetan perfil.
- [ ] Abstracciones responden a variación/límite real.
- [ ] Seguridad, errores y pruebas son explícitos.

## Fuentes/decisiones

`DEC-009`, `DEC-010`, arquitectura factual SSB/Arsenal. Principios estables; verificar features Java/Spring por versión.
