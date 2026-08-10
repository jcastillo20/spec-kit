# Conocimiento curado

**Estado:** Fase 5 completada; material interpretativo no normativo.
**Propósito:** concentrar en un solo documento las diez categorías usadas para redactar la constitución.

## Reglas de lectura

- `COMMON` solo existe con evidencia equivalente en ambos arquetipos o una decisión aprobada.
- Las similitudes conceptuales no convierten una práctica en regla común.
- Las capacidades se activan únicamente cuando el prompt, dependencias, configuración o código demuestran que existen.
- `PRJ-ARS-001` es evidencia práctica secundaria y no sustituye los PDF.

## 1. Arquitectura

### Santander Spring Boot

- Arquitectura hexagonal explícita con Domain, Application e Infrastructure.
- Domain conserva la lógica de negocio sin dependencias tecnológicas.
- Application coordina casos de uso y puertos; Infrastructure implementa adaptadores.
- Las reglas de análisis verifican convenciones adicionales para microservicios y librerías.

### Arsenal

- Estructura documentada mediante resource, service/service.impl, usecase, provider/dataprovider, repository, entities y mappers.
- Contract First genera contratos/delegates y ArchUnit controla ubicación, naming y restricciones.
- No se declara equivalente a la arquitectura hexagonal SSB. El proyecto avanzado sí reporta puertos/adaptadores, pero esto es evidencia del proyecto, no definición universal de Arsenal.

### Resultado curado

No hay arquitectura `COMMON`. Solo es candidato común el principio general de separación de responsabilidades.

Evidencia: `SSB-ARCH-001/002/003`, `ARS-STRUCT-001`, `ARS-TEST-003`.

## 2. Estructura del proyecto

### Santander Spring Boot

- Layout `domain`, `application` e `infrastructure` condicionado por Web/Servlet, NotWeb o Reactive.
- API, persistencia, conectores y ejemplos dependen de las opciones de generación.
- El arquetipo de librería es auxiliar y distinto del microservicio.

### Arsenal

- Layout por resource, service, domain/usecase, provider/dataprovider, repository, entities/models y mapper.
- Application, Message Driven y Starter son artefactos diferentes.
- El proyecto avanzado añade integraciones específicas sin redefinir el layout oficial.

### Resultado curado

No existe estructura común. Un perfil híbrido requiere una decisión explícita.

Evidencia: `SSB-STRUCT-001/002/003/004`, `ARS-STRUCT-001/002/003`.

## 3. Naming

- SSB obtiene convenciones desde la estructura generada y sus reglas automáticas.
- Arsenal documenta sufijos y paquetes mediante ArchUnit, incluidos Resource/Controller y Service/ServiceImpl según la regla aplicable.
- Contract First, JPA y MapStruct introducen nombres generados específicos.
- El catálogo exacto debe resolverse por versión; no hay `COM-NAME-*`.

Evidencia: `SSB-ARCH-003`, `ARS-TEST-003`, `ARS-PAT-002`, `ARS-INT-001/003`.

## 4. Patrones

### Santander Spring Boot

- Puertos y adaptadores, starters, autoconfiguración y adaptadores intercambiables.
- Altair genera puertos/adaptadores como capacidad opcional.

### Arsenal

- Resource + delegate, Service + implementación, UseCase + Provider/DataProvider y Mapper.
- Starter/autoconfiguración y caché local Ehcache cuando corresponda.

### Capacidades

| Capacidad | Patrón documentado |
|---|---|
| `contract-first` | Contrato OAS3, generación y delegate |
| `message-driven` | Bindings y procesamiento de mensajes |
| `local-cache` | Spring Cache + Ehcache en Arsenal |
| `http-client` | WebClient según la guía aplicable |
| `altair` | Generación hexagonal SSB desde Copy Book |

No convertir snippets ni patrones del proyecto avanzado en obligaciones generales.

## 5. Testing

### Santander Spring Boot

- Pruebas unitarias, integración y reglas arquitectónicas.
- `PDF-002` declara cobertura superior al 70% en su contexto; no se generaliza como umbral actual.

### Arsenal

- JUnit 5 y Mockito para unitarias.
- `@SpringBootTest`, recorrido completo o slices y base de prueba para integración.
- ArchUnit para naming, paquetes, configuración, pool y Contract First.

### Política aprobada para preparar la constitución

