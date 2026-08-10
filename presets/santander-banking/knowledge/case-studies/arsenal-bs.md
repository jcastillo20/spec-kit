# Caso de estudio — BS Arsenal con integraciones empresariales

**Naturaleza:** evidencia secundaria anonimizada; no normativa
**Tipo:** BS/microservicio
**Perfil:** Arsenal
**Alcance de la evidencia:** resumen técnico proporcionado; repositorio no inspeccionado directamente

## Contexto técnico observado

La solución se describe como microservicio Java/Spring Boot basado en Arsenal, con separación
`app/domain/infra`, API REST Contract First, contratos OpenAPI/Avro, persistencia PostgreSQL,
mensajería Kafka/Event Hub y servicios de Azure. También aparecen Blob, SFTP, clientes generados,
consultas nativas, pruebas unitarias, integración y arquitectura.

La evidencia coincide con la documentación Arsenal en:

- Java 17 y Spring Boot 3;
- resources/delegates generados desde OpenAPI;
- separación Service/ServiceImpl;
- UseCase, Provider y DataProvider;
- entidades y mappers;
- Contract First y generación durante build;
- Kafka mediante mecanismos del ecosistema Spring;
- JUnit, Mockito, integración y ArchUnit.

PostgreSQL, servicios Azure, Blob, SFTP y Avro son extensiones observadas de la solución. Su sola
presencia en este caso no las convierte en capacidades obligatorias de Arsenal.

## Estructura y flujo

La organización informada conserva responsabilidades diferenciadas:

```text
app/
└── resource/             entrada y adaptación del contrato
domain/
├── usecase/              coordinación de la operación
├── provider/             contratos hacia capacidades externas
├── entity/               modelo interno
└── mapper/               transformación entre representaciones
infra/
└── dataprovider/         implementación tecnológica de providers
```

El recurso/delegate adapta la solicitud y delega. Los casos de uso coordinan el comportamiento. Los
providers encapsulan dependencias externas y los data providers implementan esa interacción. Los
mappers evitan propagar directamente modelos de transporte o persistencia.

La evidencia del caso confirma uso de puertos/adaptadores para esa solución, pero no demuestra que
la documentación Arsenal declare equivalencia general con la arquitectura hexagonal de Santander
Spring Boot.

## Contratos y generación

- OpenAPI y Avro se mantienen como entradas versionadas.
- El código derivado se genera durante build.
- Las salidas generadas no deben editarse manualmente.
- Resources/delegates implementan el contrato generado.
- Clientes externos generados deben quedar detrás de límites de aplicación o dominio apropiados.
- El diseño debe verificar compatibilidad y drift en el flujo corporativo disponible.

## Integraciones observadas

### HTTP

Se observaron clientes externos. La evidencia no demuestra por sí sola timeouts, retry seguro,
circuit breaker ni fallback completos. Un Plan nuevo debe resolverlos según `DEC-003/014`, SLA,
idempotencia y presupuesto de latencia.

### Mensajería

Se observaron Kafka/Event Hub y contratos Avro. Retry, idempotencia, DLQ y reconciliación dependen
del rol productor/consumidor y deben definirse por flujo. No corresponde crear controles de
consumidor cuando la feature solo produce eventos.

### Persistencia

Se observaron PostgreSQL, consultas nativas y pool Hikari. El tamaño del pool no se transfiere desde
el caso: debe calcularse por réplicas, conexiones disponibles, carga y métricas conforme a
`DEC-011/016`. Las migraciones, transacciones y rollback deben quedar explícitos cuando apliquen.

### Archivos, Blob y SFTP

Estas capacidades requieren validación de tamaño, ruta, tipo real, encoding, checksum/firma,
retención e identidad. La evidencia original ubica `allowUnknownKeys(true)` en configuración SFTP;
producción debe validar host keys mediante `known_hosts` conforme a `DEC-012`.

## Calidad observada

La solución reporta:

- pruebas unitarias;
- pruebas de integración;
- validación arquitectónica;
- cobertura medida por el flujo corporativo;
- herramientas de análisis externas al repositorio.

El número de clases de prueba no determina calidad. El criterio vigente es cobertura oficial mínima
de 90% en Sonar corporativo, objetivo 100% cuando sea razonable y pruebas suficientes por riesgo.
La plataforma ejecuta Sonar/Fortify/pipeline; el equipo mantiene build y pruebas reproducibles y
corrige los hallazgos.

## Seguridad y operación

- Secretos y credenciales no deben quedar en código ni configuración versionada.
- Logs estructurados y sanitizados a consola son obligatorios.
- Correlation/trace ID se propaga cuando exista.
- Métricas, tracing, dashboards, alertas y health probes se consultan al cliente.
- La indisponibilidad, duplicación, fallo parcial y recuperación deben diseñarse por integración.

## Uso correcto del caso

Este caso ayuda a reconocer una estructura Arsenal real con múltiples capacidades, pero no autoriza
copiar todas sus dependencias. Un nuevo BS selecciona solo las capacidades demostradas por su
requerimiento y repositorio, usa la versión detectada y documenta cualquier diferencia.
