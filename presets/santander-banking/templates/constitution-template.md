<!--
Sync Impact Report
- Version change: 2.0.0 -> 2.0.1
- Portability clarification:
  - Added a packaged decision registry, traceability index and Spanish glossary.
  - Corrected DEC-012 attribution so it applies only to SFTP host-key validation.
- Modified principles:
  - IV. JWT completo sigue siendo obligatorio, pero su componente responsable puede ser BFF,
    starter o plataforma y debe quedar documentado; un extractor de jti no autentica.
  - V. Cobertura mínima oficial elevada de 85% a 90%, con objetivo de 100% cuando sea viable.
  - VII. Logs seguros a consola son el baseline; métricas, tracing distribuido, dashboards y
    alertas se activan tras consultar al cliente y documentar responsabilidad.
- Responsibility changes:
  - Sonar, Fortify, pipeline, SAST/SCA y gates corporativos son ejecutados por plataforma; el
    equipo mantiene el proyecto evaluable y corrige hallazgos.
- Project evidence correction:
  - PRJ-ARS-002 registra Redis fail-closed y JWT validado según confirmación del responsable;
    JwtServiceImpl solo extrae jti.
- Added core principles:
  - I. Trazabilidad y autoridad documental
  - II. Aislamiento de arquetipo y límites arquitectónicos
  - III. Contratos versionados y código generado reproducible
  - IV. Seguridad y protección de datos por diseño
  - V. Calidad verificable y estrategia de pruebas
  - VI. Resiliencia, idempotencia y consistencia explícitas
  - VII. Observabilidad y preparación operativa
  - VIII. Simplicidad y capacidades justificadas
- Added sections:
  - Perfiles de arquetipo
  - Reglas condicionadas por capacidad
  - Flujo de desarrollo y gates constitucionales
  - Gobierno
- Removed sections:
  - Estructura preparatoria y lista de brechas pre-Fase 6
- Source decisions incorporated: DEC-001 through DEC-021; DEC-018 through DEC-021 supersede
  the affected scope of DEC-001, DEC-004, DEC-006, DEC-015 and DEC-017.
- Dependent templates:
  - ⚠ plan-template.md: pending banking preset Stage 3
  - ⚠ spec-template.md: pending banking preset Stage 3
  - ⚠ tasks-template.md: pending banking preset Stage 3
  - ✅ references/decision-registry.md: packaged
  - ✅ references/traceability-index.md: packaged
  - ✅ references/glossary.md: packaged
- Deferred items:
  - PRJ-ARS-002 does not identify the concrete JWT validator class; future direct inspection
    should record it without reopening the confirmed responsibility model.
-->

# Constitución de speak-Santander

## Principios centrales

### I. Trazabilidad y autoridad documental

- Toda regla técnica `MUST` estar respaldada por una decisión `DEC-*` o por evidencia
  identificada `SSB-*`/`ARS-*` con fuente y página.
- Las fuentes oficiales, la evidencia de proyectos, el conocimiento curado y la biblioteca
  técnica `MUST` conservar autoridades distintas. Una práctica observada o una recomendación
  no se convierte por sí sola en norma.
- Santander Spring Boot y Arsenal `MUST` permanecer separados cuando la evidencia no demuestre
  equivalencia. Una regla `COMMON` solo puede proceder de evidencia válida en ambos perfiles o
  de una decisión transversal aprobada.
- Toda Specification, Plan y revisión `MUST` poder indicar qué principio, perfil o regla por
  capacidad activa cada requisito técnico.

Rationale: la trazabilidad evita que ejemplos, inferencias o prácticas de un proyecto se
transformen silenciosamente en obligaciones bancarias. Fuentes: gobierno documental,
`DEC-007`, `DEC-008` y matriz de trazabilidad.

### II. Aislamiento de arquetipo y límites arquitectónicos

- Todo proyecto `MUST` declarar `santander-spring-boot` o `arsenal` antes de aplicar reglas
  específicas. Sin arquetipo solo se aplican los principios transversales.
- La versión `MUST` detectarse desde el proyecto descargado, sus POM, dependencias, plugins y
  metadatos; no se asumirá la versión editorial `current` como versión técnica.