- `MUST`: mínimo 90% en la medición oficial de Sonar/pipeline corporativo.
- `SHOULD`: alcanzar 100% cuando sea razonablemente posible, priorizando lógica crítica y código propio comprobable.
- La cobertura local es informativa si difiere del quality gate oficial.
- Decisión vigente: `DEC-018` (supera el umbral de `DEC-001`).

Evidencia: `SSB-TEST-001`, `SSB-ARCH-003`, `ARS-TEST-001/002/003`.

## 6. Integraciones

| Capacidad | Santander Spring Boot | Arsenal | Aplicación |
|---|---|---|---|
| OpenAPI | Según variante/generación | Generator + Contract First | Condicional |
| JPA/persistencia | DB y conectores seleccionados | DDL → entities/repositories | Condicional |
| HTTP | WebClient recomendado | WebClient documentado | Condicional |
| Kafka | Componentes relacionados | Cloud Stream Binder, Kerberos/SASL | Condicional |
| Altair | Plugin dedicado | Sin evidencia | SSB |
| Caché local | Componente general | Ehcache | Condicional |

Para `PRJ-ARS-001`, PostgreSQL/Azure passwordless, Blob, Event Hub/Avro y SFTP son extensiones del proyecto. `DEC-002` y `DEC-003` hacen obligatoria la resiliencia; `DEC-013` y `DEC-014` fijan defaults iniciales de mensajería y HTTP que cada Plan puede endurecer o ajustar con evidencia del SLA y la dependencia.

Evidencia: `SSB-INT-001/002/003`, `ARS-INT-001/002/003/004/005`.

## 7. Seguridad

- SSB documenta autenticación, autorización, filtros y propiedades condicionadas por componentes.
- Arsenal documenta Kerberos/SASL para Kafka. Por `DEC-004` y `DEC-021`, un BFF puede validar JWT en aplicación, starter o plataforma, pero Specification/Plan identifica al responsable y garantiza firma, algoritmo y claims antes del uso de negocio. Extraer `jti` no autentica.
- `allowUnknownKeys(true)` pertenece a Spring Integration SFTP y acepta hosts con claves desconocidas o cambiadas. Por `DEC-012` se prohíbe en producción y se exige `known_hosts`.
- Tokens, credenciales y datos personales no deben aparecer en logs.

Evidencia: `SSB-SEC-001`, `ARS-INT-005`.

## 8. Observabilidad

Por `DEC-019`, ambos arquetipos tienen un baseline obligatorio y capacidades avanzadas condicionadas:

- Logs estructurados y sanitizados a consola, con correlation/trace ID cuando exista.
- Specification consulta al cliente por métricas, health checks, trazas distribuidas, alertas y dashboards.
- Las capacidades avanzadas solo se implementan si el cliente, contrato o plataforma las requiere y quedan en Plan/Tasks.
- Sonar, Fortify y operación corporativa aportan evidencia externa; el equipo corrige hallazgos sin recrear esas plataformas.

SSB aporta evidencia oficial de logging/contexto (`SSB-OBS-001`). Para ambos perfiles, el baseline y la consulta al cliente proceden de `DEC-019`; `PRJ-ARS-001` aporta evidencia práctica de starter de observabilidad y Actuator sin volverlos obligatorios.

## 9. Diccionario

| Término | Significado |
|---|---|
| Arquetipo | Perfil documental/técnico seleccionado: `santander-spring-boot` o `arsenal` |
| Capacidad | Funcionalidad detectada desde prompt o proyecto que activa reglas condicionales |
| `COMMON` | Regla respaldada en ambos perfiles o por decisión |
| `current` | Etiqueta editorial, no versión técnica |
| Evidencia secundaria | Información de proyecto real que complementa, pero no sustituye, los PDF |
| Contract First | Contrato OpenAPI como entrada formal de generación/implementación |
| Código generado | Salida reproducible de OpenAPI/Avro u otro generador; no debe editarse manualmente |

## 9.1 Buenas prácticas transversales aprobadas

Aplican a ambos arquetipos por `DEC-009` y `DEC-010`, respetando siempre su arquitectura específica.

### `MUST (DEBE / OBLIGATORIO)`

