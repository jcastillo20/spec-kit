# Catálogo de prácticas de ingeniería de software

> Este documento conserva el inventario inicial de 31 áreas. La versión extensa, navegable y orientada a implementación se encuentra en la [Biblioteca de ingeniería para soluciones bancarias](software-engineering/README.md). Para trabajo futuro debe usarse primero esa biblioteca; este archivo funciona como mapa de cobertura y checklist resumido.

**Estado:** preparación documental previa a la Fase 6; no normativo por sí mismo.
**Uso:** Constitution, Specify, Plan, Tasks, implementación y revisión.
**Niveles:** `MUST (DEBE / OBLIGATORIO)`, `SHOULD (DEBERÍA / RECOMENDADO)` y `MAY (PUEDE / OPCIONAL)`.

## Cómo aplicar el catálogo

- `COMMON`: transversal por decisión aprobada o evidencia equivalente.
- `SSB`: adaptación a Santander Spring Boot y su arquitectura hexagonal.
- `ARS`: adaptación a Arsenal y su estructura documentada.
- `CAP`: solo se activa cuando el prompt o el proyecto demuestra la capacidad.
- `N/A`: no aplica al proyecto evaluado.
- La constitución aprobada prevalece. Este catálogo no crea obligaciones nuevas ni mezcla perfiles.
- Cada revisión debe registrar aplicabilidad y evidencia: `COMMON`, `SSB`, `ARS`, `CAP` o `N/A`.

## 1. Fundamentos de diseño

### Objetivo
Resolver el problema con una estructura comprensible, cohesionada y evolutiva.
### Principios aplicables
Separación de responsabilidades, bajo acoplamiento, alta cohesión y diseño guiado por el dominio.
### MUST (DEBE / OBLIGATORIO)
Preservar límites del arquetipo y dirigir dependencias hacia el núcleo.
### SHOULD (DEBERÍA / RECOMENDADO)
Elegir la solución más simple que satisfaga requisitos y atributos de calidad.
### MAY (PUEDE / OPCIONAL)
Introducir abstracciones cuando exista variabilidad demostrada.
### Santander Spring Boot
Domain no depende de Application ni Infrastructure; los puertos expresan límites.
### Arsenal
Respetar resource, service/usecase y provider/dataprovider según la guía aplicable.
### Capacidades relacionadas
Todas; clasificación `COMMON` con adaptación `SSB` o `ARS`.
### Antipatrones
Capas ceremoniales, dependencias circulares y abstracción especulativa.
### Validaciones automáticas
ArchUnit, análisis de ciclos y revisión de dependencias.
### Evidencia o decisión
`SSB-ARCH-001/002/003`, `ARS-STRUCT-001`, `DEC-009`.

## 2. Código limpio

### Objetivo
Producir código legible, mantenible y seguro de modificar.
### Principios aplicables
Intención explícita, cohesión, simplicidad y ausencia de duplicación injustificada.
### MUST (DEBE / OBLIGATORIO)
Usar nombres expresivos, eliminar código muerto y mantener responsabilidades acotadas.
### SHOULD (DEBERÍA / RECOMENDADO)
Preferir métodos breves y comentarios que expliquen decisiones, no sintaxis.
### MAY (PUEDE / OPCIONAL)
Aplicar refactorizaciones incrementales respaldadas por pruebas.
### Santander Spring Boot
Mantener vocabulario del dominio y de puertos/adaptadores.
### Arsenal
Respetar naming y responsabilidades de Resource, Service, UseCase y Provider.
### Capacidades relacionadas
`COMMON`.
### Antipatrones
Clases dios, boolean blindness, comentarios obsoletos y duplicación.
### Validaciones automáticas
Sonar, Checkstyle/PMD y revisión de complejidad.
### Evidencia o decisión
`DEC-009`.

## 3. SOLID

### Objetivo
Controlar razones de cambio y dependencias.
### Principios aplicables
SRP, OCP, LSP, ISP y DIP.
### MUST (DEBE / OBLIGATORIO)
Aplicar inversión de dependencias en límites con infraestructura.
### SHOULD (DEBERÍA / RECOMENDADO)
Segregar contratos por necesidad del consumidor.
### MAY (PUEDE / OPCIONAL)
Extender comportamiento mediante Strategy o composición.
### Santander Spring Boot
Puertos en el núcleo; adaptadores implementan contratos.
### Arsenal
UseCase/Provider o contratos equivalentes conservan la dirección documentada.
### Capacidades relacionadas
`COMMON`, con implementación por perfil.
### Antipatrones
Interfaces universales, jerarquías frágiles y dependencias concretas desde negocio.
### Validaciones automáticas
ArchUnit y pruebas de sustitución/contrato.
### Evidencia o decisión
`SSB-ARCH-001/002`, `ARS-STRUCT-001`, `DEC-009`.