- Las dependencias `MUST` respetar el flujo del perfil seleccionado. Ningún controller,
  Resource, delegate o entrada `MAY` acceder directamente a persistencia, SDK o integración
  cuando el perfil exige un caso de uso, servicio, puerto o Provider intermedio.
- Un perfil híbrido `MUST NOT` implementarse hasta enmendar esta Constitución con estructura,
  migración y gates verificables.
- Las reglas de negocio `MUST` permanecer independientes de transporte, persistencia, broker,
  nube y código generado.

Rationale: una separación explícita mantiene el dominio comprobable y evita mezclar la
arquitectura hexagonal SSB con la estructura Arsenal. Evidencia: `SSB-ARCH-001/002/003`,
`ARS-STRUCT-001`, `ARS-TEST-003`, `DEC-009`.

### III. Contratos versionados y código generado reproducible

- Toda especificación OpenAPI, Avro u otro schema contractual `MUST` versionarse y ser la fuente
  del código generado.
- El código generado `MUST` producirse durante el build, `MUST NOT` editarse manualmente y
  `MUST NOT` contener reglas de negocio agregadas a mano.
- El proyecto `MUST` permitir generación y comparación reproducibles. El pipeline corporativo
  `MUST` detectar drift, fallos de generación y cambios contractuales incompatibles; el equipo
  `MUST` corregir los hallazgos reportados, pero `MUST NOT` duplicar infraestructura corporativa.
- DTO contractuales, modelos de dominio y entidades persistentes `MUST` mantenerse separados y
  traducirse mediante adapters/mappers explícitos.
- Todo cambio incompatible `MUST` documentar consumidores afectados, estrategia de transición
  y versión antes de implementación.

Rationale: Contract First y generación reproducible impiden divergencia entre contrato y
ejecución. Evidencia: `SSB-INT-001`, `ARS-INT-002/003`, `DEC-005`.

### IV. Seguridad y protección de datos por diseño

- Toda entrada `MUST` validarse en el límite; autenticación y autorización `MUST` verificarse en
  servidor para la operación y el recurso, aplicando mínimo privilegio.
- Secretos, tokens, contraseñas, PAN, CVV, documentos completos y PII `MUST NOT` aparecer en
  código, configuración versionada, logs, trazas, métricas o DLQ.
- Integraciones `MUST` usar TLS y credenciales/identidades administradas o rotables. Los
  permisos `MUST` limitarse al recurso y operación requeridos.
- Todo JWT `MUST` llegar al uso de negocio después de validar allowlist de algoritmos, firma,
  issuer, audience, `exp` y `nbf`; `none` y algoritmos inesperados `MUST` rechazarse. El clock
  skew `MUST NOT` superar 60 segundos. Specification/Plan `MUST` identificar si valida el BFF,
  un starter o la plataforma. Decodificar el payload o extraer `jti` `MUST NOT` presentarse como
  autenticación; si otro componente valida, la frontera de confianza `MUST` documentarse.
- Redis `MUST NOT` almacenar el JWT en claro. Si mantiene revocación o sesión obligatoria,
  `MUST` usar `jti`/hash, TTL no mayor a la vigencia restante y comportamiento fail-closed.
- La plataforma corporativa `MUST` ejecutar Sonar, Fortify y los gates de seguridad/supply chain
  definidos para la promoción. El equipo `MUST` mantener el proyecto analizable, atender los
  hallazgos y no desactivar controles; no es responsable de implementar o ejecutar localmente
  pipeline, SAST, SCA, secret scanning o SBOM corporativos.

Rationale: el contexto bancario requiere controles verificables sobre identidad, datos y
supply chain. Evidencia/decisiones: `SSB-SEC-001`, `ARS-INT-005`, `DEC-004`, `DEC-009`,
`DEC-015`, `DEC-020`, `DEC-021`.

### V. Calidad verificable y estrategia de pruebas

- La medición oficial de cobertura `MUST` ser la publicada por Sonar/pipeline corporativo y
  `MUST` ser al menos 90%. El proyecto `SHOULD` alcanzar 100% cuando sea razonablemente posible,
  priorizando lógica crítica y casos significativos; código generado se trata según la política
  corporativa sin ocultar código propio.
