# Builder

**Madurez:** IMPLEMENTABLE.

## Definición, problema y finalidad

Builder construye objetos complejos paso a paso y separa ensamblaje de representación. Ayuda con muchos campos opcionales, variantes o validación final, pero no debe permitir estados inválidos intermedios escapar.

## Señales y cuándo evitarlo

Candidato ante constructor ilegible, creación de mensajes/requests con opciones o fixtures complejos. Evitar si record/constructor con pocos obligatorios es más claro, si todos los campos son mutables o si oculta reglas de dominio.

## Diseño e implementación

El builder conserva campos privados, exige obligatorios y ejecuta `build()` que valida invariantes y crea un objeto inmutable. En Java puede ser manual, Lombok solo si la versión/política lo permite y no elimina validación. Spring no es necesario; builders son objetos, no beans singleton mutables.

## Adaptación y ejemplo bancario

SSB: builder de value object/dominio no depende de Spring. Arsenal: builder puede construir DTO/modelo propio, pero no sustituye MapStruct ni modifica generado. Ejemplo: `PaymentInstruction` exige debtor, creditor, Money, date e idempotencyKey; campos remittance/metadata son opcionales y limitados.

## Seguridad, rendimiento, observabilidad y pruebas

Validar longitud, caracteres y clasificación de metadata; no incluir secretos en `toString`. Builder no se comparte entre threads. Probar obligatorios ausentes, combinaciones inválidas, límites, inmutabilidad y redacción de datos. Observabilidad ocurre al procesar el objeto, no dentro del builder.

## Antipatrones y relaciones

Builder con setters públicos, `build()` sin validación, reutilización mutable y builder para objeto trivial. Factory decide qué crear; Builder decide cómo ensamblarlo.

## Checklist y fuentes

- [ ] Objeto final inmutable.
- [ ] Obligatorios e invariantes validados.
- [ ] Builder no es singleton compartido.
- [ ] Datos sensibles no se filtran.
- [ ] Pruebas de combinaciones y límites.

`DEC-009`; concepto estable.