## 4. DRY, KISS, YAGNI y separación de responsabilidades

### Objetivo
Reducir complejidad accidental sin eliminar claridad.
### Principios aplicables
DRY sobre conocimiento, KISS, YAGNI y SoC.
### MUST (DEBE / OBLIGATORIO)
No duplicar reglas de negocio ni mezclar transporte, negocio y persistencia.
### SHOULD (DEBERÍA / RECOMENDADO)
Tolerar duplicación local antes que una abstracción incorrecta.
### MAY (PUEDE / OPCIONAL)
Extraer componentes compartidos cuando el concepto sea estable.
### Santander Spring Boot
Separar Domain, Application e Infrastructure.
### Arsenal
Separar Resource, Service/UseCase y Provider/DataProvider.
### Capacidades relacionadas
`COMMON`.
### Antipatrones
Utilitarios genéricos, sobreingeniería y abstracciones anticipadas.
### Validaciones automáticas
Duplicación, ciclos y revisión arquitectónica.
### Evidencia o decisión
`DEC-009`.

## 5. Orientación a objetos

### Objetivo
Encapsular estado y comportamiento mediante modelos coherentes.
### Principios aplicables
Encapsulación, composición, polimorfismo e invariantes.
### MUST (DEBE / OBLIGATORIO)
Proteger invariantes y evitar estado público mutable.
### SHOULD (DEBERÍA / RECOMENDADO)
Preferir composición sobre herencia.
### MAY (PUEDE / OPCIONAL)
Usar polimorfismo si elimina condicionales de tipo repetidos.
### Santander Spring Boot
El dominio contiene comportamiento independiente de frameworks.
### Arsenal
No trasladar lógica de negocio a Resource, Entity o Mapper.
### Capacidades relacionadas
`COMMON`.
### Antipatrones
Modelo anémico por defecto, herencia profunda y getters/setters indiscriminados.
### Validaciones automáticas
Pruebas unitarias de invariantes y reglas de acceso.
### Evidencia o decisión
`DEC-009`.

## 6. Diseño de clases y métodos

### Objetivo
Mantener unidades pequeñas, cohesionadas y predecibles.
### Principios aplicables
Una razón de cambio, command-query separation y contratos claros.
### MUST (DEBE / OBLIGATORIO)
Evitar parámetros ambiguos, efectos laterales ocultos y métodos multipropósito.
### SHOULD (DEBERÍA / RECOMENDADO)
Usar tipos de intención y retornar resultados explícitos.
### MAY (PUEDE / OPCIONAL)
Usar builders para construcción compleja justificada.
### Santander Spring Boot
Casos de uso coordinan; adaptadores traducen detalles externos.
### Arsenal
Service/UseCase coordina; Resource no concentra negocio.
### Capacidades relacionadas
`COMMON`.
### Antipatrones
Firmas largas, primitive obsession y métodos con flags de modo.
### Validaciones automáticas
Complejidad cognitiva, tamaño y revisión de API.
### Evidencia o decisión
`DEC-009`.

## 7. Datos, inmutabilidad y estado

### Objetivo
Evitar estados inválidos y efectos laterales difíciles de rastrear.
### Principios aplicables
Inmutabilidad, ownership y mínima mutabilidad.
### MUST (DEBE / OBLIGATORIO)
Modelar obligatoriedad en constructores, records o value objects; evitar estado global mutable.
### SHOULD (DEBERÍA / RECOMENDADO)
Usar colecciones inmutables en fronteras.
### MAY (PUEDE / OPCIONAL)
Aplicar actualización funcional cuando mejore la claridad.
### Santander Spring Boot
Value objects pertenecen al dominio sin anotaciones de infraestructura innecesarias.
### Arsenal
Separar DTO/modelo de contrato, dominio y entidad persistente.
### Capacidades relacionadas
`COMMON`, `CAP:persistence`.
### Antipatrones
Entidades expuestas, setters universales y cachés mutables compartidas.
### Validaciones automáticas
Pruebas de invariantes y detección de mutabilidad.
### Evidencia o decisión
`DEC-009`, `DEC-010`.

## 8. Manejo de errores