- Cada cambio `MUST` incluir pruebas proporcionales al riesgo: unitarias para reglas,
  integración para adapters/recursos, contrato para APIs/schemas y arquitectura para límites.
- Casos negativos, límites, concurrencia, duplicados y fallos de dependencias `MUST` probarse
  cuando la capacidad los introduce.
- La cobertura `MUST NOT` sustituir aserciones, pruebas de comportamiento ni revisión. Mutation
  o property-based testing `SHOULD` utilizarse en Money, límites, comisiones e invariantes
  críticas cuando aporte evidencia adicional.
- El código `MUST` usar nombres expresivos, inyección por constructor, responsabilidades
  cohesionadas y ausencia de estado global mutable o field injection.
- Validaciones dispersas `campo == null`/`campo != null` `MUST NOT` modelar reglas de negocio.
  Entradas usan Bean Validation; invariantes usan constructores/value objects/
  `Objects.requireNonNull`; `Optional` se reserva para resultados realmente opcionales. Una
  comparación directa con `null` solo puede localizarse y probarse en una frontera nullable.

Rationale: gates medibles y un modelo válido reducen defectos sin convertir la cobertura en un
objetivo vacío. Evidencia/decisiones: `SSB-TEST-001`, `ARS-TEST-001/002/003`, `DEC-018`,
`DEC-009`, `DEC-010`.

### VI. Resiliencia, idempotencia y consistencia explícitas

- Toda llamada remota `MUST` tener connection timeout, response/read timeout y deadline total.
  Los retries `MUST` ser acotados, aplicar solo a fallos transitorios y respetar idempotencia.
- Toda operación que pueda repetirse `MUST` definir una clave idempotente, alcance, retención y
  efecto atómico. Un timeout o duplicate detection del broker `MUST NOT` interpretarse como
  prueba de resultado único.
- Todo consumidor `MUST` definir retries, backoff, DLQ, mensajes no procesables, replay y
  trazabilidad. Los errores permanentes `MUST NOT` reintentarse.
- Operaciones que combinan DB y mensajería `MUST` usar un patrón explícito como Outbox/Inbox,
  Saga o reconciliación; `MUST NOT` asumir atomicidad distribuida inexistente.
- Circuit breaker, bulkhead y degradación `MUST` definirse según criticidad; un fallback
  financiero `MUST NOT` devolver un resultado engañoso.

Rationale: redes y brokers producen duplicados y resultados inciertos; la resiliencia debe
preservar el negocio, no amplificar fallos. Decisiones: `DEC-002`, `DEC-003`, `DEC-013`,
`DEC-014`.

### VII. Observabilidad y preparación operativa

- Todo servicio `MUST` emitir a consola logs estructurados y sanitizados con timestamp, nivel,
  servicio, ambiente, operación, resultado y código de error. Cuando exista correlation ID o
  trace ID, `MUST` propagarse y registrarse. Tokens, secretos y datos bancarios sensibles
  `MUST NOT` imprimirse; las excepciones `MUST` conservar causa útil sin exponer información.
- Specification `MUST` consultar al cliente si requiere métricas, tracing distribuido,
  dashboards, alertas, health probes, auditoría o integración con una plataforma de monitoreo.
  Cada capacidad aceptada `MUST` pasar a Plan y Tasks con owner y criterio verificable.
- Métricas, tracing distribuido, dashboards y alertas `MAY` omitirse cuando el cliente no los
  solicite y el contrato/plataforma no los exija. Su ausencia `MUST NOT` evaluarse como defecto
  automático; los logs seguros a consola siguen siendo el mínimo obligatorio.
- Si se activan liveness/readiness, `MUST` distinguir vida del proceso de aptitud para recibir
  trabajo. Si se activan alertas o dashboards, `MUST` documentarse su owner y respuesta.
- El proyecto `MUST` mantener build reproducible y artefacto trazable. La evidencia de gates
  corporativos pertenece a la plataforma y el equipo `MUST` atender sus resultados.

