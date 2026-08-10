# Estándar obligatorio de profundidad del conocimiento

## Regla permanente

Toda unidad de esta biblioteca, nueva o modificada, debe quedar autosuficiente y al mismo nivel de profundidad. Una actualización no se considera completa si solo agrega una definición, una lista breve o un enlace externo.

Si el usuario solicita “actualiza Strategy”, “agrega Cosmos DB” o cualquier capacidad equivalente, la modificación debe actualizar también índice, relaciones, fuentes y ejemplos afectados, conservando este estándar.

## Estructura obligatoria

Cada unidad debe cubrir, cuando aplique:

1. Definición y vocabulario.
2. Problema y finalidad.
3. Beneficios concretos.
4. Costes, limitaciones y consecuencias.
5. Señales de aplicación en requerimientos o código.
6. Condiciones para no usarla.
7. Participantes, componentes y responsabilidades.
8. Funcionamiento paso a paso.
9. Decisiones y variantes.
10. Implementación independiente de tecnología.
11. Implementación Java.
12. Integración con Spring.
13. Adaptación Santander Spring Boot.
14. Adaptación Arsenal.
15. Ejemplo bancario.
16. Seguridad, privacidad y cumplimiento.
17. Resiliencia, consistencia y concurrencia.
18. Rendimiento y capacidad.
19. Observabilidad y operación.
20. Estrategia de pruebas.
21. Antipatrones y errores frecuentes.
22. Alternativas y relaciones.
23. Checklist de implementación/revisión.
24. Fuentes, versión y decisiones locales.

Un apartado puede marcarse `N/A` únicamente con una explicación. No se omite silenciosamente.

## Niveles de madurez

| Nivel | Significado | Permitido como conocimiento operativo |
|---|---|---|
| `STUB` | nombre o recordatorio | No |
| `SUMMARY` | explicación y selección básicas | No para implementación autónoma |
| `IMPLEMENTABLE` | diseño, código, pruebas y adaptación completos | Sí |
| `VERIFIED` | `IMPLEMENTABLE` más fuentes/versiones vigentes comprobadas | Sí, preferido |

Toda ficha activa debe ser `IMPLEMENTABLE` o `VERIFIED`. El índice debe mostrar su nivel.

## Regla de actualidad

Los principios estables pueden usarse localmente. Antes de implementar APIs, SDKs, versiones, lifecycle o configuración de productos que puedan haber cambiado, se verifica documentación oficial vigente. Esa comprobación actualiza la ficha local para que el conocimiento nuevo quede preservado.

## Definition of Done de una actualización

- [ ] Conserva las 24 dimensiones o justifica `N/A`.
- [ ] Incluye al menos un ejemplo bancario y uno técnico cuando corresponda.
- [ ] Explica cuándo no usarla y una alternativa.
- [ ] Contiene adaptación `SSB` y `ARS` o justificación.
- [ ] Define pruebas, seguridad, observabilidad y operación.
- [ ] Actualiza fuentes y fecha/versiones cuando sean inestables.
- [ ] Actualiza índices y relaciones cruzadas.
- [ ] No convierte una opción en obligación constitucional.
- [ ] Pasa el validador documental y no deja enlaces rotos.