### Objetivo
Representar fallos de forma consistente, observable y segura.
### Principios aplicables
Fail fast, preservación de causa y errores de contrato.
### MUST (DEBE / OBLIGATORIO)
No capturar ni silenciar excepciones; mapear errores sin filtrar información sensible.
### SHOULD (DEBERÍA / RECOMENDADO)
Distinguir error de negocio, validación, dependencia y fallo transitorio.
### MAY (PUEDE / OPCIONAL)
Usar tipos resultado para fallos esperados cuando simplifiquen el flujo.
### Santander Spring Boot
Mapear excepciones en adaptadores de entrada/salida.
### Arsenal
Centralizar traducción HTTP/mensajería conforme a componentes documentados.
### Capacidades relacionadas
HTTP, mensajería, persistencia.
### Antipatrones
`catch (Exception)` silencioso, códigos genéricos y stack traces al cliente.
### Validaciones automáticas
Pruebas negativas, contratos de error y reglas de logging.
### Evidencia o decisión
`DEC-009`.

## 9. Patrones de diseño

### Objetivo
Aplicar soluciones conocidas solo ante problemas concretos.
### Principios aplicables
Strategy, Factory, Adapter, Mapper, Builder y Decorator con propósito.
### MUST (DEBE / OBLIGATORIO)
Justificar el patrón por variabilidad, desacoplamiento o testabilidad.
### SHOULD (DEBERÍA / RECOMENDADO)
Preferir composición y patrones simples.
### MAY (PUEDE / OPCIONAL)
Usar patrones adicionales si no contradicen el arquetipo.
### Santander Spring Boot
Adapter y ports son naturales al perfil hexagonal.
### Arsenal
Mapper, delegate, Provider/DataProvider y ServiceImpl siguen la guía aplicable.
### Capacidades relacionadas
`COMMON`, condicionado por perfil.
### Antipatrones
Pattern fever, factories triviales y wrappers sin valor.
### Validaciones automáticas
Revisión arquitectónica y pruebas por contrato.
### Evidencia o decisión
`SSB-PAT-*`, `ARS-PAT-002`, `DEC-009`.

## 10. Patrones arquitectónicos

### Objetivo
Preservar límites y flujo de dependencias a escala de sistema.
### Principios aplicables
Hexagonal, capas, event-driven y contract-first según perfil/capacidad.
### MUST (DEBE / OBLIGATORIO)
No declarar equivalentes arquitecturas distintas ni crear perfiles híbridos sin decisión.
### SHOULD (DEBERÍA / RECOMENDADO)
Documentar componentes, límites, decisiones y flujo de datos.
### MAY (PUEDE / OPCIONAL)
Combinar patrones compatibles con una decisión explícita.
### Santander Spring Boot
Arquitectura hexagonal documentada.
### Arsenal
Estructura oficial Arsenal; puertos/adaptadores solo con evidencia del proyecto.
### Capacidades relacionadas
`SSB`, `ARS`, `CAP:message-driven`, `CAP:contract-first`.
### Antipatrones
Arquitectura por nombre, saltos de capa y híbridos implícitos.
### Validaciones automáticas
ArchUnit y diagramas/ADRs revisados.
### Evidencia o decisión
`SSB-ARCH-001/002/003`, `ARS-STRUCT-001`, `ARS-TEST-003`.

## 11. Domain-Driven Design

### Objetivo
Alinear el modelo con el lenguaje y las reglas del negocio.
### Principios aplicables
Lenguaje ubicuo, bounded contexts, entidades, value objects y servicios de dominio.
### MUST (DEBE / OBLIGATORIO)
No introducir DDD táctico sin complejidad de dominio que lo justifique.
### SHOULD (DEBERÍA / RECOMENDADO)
Nombrar modelos y casos de uso con lenguaje del negocio.
### MAY (PUEDE / OPCIONAL)
Usar agregados y eventos de dominio cuando existan invariantes/límites claros.
### Santander Spring Boot
El dominio es el lugar natural para reglas independientes de tecnología.
### Arsenal
Adaptar DDD sin romper la estructura documentada del arquetipo.
### Capacidades relacionadas
`COMMON`; activación según complejidad.
### Antipatrones
Entidades JPA como dominio universal y agregados gigantes.
### Validaciones automáticas
Pruebas del dominio y revisión de dependencias de framework.
### Evidencia o decisión
`SSB-ARCH-001`, `DEC-009`.

## 12. Microservicios

### Objetivo
Diseñar servicios autónomos con límites y operación claros.
### Principios aplicables
Responsabilidad de negocio, despliegue independiente y fallos aislados.
### MUST (DEBE / OBLIGATORIO)
Definir contrato, ownership de datos, dependencias y observabilidad.
### SHOULD (DEBERÍA / RECOMENDADO)
Minimizar acoplamiento síncrono y diseñar degradación controlada.
### MAY (PUEDE / OPCIONAL)
Usar eventos para desacoplar cuando la consistencia eventual sea aceptable.
### Santander Spring Boot
Aplicar el perfil de microservicio seleccionado, no el de librería.
### Arsenal
Distinguir Application, Message Driven y Starter.
### Capacidades relacionadas
HTTP, mensajería, persistencia, observabilidad.
### Antipatrones
Monolito distribuido, base compartida sin ownership y chatty APIs.
### Validaciones automáticas
Contract tests, health checks y pruebas de resiliencia.
### Evidencia o decisión
`SSB-STRUCT-001/002`, `ARS-STRUCT-001/002/003`.