Rationale: el mínimo siempre disponible es diagnóstico seguro por consola; la telemetría
avanzada requiere acuerdo con el cliente y una plataforma operativa real. Decisiones:
`DEC-019`, `DEC-020`; evidencia SSB: `SSB-OBS-001`.

### VIII. Simplicidad y capacidades justificadas

- Una tecnología, patrón o anotación opcional `MUST` activarse solo por solicitud explícita o
  por evidencia del requerimiento/proyecto y una selección documentada en Plan.
- Toda selección `MUST` declarar problema, alternativa más simple, beneficio, coste, seguridad,
  operación y pruebas. La biblioteca técnica guía la decisión, pero `MUST NOT` crear obligaciones
  por sí sola.
- `SHOULD` preferirse composición, inmutabilidad, KISS y YAGNI sobre abstracciones o
  infraestructura especulativas.
- Patrones como Strategy, Factory, Saga, CQRS, cache o reactive `MAY` utilizarse cuando sus
  señales y consecuencias estén demostradas. `MUST NOT` utilizarse por moda.
- La complejidad que exceda la solución simple `MUST` registrarse en la sección Complexity
  Tracking del Plan con la alternativa descartada y su razón.

Rationale: Spec Kit debe generar la solución necesaria, no una colección automática de
tecnologías. Decisiones: `DEC-008`, `DEC-009`; biblioteca técnica no normativa.

## Perfiles de arquetipo

### Santander Spring Boot

- La arquitectura `MUST` conservar Domain, Application e Infrastructure según la variante
  detectada. Domain `MUST NOT` depender de Spring, SDKs, DB, HTTP o mensajería.
- Application `MUST` coordinar casos de uso y puertos; Infrastructure `MUST` implementar
  adapters de entrada/salida y configuración tecnológica.
- Controllers y adapters de entrada `MUST` llamar casos de uso/puertos; repositories, clientes,
  brokers y storage `MUST` quedar detrás de puertos de salida.
- Las variantes Web, NotWeb, Reactive, librería y Altair `MUST` aplicarse solo cuando la versión
  y opciones detectadas las soporten; no comparten necesariamente el mismo layout.
- Las reglas automáticas del arquetipo `MUST` quedar configuradas y ejecutables; la plataforma
  corporativa conserva la ejecución oficial y el equipo corrige sus resultados.

Evidencia: `SSB-ARCH-001/002/003`, `SSB-STRUCT-001/002/003/004`, `SSB-PAT-001`.

### Arsenal

- La estructura `MUST` respetar Resource/delegate, Service/ServiceImpl, UseCase,
  Provider/DataProvider, repository, entities/models y mapper según la versión detectada.
- Resource/delegate `MUST` traducir el contrato y delegar; `MUST NOT` contener reglas de negocio
  ni acceder directamente a repository/SDK.
- Service/UseCase `MUST` coordinar la operación; Provider/DataProvider `MUST` encapsular
  integraciones; mapper `MUST` separar modelos. Entidades `MUST NOT` exponerse por API.
- Application, Message Driven y Starter `MUST` tratarse como artefactos distintos. Kafka,
  WebClient, JPA, Contract First, Ehcache, Lombok y MapStruct solo aplican si la capacidad y
  versión se detectan.
- JUnit 5/Mockito, integración y ArchUnit `MUST` quedar configurados y ejecutables conforme a
  las reglas del proyecto; Sonar/Fortify y gates corporativos se verifican por evidencia externa.
- Authn/authz general `MUST` delegarse a plataforma/starter salvo exigencia contractual; un BFF
  activa JWT/Redis solo bajo las reglas de seguridad de esta Constitución.

Evidencia: `ARS-STRUCT-001/002/003`, `ARS-INT-001/002/003/004/005`,
`ARS-PAT-001/002/003`, `ARS-TEST-001/002/003`, `DEC-004`.

## Reglas condicionadas por capacidad

### HTTP y OpenAPI

- El baseline interactivo es connection timeout 2 s, response timeout 5 s y deadline total
  10 s. El Plan `MAY` ajustarlo por SLA/load test, pero `MUST NOT` dejar timeouts ilimitados.
