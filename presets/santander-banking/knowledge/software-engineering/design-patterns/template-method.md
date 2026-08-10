# Template Method

**Madurez:** IMPLEMENTABLE.

## Definición y finalidad

Template Method define el esqueleto de un algoritmo en una clase base y permite variar pasos mediante herencia. Aporta orden estable, pero acopla subclases al padre.

## Señales y límites

Usar cuando el flujo es verdaderamente idéntico y pocos pasos varían de forma controlada. Evitar jerarquías profundas, necesidad de combinar variantes o dependencias distintas; preferir composición/Strategy.

## Implementación y adaptación

Método template `final`, pasos abstractos mínimos y hooks con defaults seguros. Base sin estado mutable compartido. Spring inyecta dependencias por constructor en subclases, pero una composición de strategies suele ser más transparente. SSB: algoritmo de aplicación no invade Domain con framework. Arsenal: Service base solo si naming/estructura lo permite.

## Ejemplo bancario

Importación de archivo: validar cabecera → leer registros → transformar variante → validar trailer → persistir → reportar. Si cada formato cambia casi todo, usar Strategy/Adapter en lugar de herencia.

## Seguridad, operación y pruebas

Validar límites/encoding/malware antes de procesar; no dejar archivo parcial. Métricas por paso/formato y correlation de lote. Probar orden final, hooks, fallo por paso, cleanup e idempotencia.

## Antipatrones/checklist

Fragile base class, hooks vacíos obligatorios, override del orden y clase base dios.

- [ ] Esqueleto realmente estable.
- [ ] Método template final.
- [ ] Pocos puntos de variación.
- [ ] Cleanup/fallos/pruebas por paso.

`DEC-009`; relacionado con Strategy, Pipeline y Batch.