## 13. Integración

### Objetivo
Aislar sistemas externos y hacer explícitos sus contratos y fallos.
### Principios aplicables
Anti-corruption layer, adapters y tolerancia a fallos.
### MUST (DEBE / OBLIGATORIO)
Encapsular integraciones, validar entradas/salidas y definir timeouts/reintentos aplicables.
### SHOULD (DEBERÍA / RECOMENDADO)
Traducir modelos externos a modelos internos.
### MAY (PUEDE / OPCIONAL)
Usar mocks, stubs o simuladores para pruebas aisladas.
### Santander Spring Boot
Adaptadores de salida implementan puertos.
### Arsenal
Provider/DataProvider o componente documentado encapsula la dependencia.
### Capacidades relacionadas
HTTP, Kafka, Service Bus, SFTP, DB, Redis.
### Antipatrones
SDK externo propagado al dominio y configuración dispersa.
### Validaciones automáticas
Contract/integration tests y escaneo de configuración.
### Evidencia o decisión
`SSB-INT-001/002/003`, `ARS-INT-001/002/003/004/005`, `DEC-002/003/012`.

## 14. APIs

### Objetivo
Ofrecer contratos estables, seguros y evolutivos.
### Principios aplicables
Contract first, compatibilidad, validación y semántica HTTP.
### MUST (DEBE / OBLIGATORIO)
Versionar especificaciones; generar código en build; no editar generado; validar drift.
### SHOULD (DEBERÍA / RECOMENDADO)
Usar errores consistentes, paginación y operaciones idempotentes cuando corresponda.
### MAY (PUEDE / OPCIONAL)
Versionar API solo cuando la evolución incompatible lo exija.
### Santander Spring Boot
Aplicar generación/variante OpenAPI documentada.
### Arsenal
Usar generator, Contract First y delegate según el arquetipo.
### Capacidades relacionadas
`CAP:openapi`, HTTP.
### Antipatrones
Entidades de persistencia expuestas, breaking changes silenciosos y lógica en generado.
### Validaciones automáticas
Lint OpenAPI, diff de compatibilidad y contract tests.
### Evidencia o decisión
`ARS-INT-001/003`, `DEC-005`.

## 15. Programación reactiva

### Objetivo
Gestionar I/O asíncrono y backpressure sin bloquear el flujo.
### Principios aplicables
No bloqueo, composición y control de demanda.
### MUST (DEBE / OBLIGATORIO)
No mezclar llamadas bloqueantes en pipelines reactivos sin aislamiento explícito.
### SHOULD (DEBERÍA / RECOMENDADO)
Mantener contexto, errores y observabilidad a través del pipeline.
### MAY (PUEDE / OPCIONAL)
Usar programación reactiva solo si la carga y stack lo justifican.
### Santander Spring Boot
Activar únicamente en la variante Reactive documentada.
### Arsenal
Aplicar solo si el proyecto y su versión demuestran soporte.
### Capacidades relacionadas
`CAP:reactive`, WebClient, mensajería.
### Antipatrones
`block()` indiscriminado, suscripciones manuales y pipelines anidados.
### Validaciones automáticas
BlockHound/pruebas de no bloqueo y StepVerifier cuando aplique.
### Evidencia o decisión
`SSB-STRUCT-003`; validar versión Arsenal.

## 16. Concurrencia

### Objetivo
Evitar carreras, bloqueos y pérdida de contexto.
### Principios aplicables
Estado aislado, thread safety y concurrencia acotada.
### MUST (DEBE / OBLIGATORIO)
No compartir estado mutable sin sincronización o ownership claro.
### SHOULD (DEBERÍA / RECOMENDADO)
Definir límites de pools, colas y paralelismo según métricas.
### MAY (PUEDE / OPCIONAL)
Usar virtual threads o concurrencia estructurada si el stack aprobado lo soporta.
### Santander Spring Boot
Respetar el modelo de ejecución servlet/reactive seleccionado.
### Arsenal
No asumir configuración concurrente universal; validar starter y plataforma.
### Capacidades relacionadas
HTTP, mensajería, jobs.
### Antipatrones
Pools ilimitados, locks amplios y contexto en `ThreadLocal` no propagado.
### Validaciones automáticas
Pruebas concurrentes, métricas de pool y detección de bloqueos.
### Evidencia o decisión
`DEC-019`, configuración por capacidad y consulta al cliente.