- Se permiten como máximo 2 retries adicionales con delays 200 ms y 500 ms más jitter para
  conexión/timeout, `408`, `429`, `502`, `503` y `504`; `429` respeta `Retry-After`.
- `POST`/`PATCH` solo `MAY` reintentarse con idempotency key y contrato que admita repetición.
- Circuit breaker baseline: ventana 20, mínimo 10, 50% de fallos o llamadas lentas, llamada
  lenta al 80% del response timeout, apertura 30 s y 5 llamadas half-open.
- La Specification y Plan `MUST` documentar errores, compatibilidad, seguridad, SLO y pruebas de
  contrato. Decisiones: `DEC-003`, `DEC-005`, `DEC-014`.

### Kafka, Service Bus, Event Hubs o MQ

- Retry del SDK/transporte: máximo 3 retries con backoff exponencial y jitter. Este contador
  `MUST` permanecer separado del contador de entregas del mensaje.
- Procesamiento: máximo 5 entregas totales antes de DLQ, salvo un límite más estricto del
  contrato. Errores permanentes van directamente al tratamiento no procesable.
- La clave idempotente `MUST` persistirse al menos 30 días o durante toda la ventana de
  replay/conciliación si es mayor.
- DLQ `MUST` registrar motivo sanitizado, contador, timestamps, versión, owner, alerta, runbook y
  replay autorizado.
- Orden, partition/session key, TTL, schema, ack/settlement y reconciliación `MUST` definirse en
  Plan. Decisiones: `DEC-002`, `DEC-013`.

### Persistencia JDBC/JPA

- Transacciones `MUST` ser explícitas, acotadas y `MUST NOT` incluir llamadas remotas salvo una
  necesidad demostrada y diseñada.
- Entidades `MUST NOT` salir del adapter de persistencia. Migraciones `MUST` versionarse y
  probarse desde cero y desde la versión anterior.
- Hikari baseline: `maximumPoolSize=10`, `minimumIdle` no declarado, `connectionTimeout=3s`,
  `validationTimeout=1s`.
- La suma de pools de todas las réplicas `MUST NOT` superar 80% de conexiones disponibles
  después de reservas. `maxLifetime` `MUST` quedar al menos 30 s bajo el límite de
  infraestructura. Todo ajuste requiere load test y métricas. Decisiones: `DEC-011`, `DEC-016`.

### Cache y Redis

- Cache `MUST NOT` ser la única fuente de verdad de una transacción financiera.
- Toda cache `MUST` declarar key, TTL, invalidación, comportamiento ante miss/fallo y protección
  contra stampede. Datos sensibles `MUST` minimizarse/cifrarse según clasificación.
- JWT/Redis sigue el Principio IV y `DEC-015`.

### SFTP, archivos y Blob Storage

- SFTP de producción `MUST` validar host keys con `known_hosts`; `allowUnknownKeys(true)` está
  prohibido. Decisión: `DEC-012`.
- Archivos `MUST` validar tamaño, nombre/ruta, tipo real, encoding, checksum/firma, estructura y
  malware. Carga `SHOULD` usar nombre temporal y rename/commit atómico.
- Procesamiento `MUST` ser idempotente, separar processed/error y definir retención/replay.
- Blob `SHOULD` usar identidad administrada y acceso privado; mensajes `SHOULD` transportar una
  referencia y checksum, no binarios grandes.

### Reactive, concurrencia y batch

- Reactive solo `MAY` activarse con variante/stack soportado y beneficio de I/O demostrado.
  Llamadas bloqueantes `MUST NOT` ejecutarse en el event loop.
- Beans singleton `MUST NOT` mantener estado mutable por request. Pools, colas y paralelismo
  `MUST` ser acotados y observables.
- Procesos batch `MUST` definir checkpoint, restart, idempotencia, ventana, reconciliación y
  control de archivos/registros rechazados.

## Flujo de desarrollo y gates constitucionales

### Specification Gate

Toda Specification `MUST` declarar:

