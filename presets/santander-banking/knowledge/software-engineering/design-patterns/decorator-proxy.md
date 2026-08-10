# Decorator y Proxy

**Madurez:** IMPLEMENTABLE.

## Definición y finalidad

Decorator envuelve un contrato para añadir comportamiento combinable; Proxy representa/controla acceso a otro objeto, por ejemplo autorización, lazy loading o cliente remoto. Ambos comparten interfaz, pero distinta intención.

## Señales y límites

Decorator ayuda con medición, validación o caching reutilizable cuando el orden es explícito. Proxy ayuda a controlar acceso o ubicación remota. Evitar capas invisibles que alteran semántica financiera, duplicar capacidades Spring o esconder I/O tras una interfaz que parece local.

## Implementación y adaptación

Composición explícita en Java; en Spring usar beans/decorators o AOP solo para preocupaciones verdaderamente transversales y comprender orden/proxy/self-invocation. SSB: decoradores de puertos/casos de uso en Application/Infrastructure según preocupación. Arsenal: envolver Service/Provider sin introducir lógica en Resource.

## Ejemplo bancario

`TransferUseCase` puede envolverse con auditoría y métricas, conservando resultado/excepción. Un proxy de autorización comprueba permiso sobre cuenta antes de delegar. La transacción y el orden autorización→negocio→auditoría deben ser explícitos.

## Calidad

No registrar PII; fallos de auditoría se tratan según política. Evitar doble retry/caché. Probar orden, propagación de errores, una sola invocación, concurrencia y contexto de seguridad/tracing. Medir overhead.

## Antipatrones/alternativas/checklist

Decorator que cambia contrato, proxy remoto tratado como llamada barata, cadena indescifrable y AOP para negocio. Filter/interceptor puede ser mejor en transporte; Strategy para algoritmo variable.

- [ ] Intención Decorator o Proxy declarada.
- [ ] Orden y transacción definidos.
- [ ] Sin doble resiliencia/telemetría.
- [ ] Pruebas de error y contexto.

`DEC-009/019`; verificar semántica de proxies en versión Spring.