- Mantener dependencias dirigidas según el arquetipo; no saltar capas ni acceder directamente a infraestructura desde entradas.
- Usar nombres expresivos, responsabilidades cohesionadas, métodos acotados y eliminar código muerto o duplicación injustificada.
- Usar inyección por constructor; evitar estado global mutable y field injection.
- Validar entradas en los límites mediante Jakarta Bean Validation o mecanismo equivalente.
- Evitar `campo == null` y `campo != null` dispersos como validación de negocio.
- Validar entradas con Jakarta Bean Validation (`@NotNull`, `@NotBlank`, `@Valid` u otra restricción apropiada).
- Usar `Objects.requireNonNull()` para invariantes internas y modelar campos obligatorios mediante constructores, records o value objects.
- Usar `Optional` únicamente como resultado realmente opcional; no como sustituto general de un buen modelo de dominio.
- Permitir comparaciones directas con `null` solo en un adaptador/límite que consuma una API nullable, manteniéndolas localizadas y probadas.
- No capturar y silenciar excepciones; mapearlas al error del contrato y preservar la causa.
- No exponer entidades de persistencia directamente por API; usar DTO/modelos y mappers.
- No guardar secretos en código/configuración versionada ni registrar tokens, contraseñas o datos sensibles.
- Aplicar mínimo privilegio, límites de entrada y dependencias sin vulnerabilidades conocidas.
- Mantener pruebas unitarias, integración, contrato y arquitectura según funcionalidad/capacidades.
- No editar código generado ni duplicar lógica dentro de artefactos generados.
- Usar transacciones con alcance explícito y evitar llamadas remotas dentro de transacciones de base de datos salvo necesidad demostrada.

### `SHOULD (DEBERÍA / RECOMENDADO)`

- Preferir objetos inmutables/value objects para conceptos de dominio.
- Preferir composición sobre herencia y patrones simples sobre abstracciones especulativas.
- Encapsular sistemas externos mediante puertos, Provider/DataProvider o adaptadores según el arquetipo.
- Diseñar operaciones idempotentes cuando puedan repetirse.
- Usar mappers explícitos/MapStruct cuando reduzcan acoplamiento y error manual.
- Documentar decisiones no evidentes y contratos públicos; evitar comentarios que repitan el código.

### `MAY (PUEDE / OPCIONAL)`

- Usar Lombok, records, builders, strategy, factory, adapter, mapper y otros patrones cuando resuelvan una necesidad concreta.
- Usar anotaciones para configuración, validación, transacciones o generación cuando no oculten comportamiento crítico.

No se impone un patrón o anotación por moda: debe reducir acoplamiento, duplicación o complejidad demostrable.

El desarrollo detallado y reutilizable de estas reglas está en el [catálogo de prácticas de ingeniería](software-engineering-practices.md). El catálogo apoya Constitution, Specify, Plan, Tasks, implementación y revisión, pero sigue siendo material preparatorio no normativo hasta que una regla se incorpore a la constitución.

## 10. Ejemplos

| ID | Perfil | Propósito | Fuente | Límite |
|---|---|---|---|---|
| SAMPLE-SSB-001 | SSB | Layout hexagonal generado | PDF-003/008 | Versión y opciones |
| SAMPLE-SSB-002 | SSB | Generación Altair | PDF-006 | Solo Altair |
| SAMPLE-ARS-001 | Arsenal | Quickstart de aplicación | PDF-012 | 3.19.1 documentado |
| SAMPLE-ARS-002 | Arsenal | Contract First/delegates | PDF-017 | Contrato/generador |
| SAMPLE-ARS-003 | Arsenal | Unitarias, integración y ArchUnit | PDF-023/024/025 | Versión/capacidad |
| SAMPLE-PRJ-001 | Arsenal | Proyecto avanzado | PRJ-ARS-001 | Evidencia secundaria |

Un ejemplo demuestra una forma de uso; no constituye por sí mismo una regla obligatoria.

## Asuntos condicionados para la constitución

1. El catálogo exacto de naming se obtiene de la versión detectada del arquetipo.
2. Mensajería usa `DEC-013`; el Plan ajusta por broker, SLA y ventana de conciliación.
3. HTTP usa `DEC-014`; el Plan ajusta dentro de un presupuesto total de latencia.
4. JWT/Redis usa `DEC-015`; claims adicionales y TTL se resuelven desde el contrato BFF.
5. Hikari usa `DEC-016`; el Plan valida el pool mediante presupuesto global y load test.
6. SDLC separa responsabilidades del equipo y plataforma mediante `DEC-020`; la política corporativa puede añadir artefactos.

No quedan parámetros técnicos abiertos que impidan iniciar la Fase 6. Los valores dependientes del proyecto se resolverán como reglas condicionadas durante Specify/Plan y no como excepciones silenciosas.
