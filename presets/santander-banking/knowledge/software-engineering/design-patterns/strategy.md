# Strategy

**Madurez:** IMPLEMENTABLE. **Aplicabilidad:** opcional, `COMMON` adaptado a `SSB` o `ARS`.

## Definición, problema y finalidad

Strategy encapsula una familia de algoritmos o políticas detrás de un contrato común y permite seleccionar una implementación sin llenar el caso de uso con `if/switch`. Resuelve variación real: cálculo de comisión por producto, validación por tipo de operación, enrutamiento por canal o conversión por formato.

## Beneficios, costes y señales

Aporta Open/Closed, pruebas aisladas y selección explícita. Introduce más tipos, registro/selección y riesgo de estrategias inconsistentes. Es candidato cuando aparecen ramas por tipo que cambian independientemente, una política se configura por producto o se necesita probar algoritmos por separado. No usar para una única variante estable, diferencias triviales o pasos que deben ejecutarse todos; considerar State si la elección depende del ciclo de vida y Chain si varias reglas se encadenan.

## Participantes y funcionamiento

- `Strategy`: contrato de la operación variable.
- `ConcreteStrategy`: algoritmo concreto sin decidir cuándo se usa.
- `Context/UseCase`: obtiene la estrategia y delega.
- `Resolver/Registry`: relaciona una clave de negocio con una estrategia.

Flujo: validar entrada → derivar clave → resolver exactamente una estrategia → ejecutar → mapear resultado → emitir telemetría sin datos sensibles.

## Implementación Java y Spring

```java
public interface CommissionStrategy {
    CommissionType supports();
    Money calculate(CommissionRequest request);
}

@Component
final class InternationalCommission implements CommissionStrategy {
    public CommissionType supports() { return CommissionType.INTERNATIONAL; }
    public Money calculate(CommissionRequest request) {
        return request.amount().percentage(new BigDecimal("0.015"));
    }
}

@Component
final class CommissionStrategyRegistry {
    private final Map<CommissionType, CommissionStrategy> strategies;

    CommissionStrategyRegistry(List<CommissionStrategy> items) {
        this.strategies = items.stream().collect(Collectors.toUnmodifiableMap(
            CommissionStrategy::supports, Function.identity(),
            (left, right) -> { throw new IllegalStateException("Duplicate strategy"); }));
    }

    CommissionStrategy resolve(CommissionType type) {
        var strategy = strategies.get(type);
        if (strategy == null) throw new UnsupportedCommissionType(type);
        return strategy;
    }
}
```

El `null` queda localizado en el registry porque `Map.get` es una API nullable; no se dispersa como validación de negocio. Alternativamente se puede usar búsqueda con stream/`Optional.orElseThrow`.

No inyectar `ApplicationContext`, buscar beans por nombre ni permitir fallback silencioso. Validar claves duplicadas al iniciar.

## Adaptación SSB y Arsenal

En SSB, el contrato y clave pertenecen a Domain/Application; estrategias puras viven en el núcleo y estrategias que llaman externos implementan puertos mediante adaptadores. Spring wiring queda en Infrastructure.

En Arsenal, ubicar el contrato/implementaciones dentro de Service/UseCase según la responsabilidad documentada; Provider/DataProvider encapsula dependencias externas. Resource y delegate solo traducen/llaman, no seleccionan reglas.

## Ejemplo bancario

Una transferencia selecciona comisión `INTERNAL`, `DOMESTIC`, `INTERNATIONAL` o `PREFERRED`. La estrategia calcula con `Money/BigDecimal`, moneda y reglas versionadas. La selección proviene del producto/operación validado, no de texto libre. Si las tarifas cambian por fecha, la vigencia forma parte del input o de un puerto de configuración gobernado.

## Seguridad, resiliencia, rendimiento y observabilidad

Autorizar antes de calcular/aplicar; no registrar importe o cuenta completos. Una estrategia remota necesita timeout/retry idempotente y no debe ocultar errores con comisión cero. El registry es inmutable y O(1); evitar reflexión por operación. Métricas: estrategia seleccionada, duración y error con cardinalidad acotada; nunca usar customer/account como etiqueta.

## Pruebas

- Unitarias por estrategia: límites, moneda, redondeo y errores.
- Registry: selección, duplicado, tipo ausente e inmutabilidad.
- Caso de uso: delegación correcta sin probar detalles Spring.
- Integration/context test: todos los beans registrados una vez.
- Mutation/property tests para reglas financieras críticas.

## Antipatrones y checklist

Evitar estrategia que solo envuelve una línea idéntica, `switch` duplicado antes y después, estrategias con estado mutable, fallback silencioso y lógica de selección en controller.

- [ ] Existen dos o más variantes reales.
- [ ] El contrato expresa una política coherente.
- [ ] Registry detecta faltantes/duplicados.
- [ ] Importe usa `BigDecimal/Money` y redondeo explícito.
- [ ] Adaptación SSB/ARS respeta dependencias.
- [ ] Pruebas, métricas y errores están definidos.

## Fuentes y relaciones

Decisión local `DEC-009`; relacionado con SOLID/OCP/DIP, Factory (creación), State (ciclo de vida), Chain (secuencia) y Template Method (herencia de esqueleto). Concepto estable; verificar únicamente APIs/versiones Spring al implementarlo.