## 17. Seguridad

### Objetivo
Proteger identidad, datos, secretos y superficies de ataque.
### Principios aplicables
Mínimo privilegio, defensa en profundidad y secure by default.
### MUST (DEBE / OBLIGATORIO)
No versionar secretos; validar entradas; no registrar datos sensibles; corregir vulnerabilidades conocidas.
### SHOULD (DEBERÍA / RECOMENDADO)
Aplicar threat modeling y rotación de credenciales según criticidad.
### MAY (PUEDE / OPCIONAL)
Añadir controles reforzados según clasificación de datos.
### Santander Spring Boot
Usar autenticación/autorización y filtros documentados.
### Arsenal
JWT puede validarse en BFF, starter o plataforma, pero el responsable se identifica y prueba; extraer `jti` no autentica.
### Capacidades relacionadas
JWT, Redis, Kafka Kerberos/SASL, SFTP.
### Antipatrones
Credenciales hardcodeadas, `allowUnknownKeys(true)` en producción y autorización solo en UI.
### Validaciones automáticas
Pruebas de autorización en el proyecto; Sonar, Fortify, SAST/SCA, secret scan y DAST por plataforma corporativa, con corrección de hallazgos por el equipo.
### Evidencia o decisión
`SSB-SEC-001`, `ARS-INT-005`, `DEC-004/009/012/020/021`.

## 18. Rendimiento

### Objetivo
Cumplir SLO con recursos previsibles.
### Principios aplicables
Medir antes de optimizar, presupuestos y capacidad.
### MUST (DEBE / OBLIGATORIO)
Evitar optimizaciones sin medición y definir límites de recursos críticos.
### SHOULD (DEBERÍA / RECOMENDADO)
Perfilar hot paths y probar carga representativa.
### MAY (PUEDE / OPCIONAL)
Usar caché cuando haya estrategia de invalidez y beneficio medido.
### Santander Spring Boot
Configurar componentes según variante y ambiente.
### Arsenal
Dimensionar Hikari por ambiente/métricas; no fijar un valor universal.
### Capacidades relacionadas
DB, caché, HTTP, mensajería.
### Antipatrones
N+1, pools arbitrarios, caché sin invalidez y carga completa innecesaria.
### Validaciones automáticas
Load tests, APM, métricas de pool y consultas.
### Evidencia o decisión
`DEC-011`, `ARS-TEST-003`.

## 19. Resiliencia

### Objetivo
Contener fallos y recuperarse sin amplificar incidentes.
### Principios aplicables
Timeout, retry seguro, backoff, circuit breaker, bulkhead e idempotencia.
### MUST (DEBE / OBLIGATORIO)
HTTP externo define timeouts y retry idempotente; consumers definen retry, backoff, DLQ, idempotencia y no procesables.
### SHOULD (DEBERÍA / RECOMENDADO)
Añadir circuit breaker/bulkhead según criticidad y presupuesto de fallo.
### MAY (PUEDE / OPCIONAL)
Implementar degradación funcional aprobada.
### Santander Spring Boot
Configurar en adaptadores y componentes soportados.
### Arsenal
Configurar en clientes/binders/starter según versión y plataforma.
### Capacidades relacionadas
HTTP, Kafka, Service Bus.
### Antipatrones
Retries infinitos, retry de operaciones no idempotentes y timeouts implícitos.
### Validaciones automáticas
Fault injection, pruebas de timeout/retry/DLQ y métricas.
### Evidencia o decisión
`DEC-002`, `DEC-003`.

## 20. Observabilidad

### Objetivo
Explicar estado, comportamiento y fallos del servicio.
### Principios aplicables
Logs seguros a consola; telemetría avanzada condicionada por cliente/contrato/plataforma.
### MUST (DEBE / OBLIGATORIO)
Emitir logs estructurados y sanitizados a consola, propagando correlation/trace ID cuando exista; consultar al cliente por capacidades adicionales.
### SHOULD (DEBERÍA / RECOMENDADO)
Si se activa telemetría avanzada, relacionarla con SLO, owner y operación accionable.
### MAY (PUEDE / OPCIONAL)
Añadir métricas, tracing distribuido, health checks, dashboards, alertas y métricas de negocio aprobadas cuando se soliciten.
### Santander Spring Boot
Usar logging/contexto y componentes oficiales.
### Arsenal
Usar starter/plataforma y Actuator solo cuando el alcance acordado los active.
### Capacidades relacionadas
HTTP, mensajería, persistencia.
### Antipatrones
Logs sin contexto, alta cardinalidad y health checks siempre verdes.
### Validaciones automáticas
Probar estructura/sanitización de logs; si se activan capacidades avanzadas, probar propagación, health, dashboards y alertas correspondientes.
### Evidencia o decisión
`SSB-OBS-001`, `DEC-019`, `PRJ-ARS-001`.

