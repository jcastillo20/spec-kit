# Estrategia profunda de pruebas y revisión

**Madurez:** IMPLEMENTABLE.

## Finalidad y selección

Las pruebas reducen incertidumbre sobre comportamiento, integración, arquitectura, seguridad y operación. Seleccionar por riesgo; cobertura mide ejecución, no calidad.

## Niveles y aplicación

- Unitarias: reglas, value objects, strategies/states y errores, rápidas y sin Spring.
- Slice: serialización/controller/JPA/configuración específica.
- Integración: DB, Redis, broker, Blob, SFTP/MQ con recurso real compatible/Testcontainers.
- Contrato: OpenAPI/schema/consumer-provider y compatibilidad.
- Arquitectura: dependencias, paquetes y naming con ArchUnit.
- End-to-end: journeys críticos mínimos; no reemplazan niveles inferiores.
- Property-based: invariantes sobre gran rango, útil en Money/fechas/límites.
- Mutation: verifica que pruebas detectan cambios en lógica crítica.
- Performance: carga, estrés, soak y capacidad con objetivos.
- Security: authz negativa, inputs, secretos, SAST/SCA/DAST y pentest.
- Resilience/chaos: timeout, failover, duplicado, reorder, DLQ y restore.

## Ejemplo bancario

Transferencia: unitarias de Money/comisión/límites; integración DB con locking; contrato OpenAPI; consumer duplicate; autorización por cuenta; carga; timeout core; Outbox crash; conciliación. Casos incluyen fecha de negocio, moneda, redondeo, reverso y resultado incierto.

## SSB y Arsenal

SSB prueba Domain/Application sin framework, adapters con integración y límites con ArchUnit. Arsenal usa JUnit 5/Mockito, Spring slices/integration y ArchUnit según guía/versiones; Resource/Service/Provider se prueban en su responsabilidad.

## Datos, aislamiento y confiabilidad

Fixtures mínimas mediante builders válidos; no compartir estado. Reloj, UUID y dependencias no deterministas se inyectan. Tests no dependen de orden ni sleeps. Datos sensibles son sintéticos. Controlar flaky tests como defecto.

## Cobertura y gates

Mínimo oficial 90% en Sonar/pipeline corporativo; objetivo 100% cuando sea razonablemente posible, priorizando lógica crítica. Excluir generado de acuerdo con política sin ocultar código propio. El equipo mantiene pruebas y corrige el gate; la plataforma ejecuta la medición oficial. Medir branch coverage y mutation score donde aporte.

## Revisión de código

Revisar intención/contrato, arquitectura, invariantes/null, seguridad, transacciones, idempotencia, resiliencia, observabilidad, pruebas y migración. Cambios pequeños; generado separado; no aprobar por gate verde únicamente.

## Antipatrones y checklist

Mocks de todo, test de implementación, cobertura sin aserción, `@SpringBootTest` universal, sleeps, producción compartida y snapshot opaco.

- [ ] Riesgos y niveles seleccionados.
- [ ] Positivos, negativos, límites y concurrencia.
- [ ] Fallos externos/duplicados/restore.
- [ ] Datos sintéticos y determinismo.
- [ ] Gates y evidencia operativa.

## Fuentes/decisiones

`SSB-TEST-001`, `ARS-TEST-001/002/003`, `DEC-009`, `DEC-018`.
