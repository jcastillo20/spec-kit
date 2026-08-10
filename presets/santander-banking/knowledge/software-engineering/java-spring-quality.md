# Java, Spring, pruebas y calidad

**Madurez:** IMPLEMENTABLE; verificar versión Java/Spring/arquetipo antes de usar APIs concretas.

## Modelado y `null`

- Validar entradas con Jakarta Bean Validation (`@NotNull`, `@NotBlank`, `@Size`, `@Pattern`, `@Valid` y constraints de dominio).
- Modelar obligatorios en constructor, record o value object.
- `Objects.requireNonNull()` protege invariantes internas, no reemplaza mensajes de validación de API.
- `Optional` expresa resultado ausente; evitarlo como campo de entidad/DTO, parámetro universal o sustituto de diseño.
- Comparar directamente con `null` solo en frontera nullable/legada/generada, localizado y probado.
- Usar `BigDecimal` con escala/rounding y `Currency`/tipo Money para importes; nunca `double`.
- Usar `Instant` para tiempo global y tipos de fecha/zona explícitos para fecha de negocio.

## Spring

- Inyección por constructor; evitar field injection y service locator.
- `@ConfigurationProperties` tipada y validada para configuración.
- `@Transactional` en límites de caso de uso/servicio apropiados; conocer proxy/self-invocation, propagación, aislamiento y rollback.
- Controllers/Resources traducen contrato; no contienen negocio.
- `@Async`, schedulers y reactive cambian contexto transaccional/tracing: usar conscientemente.
- Anotaciones deben expresar una capacidad real, no ocultar flujo crítico.

## Manejo de errores

Taxonomía: validación, negocio, autorización, conflicto, dependencia transitoria/permanente y fallo interno. Preservar causa internamente, mapear contrato externamente, no filtrar detalles. No capturar `Exception` para continuar silenciosamente.

Una excepción de dominio expresa una condición esperada solo cuando el modelo no puede representarla mejor. En HTTP mapear a un contrato de error estable; en mensajería clasificar retryable/no-retryable y conservar causa para DLQ. Nunca usar excepción como flujo de una iteración normal ni devolver `null` para esconder un error.

## Programación reactiva

### Finalidad y señales

Reactive ayuda en I/O concurrente, streaming y backpressure cuando el stack extremo a extremo es no bloqueante. No acelera CPU ni compensa una DB/SDK bloqueante. Evitarlo si el equipo/plataforma no lo soporta o una aplicación servlet satisface carga y simplicidad.

### Implementación

No llamar `block()` dentro del pipeline. Encapsular fuentes bloqueantes en scheduler acotado solo como transición, medir saturación y preferir driver reactivo real. Usar `map` para transformación síncrona, `flatMap` para publisher, limitar concurrencia, propagar cancelación/contexto y aplicar retry con criterios. No hacer `subscribe()` manual en servicio: el adapter de entrada controla suscripción.

### SSB/Arsenal, seguridad y pruebas

SSB activa únicamente variante Reactive documentada; puertos no deben filtrar Reactor al dominio salvo decisión explícita. Arsenal requiere soporte demostrado por versión. Propagar security/tracing context sin ThreadLocal implícito. Probar con StepVerifier, backpressure, timeout, cancelación, error y BlockHound cuando sea compatible.

## Concurrencia

Preferir inmutabilidad y ownership. Beans singleton no guardan estado por request. Definir pools y colas acotados; no crear threads directamente en lógica. Operaciones read-modify-write requieren locking/constraint/atomicidad, no `synchronized` local en múltiples réplicas. Virtual threads pueden simplificar I/O bloqueante en versiones compatibles, pero no eliminan límites DB/broker. Probar carreras, optimistic lock, doble envío y shutdown.

## Configuración

Usar `@ConfigurationProperties` tipada, Bean Validation y defaults seguros; documentar unidad/rango. Separar secreto en vault, configuración por ambiente y feature flag. Fallar al iniciar si falta un obligatorio. No usar `@Value` disperso, profile con lógica de negocio ni flags permanentes sin owner/expiración. Probar binding, ausencia, límites y redacción.

## Dependencias

Añadir solo con propósito, licencia/soporte compatibles, BOM y versión gobernada. Encapsular SDK externo, ejecutar SCA/SBOM y retirar dependencias sin uso. Antes de actualizar, revisar breaking changes, transitive dependencies, CVE, Java baseline y arquetipo. Probar convergence y build reproducible.

## Estrategia de pruebas

| Nivel | Verifica |
|---|---|
| Unitarias | reglas, invariantes, Strategy/State y errores sin Spring |
| Slice | MVC, JPA, serialización o componente Spring aislado |
| Integración | DB/broker/cache/Blob/SFTP reales o compatibles con Testcontainers |
| Contrato | OpenAPI, schemas, consumidor/proveedor y compatibilidad |
| Arquitectura | dependencias, paquetes, naming y límites con ArchUnit |
| End-to-end | journeys críticos mínimos en ambiente integrado |
| Rendimiento | latencia, throughput, saturación y recuperación |
| Seguridad | autorización, inputs maliciosos, secretos y supply chain |
| Mutación | capacidad real de pruebas críticas para detectar cambios |

Cobertura oficial mínima aprobada: 90% en Sonar/pipeline corporativo; alcanzar 100% cuando sea razonablemente posible, priorizando lógica crítica. Cobertura no sustituye casos, aserciones, mutación ni pruebas de fallos.

## Calidad y CI/CD

- Compilación reproducible y dependencias fijadas/BOM aprobado.
- El equipo ejecuta lint, pruebas y ArchUnit disponibles; Sonar, Fortify, SAST/SCA, secret scan, SBOM y gates oficiales pertenecen a plataforma corporativa. El equipo corrige sus hallazgos.
- OpenAPI/Avro se versionan; código se genera en build y pipeline detecta drift.
- Migraciones DB se prueban desde cero y desde versión anterior.
- Despliegue promueve el mismo artefacto y conserva evidencia.
- Feature flags tienen owner, expiración, observabilidad y retirada.

## Adaptación

### SSB

Domain permanece libre de Spring/SDK; Application coordina casos de uso; Infrastructure contiene anotaciones técnicas, adapters y configuración.

### Arsenal

Respetar paquetes, sufijos, delegates, services, usecases, providers, repositories y mappers de la versión detectada. No editar generado ni imponer hexagonal si el perfil no la declara.

## Definition of Done técnica

- Contrato y errores definidos.
- Validación e invariantes explícitas.
- Seguridad y datos sensibles revisados.
- Timeouts, retries e idempotencia cuando hay red/mensajería.
- Observabilidad y runbook para capacidades operativas.
- Pruebas proporcionales al riesgo y gates verdes.
- Documentación, decisiones y arquitectura actualizadas.