## 21. Pruebas

### Objetivo
Proveer confianza proporcional al riesgo.
### Principios aplicables
Pirámide/estrategia de pruebas, aislamiento y comportamiento observable.
### MUST (DEBE / OBLIGATORIO)
Mantener mínimo 90% oficial en Sonar/pipeline corporativo y pruebas unitarias, integración, contrato y arquitectura aplicables.
### SHOULD (DEBERÍA / RECOMENDADO)
Alcanzar 100% cuando sea razonablemente posible, priorizando lógica crítica y comprobando casos negativos/límites.
### MAY (PUEDE / OPCIONAL)
Usar property-based, mutation o end-to-end según riesgo.
### Santander Spring Boot
Aplicar unitarias, integración y reglas arquitectónicas documentadas.
### Arsenal
JUnit 5, Mockito, Spring tests y ArchUnit según guía.
### Capacidades relacionadas
Todas.
### Antipatrones
Pruebas frágiles de implementación, mocks excesivos y cobertura sin aserciones.
### Validaciones automáticas
Quality gate, mutation opcional y flakiness tracking.
### Evidencia o decisión
`SSB-TEST-001`, `ARS-TEST-001/002/003`, `DEC-018`.

## 22. Configuración

### Objetivo
Separar configuración de código y gestionar ambientes con seguridad.
### Principios aplicables
Externalized configuration, defaults seguros y validación temprana.
### MUST (DEBE / OBLIGATORIO)
No versionar secretos; validar propiedades obligatorias al iniciar.
### SHOULD (DEBERÍA / RECOMENDADO)
Documentar unidades, rangos y efectos de cada propiedad.
### MAY (PUEDE / OPCIONAL)
Usar feature flags con owner, expiración y observabilidad.
### Santander Spring Boot
Usar properties/autoconfiguración del componente seleccionado.
### Arsenal
Usar starter/plataforma y configuración del artefacto aplicable.
### Capacidades relacionadas
Todas las integraciones.
### Antipatrones
Magic values, defaults inseguros y flags permanentes.
### Validaciones automáticas
ConfigurationProperties validation y escaneo de secretos.
### Evidencia o decisión
`SSB-GOV-*`, `ARS-GOV-*`, `DEC-009`.

## 23. Persistencia

### Objetivo
Mantener consistencia, aislamiento y rendimiento de datos.
### Principios aplicables
Ownership, transacciones acotadas y separación de modelos.
### MUST (DEBE / OBLIGATORIO)
No exponer entidades; definir transacciones; evitar llamadas remotas dentro de transacciones salvo justificación.
### SHOULD (DEBERÍA / RECOMENDADO)
Diseñar índices/consultas con evidencia y controlar N+1.
### MAY (PUEDE / OPCIONAL)
Usar optimistic locking, outbox u otros patrones según concurrencia/consistencia.
### Santander Spring Boot
Persistencia es adaptador de salida detrás de un puerto.
### Arsenal
Usar entities, repository y mapper documentados; Hikari por ambiente/métricas.
### Capacidades relacionadas
`CAP:jpa`, DB, transacciones.
### Antipatrones
Entidad como DTO, transacción extensa y pool universal.
### Validaciones automáticas
Integration tests, migraciones, métricas Hikari y análisis SQL.
### Evidencia o decisión
`ARS-INT-002`, `DEC-011`.

## 24. Mensajería y eventos

### Objetivo
Procesar mensajes de forma confiable, trazable e idempotente.
### Principios aplicables
At-least-once consciente, idempotencia, DLQ y schema evolution.
### MUST (DEBE / OBLIGATORIO)
Definir retries, backoff, DLQ, idempotencia, no procesables y versionar esquemas.
### SHOULD (DEBERÍA / RECOMENDADO)
Propagar correlation ID y documentar orden/particionado.
### MAY (PUEDE / OPCIONAL)
Usar outbox/inbox cuando la consistencia lo requiera.
### Santander Spring Boot
Aplicar componentes Kafka/mensajería seleccionados.
### Arsenal
Aplicar Message Driven/Cloud Stream Binder y seguridad documentada.
### Capacidades relacionadas
Kafka, Service Bus, Avro, Event Hub.
### Antipatrones
Poison pill infinito, ack prematuro y esquema incompatible.
### Validaciones automáticas
Contract/schema tests, pruebas DLQ/replay e idempotencia.
### Evidencia o decisión
`ARS-INT-004/005`, `DEC-002/005/006`.