1. Arquetipo o alcance únicamente transversal.
2. Journey, datos sensibles y criterios de aceptación.
3. Capacidades solicitadas/detectadas y garantías de consistencia, entrega y seguridad.
4. Requisitos no funcionales medibles o `NEEDS CLARIFICATION`.
5. Responsable de validación JWT cuando aplique y necesidades de observabilidad consultadas al
   cliente: logs, métricas, tracing, dashboards, alertas y health probes.
6. Para HTTP externo: SLA, timeouts, retry, circuit breaker y fallback; si el cliente no define
   valores, se aplican `DEC-014` y sus baselines.
7. Para mensajería u operaciones repetibles: rol productor/consumidor, riesgo de duplicados,
   necesidad de idempotencia, clave, retención, error de publicación y reconciliación.

No `MAY` fijar una tecnología opcional sin problema/criterio de aceptación que la justifique.

### Plan Gate

El Plan `MUST` pasar Constitution Check antes de research y después del diseño. Debe resolver:

- versión real, estructura y límites del arquetipo;
- contratos, datos, seguridad y clasificación;
- timeouts, retries, idempotencia, DLQ/transacciones cuando apliquen;
- logs obligatorios y capacidades de observabilidad/operación aceptadas por el cliente;
- estrategia de pruebas/gates y migración/rollback;
- Complexity Tracking para toda desviación de la solución simple.

Un gate fallido `MUST` bloquear Tasks e implementación hasta corregir Specification/Plan o
enmendar esta Constitución.

### Tasks e Implementation Gate

- Tasks `MUST` incluir trabajo explícito de contrato, pruebas, seguridad, observabilidad,
  migración y runbook cuando el Plan los requiera.
- El build del proyecto `MUST` ser reproducible y ejecutar codegen y pruebas aplicables. Sonar,
  Fortify, cobertura oficial y controles de supply chain son gates corporativos: Tasks `MUST`
  preparar el proyecto para ellos y corregir resultados, no recrear su infraestructura.
- El código generado `MUST NOT` editarse; cambios se realizan en especificación/generador.
- Toda entrega `MUST` actualizar documentación, decisiones y arquitectura afectadas.

### Review Gate

La revisión `MUST` comprobar trazabilidad, arquetipo, invariantes/null, seguridad, transacciones,
idempotencia, resiliencia, observabilidad, pruebas y compatibilidad. Un pipeline verde `MUST NOT`
sustituir revisión del comportamiento.

## Gobierno

- Esta Constitución prevalece sobre prácticas, ejemplos, biblioteca técnica y preferencias de
  implementación. Documentos inferiores `MUST` alinearse con ella.
- No existen excepciones operativas. Una necesidad incompatible `MUST` resolverse mediante una
  enmienda previa, con rationale, impacto, plan de migración y propagación a artefactos.
- El versionado sigue SemVer:
  - `MAJOR`: eliminación o redefinición incompatible de principios/gobierno.
  - `MINOR`: principio/sección/regla material nueva o ampliada.
  - `PATCH`: aclaración que no cambia obligación.
- Toda enmienda `MUST` actualizar `Sync Impact Report`, fecha, versión, decisiones, Plan y
  templates Spec Kit dependientes.
- Toda Specification/Plan/PR `MUST` verificar cumplimiento. La complejidad `MUST` justificarse;
  una violación no puede aprobarse como excepción.
- La revisión constitucional `MUST` realizarse al incorporar una nueva versión de arquetipo,
  nueva fuente normativa o cambio material de plataforma; como mínimo `SHOULD` revisarse
  semestralmente.
- Hasta inicializar Spec Kit, este archivo es la única fuente canónica. Después, el contenido
  aprobado `MUST` residir en `.specify/memory/constitution.md` y esta ruta `MUST` convertirse en
  referencia para impedir divergencia.
- La instalación bancaria `MUST` conservar el registro portable de decisiones, el índice de
  trazabilidad y el glosario bajo `.specify/presets/santander-banking/references/`. Estas
  referencias explican el origen y la implementación; las obligaciones siguen expresadas de forma
  autocontenida en esta Constitución.

**Version**: 2.0.1 | **Ratified**: 2026-07-17 | **Last Amended**: 2026-08-01