## 25. Calidad estática

### Objetivo
Detectar defectos y degradación antes de integrar.
### Principios aplicables
Quality gates, feedback temprano y reglas versionadas.
### MUST (DEBE / OBLIGATORIO)
Superar gates acordados de cobertura, seguridad y arquitectura.
### SHOULD (DEBERÍA / RECOMENDADO)
Mantener deuda nueva en cero o justificada por decisión.
### MAY (PUEDE / OPCIONAL)
Añadir reglas específicas del dominio/equipo.
### Santander Spring Boot
Conservar reglas del arquetipo y análisis arquitectónico.
### Arsenal
Conservar ArchUnit, naming y reglas del starter/arquetipo.
### Capacidades relacionadas
Todas.
### Antipatrones
Suppressions globales, baseline que oculta defectos y gates locales distintos.
### Validaciones automáticas
Checkstyle/PMD y ArchUnit disponibles en el proyecto; Sonar, Fortify y SAST/SCA por plataforma corporativa.
### Evidencia o decisión
`SSB-ARCH-003`, `ARS-TEST-003`, `DEC-009/018/020`.

## 26. Revisión de código

### Objetivo
Verificar corrección, diseño, seguridad y mantenibilidad antes de integrar.
### Principios aplicables
Cambios pequeños, evidencia y responsabilidad compartida.
### MUST (DEBE / OBLIGATORIO)
Revisar contrato, arquitectura, pruebas, seguridad, observabilidad y compatibilidad.
### SHOULD (DEBERÍA / RECOMENDADO)
Explicar intención y riesgo; separar refactorización de cambio funcional.
### MAY (PUEDE / OPCIONAL)
Usar checklists específicas por capacidad.
### Santander Spring Boot
Comprobar dirección de puertos/adaptadores.
### Arsenal
Comprobar paquetes, naming y roles documentados.
### Capacidades relacionadas
Todas.
### Antipatrones
PR gigantes, aprobación superficial y cambios generados mezclados.
### Validaciones automáticas
Plantilla de PR, checks obligatorios y CODEOWNERS si aplica.
### Evidencia o decisión
`DEC-009`.

## 27. Dependencias

### Objetivo
Controlar riesgo, compatibilidad y superficie de mantenimiento.
### Principios aplicables
Mínimo necesario, versiones gobernadas y provenance.
### MUST (DEBE / OBLIGATORIO)
No añadir dependencias sin propósito; no usar versiones vulnerables conocidas.
### SHOULD (DEBERÍA / RECOMENDADO)
Usar BOM/starter aprobado y actualizar incrementalmente.
### MAY (PUEDE / OPCIONAL)
Sustituir librerías por plataforma estándar cuando reduzca riesgo.
### Santander Spring Boot
Respetar BOM, starters y componentes compatibles del perfil.
### Arsenal
Respetar versión del proyecto descargado y starters Arsenal aplicables.
### Capacidades relacionadas
Todas.
### Antipatrones
Versiones flotantes, dependencias duplicadas y SDK sin encapsular.
### Validaciones automáticas
SCA, dependency convergence y SBOM.
### Evidencia o decisión
Versión detectada desde proyecto; `DEC-009`.

## 28. DevOps y CI/CD

### Objetivo
Construir, probar y desplegar de forma repetible y auditable.
### Principios aplicables
Build reproducible, shift-left y promoción de artefacto inmutable.
### MUST (DEBE / OBLIGATORIO)
Mantener build/pruebas reproducibles, generar código desde especificaciones y corregir drift/hallazgos reportados por gates corporativos.
### SHOULD (DEBERÍA / RECOMENDADO)
Coordinar rollback y evidencia con plataforma corporativa según alcance.
### MAY (PUEDE / OPCIONAL)
Usar despliegue progresivo según criticidad.
### Santander Spring Boot
Usar build compatible con el arquetipo y quedar preparado para el pipeline corporativo.
### Arsenal
Respetar plugins/generadores y quality gates del proyecto.
### Capacidades relacionadas
OpenAPI, Avro, contenedores, plataforma.
### Antipatrones
Build manual, regeneración no determinista y secretos en pipeline.
### Validaciones automáticas
Reproducibility check y pruebas del proyecto; Sonar, Fortify, SAST/SCA y policy gates por plataforma corporativa.
### Evidencia o decisión
`DEC-005`, `DEC-009`, `DEC-018`, `DEC-020`.

## 29. Documentación

### Objetivo
Conservar intención, contratos, operación y trazabilidad.
### Principios aplicables
Fuente única, enlaces verificables y documentación junto al cambio.
### MUST (DEBE / OBLIGATORIO)
Actualizar documentos afectados y enlazar fuente/decisión de toda regla.
### SHOULD (DEBERÍA / RECOMENDADO)
Documentar ADRs, operación, contratos y decisiones no evidentes.
### MAY (PUEDE / OPCIONAL)
Generar documentación técnica desde fuentes versionadas.
### Santander Spring Boot
Documentar adaptación del perfil y capacidades activas.
### Arsenal
Documentar artefacto, versión detectada y capacidades activas.
### Capacidades relacionadas
Todas.
### Antipatrones
README obsoleto, duplicación normativa y enlaces rotos.
### Validaciones automáticas
Link checker, lint Markdown y trazabilidad.
### Evidencia o decisión
Reglas permanentes de gobierno; `DEC-005`.

## 30. Antipatrones

### Objetivo
Reconocer soluciones recurrentes que elevan acoplamiento, riesgo o coste.
### Principios aplicables
Prevención mediante evidencia, revisión y refactorización segura.
### MUST (DEBE / OBLIGATORIO)
No introducir saltos de capa, secretos, null checks dispersos, código generado editado ni fallos silenciados.
### SHOULD (DEBERÍA / RECOMENDADO)
Registrar deuda existente y planificar su corrección por riesgo.
### MAY (PUEDE / OPCIONAL)
Mantener una lista contextual de olores por equipo/capacidad.
### Santander Spring Boot
Evitar lógica de negocio en Infrastructure o adaptadores de entrada.
### Arsenal
Evitar lógica en Resource, Entity, Mapper o artefactos generados.
### Capacidades relacionadas
Todas.
### Antipatrones
God object, shared mutable state, retry infinito, N+1 y distributed monolith.
### Validaciones automáticas
Sonar, ArchUnit, SAST/SCA y revisión.
### Evidencia o decisión
`DEC-005/009/010/012`.

## 31. Java y Spring

### Objetivo
Usar Java y Spring de forma idiomática, explícita y compatible con el arquetipo.
### Principios aplicables
Inyección por constructor, configuración tipada, validación declarativa y transacciones explícitas.
### MUST (DEBE / OBLIGATORIO)
Usar inyección por constructor; Jakarta Validation en entradas; `Objects.requireNonNull()` para invariantes; no usar field injection.
### SHOULD (DEBERÍA / RECOMENDADO)
Preferir records/value objects, configuración tipada y anotaciones con propósito.
### MAY (PUEDE / OPCIONAL)
Usar Lombok, builders o APIs modernas si la versión detectada los soporta y mejoran claridad.
### Santander Spring Boot
Respetar componentes, starters y variantes Servlet/NotWeb/Reactive seleccionadas.
### Arsenal
Respetar BOM/starter, Contract First, MapStruct/JPA y convenciones de la versión detectada.
### Capacidades relacionadas
Spring MVC/WebFlux, Validation, JPA, Kafka, OpenAPI.
### Antipatrones
Field injection, `Optional` como campo indiscriminado, anotaciones mágicas y `null` como flujo de negocio.
### Validaciones automáticas
Compilación con warnings controlados, ArchUnit, Bean Validation tests y análisis estático.
### Evidencia o decisión
`DEC-005/009/010/011` y documentación del perfil/versiones.

## Política consolidada de `null`

### MUST (DEBE / OBLIGATORIO)

- Evitar `campo == null` y `campo != null` dispersos como validación de negocio.
- Validar entradas con Jakarta Bean Validation: `@NotNull`, `@NotBlank`, `@Valid` y restricciones específicas.
- Usar `Objects.requireNonNull()` para invariantes internas.
- Modelar campos obligatorios mediante constructores, records o value objects.
- Usar `Optional` únicamente para resultados realmente opcionales.
- Permitir comparaciones directas con `null` solo al integrar APIs nullable o código legado/generado, localizándolas y probándolas en el adaptador correspondiente.

## Checklist de aplicación

- [ ] Se identificó `COMMON`, `SSB`, `ARS`, `CAP` o `N/A` por tema relevante.
- [ ] No se mezclaron perfiles ni se activaron capacidades sin evidencia.
- [ ] Cada `MUST` candidato enlaza una fuente o decisión antes de llegar a la constitución.
- [ ] Arquitectura, pruebas, seguridad, resiliencia y observabilidad fueron consideradas.
- [ ] El tratamiento de `null` está localizado, declarado y probado.
- [ ] El cierre enumera archivos y presenta la arquitectura comentada actual.
