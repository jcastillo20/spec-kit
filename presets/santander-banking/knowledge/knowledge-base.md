# Base de conocimiento

**Estado:** Consolidado y validado; las interpretaciones están en [conocimiento curado](curated-knowledge.md).
**Fuentes:** `PDF-001`–`PDF-025`
**Cobertura:** 501 páginas
**Naturaleza:** descripción factual; no constituye todavía normativa

## Cómo leer este documento

Esta base explica qué documentan los PDF sobre cada arquetipo. No convierte ejemplos en obligaciones ni presupone equivalencia entre Santander Spring Boot y Arsenal.

- Los IDs `SSB-*` y `ARS-*` enlazan conceptos con la [matriz de trazabilidad](../governance/traceability.md).
- Las reglas comunes `COM-*` solo se crearán con evidencia equivalente o una decisión aprobada.
- Las capacidades opcionales solo se aplicarán si se detectan en el prompt o proyecto.
- Los proyectos objetivo son microservicios; librerías, starters y generadores aparecen como artefactos auxiliares.

El registro detallado de las 32 unidades y su comparación se conserva en la
[matriz de trazabilidad](../governance/traceability.md). Los originales y extracciones extensas no
se distribuyen con el preset; su inventario y procedencia permanecen en el
[inventario de fuentes](../governance/source-inventory.md).

# 1. Santander Spring Boot

## 1.1 Propósito

Santander Spring Boot reúne componentes transversales para aplicaciones basadas en microservicios Java/Spring Boot: configuración, logging, seguridad, clientes y otras capacidades que no deberían reimplementarse en cada servicio. Se incorporan principalmente mediante starters y autoconfiguración. Evidencia: `SSB-GOV-001`, `SSB-PAT-001`; PDF-001, pp. 1-3.

## 1.2 Versiones documentadas

| Ámbito | Fuentes | Observación factual |
|---|---|---|
| Framework 1.x / arquetipos 1.5.2 | PDF-001–PDF-007 | Incluye guía, arquetipos, Altair y propiedades 1.x |
| Arquetipos 2.0.0 / current | PDF-008–PDF-010 | Material posterior de microservicio, librería y propiedades |
| Reglas arquitectónicas | PDF-011 | No muestra versión explícita en el documento |

`PDF-003` y `PDF-004` son duplicados semánticos página por página; ambos originales se conservan porque los binarios difieren.

## 1.3 Arquitectura documentada

El arquetipo declara arquitectura hexagonal con tres paquetes principales: `domain`, `application` e `infrastructure`.

| Capa | Responsabilidad documentada | Componentes citados |
|---|---|---|
| Domain | Contiene lógica central independiente de frameworks | `entity`, `service`, entidades, value objects y servicios de dominio |
| Application | Contiene casos de uso y contratos para interacción | `usecases`, `ports/input`, `ports/output` |
| Infrastructure | Conecta la aplicación con sistemas y tecnologías externas | `adapters/input`, `adapters/output`, `config` |

Los puertos de entrada permiten que adaptadores externos accedan a casos de uso. Los puertos de salida son interfaces implementadas por adaptadores para bases de datos, colas o APIs. La infraestructura contiene código y anotaciones específicos de framework. Evidencia: `SSB-ARCH-001`, `SSB-ARCH-002`; PDF-003, pp. 23-26.

## 1.4 Estructura representativa de un microservicio Web

El ejemplo Servlet/Reactive documenta esta forma general:

```text
project/
├── pom.xml
├── src/main/java/<base-package>/
│   ├── Application.java
│   ├── domain/
│   │   └── service/
│   ├── application/
│   │   ├── usecases/
│   │   └── ports/input/
│   └── infrastructure/
│       ├── adapters/input/rest/
│       └── config/
├── src/main/resources/
│   ├── config/
│   │   ├── application.yml
│   │   └── application-local.properties
│   ├── errors.properties
│   └── errors/
└── src/test/java/<base-package>/
```

El contenido exacto depende de las opciones seleccionadas. El ejemplo incluye caso de uso, puerto de entrada, servicio de dominio, controlador REST, configuración Swagger y pruebas relacionadas. Evidencia: `SSB-STRUCT-002`, `SSB-STRUCT-003`; PDF-003, pp. 29-33.

## 1.5 Variantes generadas

| Variante | Comportamiento documentado |
|---|---|
| Web Servlet | Microservicio web con controlador/adaptador REST y configuración correspondiente |
| Reactive | Variante web reactiva con dependencias y configuración propias |
| NotWeb | Proyecto básico sin servidor web; el ejemplo mínimo no genera inicialmente los paquetes hexagonales |
| Batch | Variante NotWeb con `domain`, `application`, jobs/steps de infraestructura y configuración Spring Batch |

La documentación indica expresamente que el NotWeb mínimo puede no contener inicialmente las capas hexagonales. No debe afirmarse que toda variante genera el mismo árbol. Evidencia: `SSB-STRUCT-001`; PDF-003, pp. 26-30.

## 1.6 Arquetipo de librería

El arquetipo de librería genera un proyecto Spring Boot auxiliar con gestión corporativa de dependencias y plugins mediante parent POM. No representa un microservicio ejecutable y debe tratarse como artefacto de soporte. Evidencia: `SSB-STRUCT-004`; PDF-005, pp. 1-13.

## 1.7 Patrones y mecanismos documentados

| Patrón o mecanismo | Uso documentado | Evidencia |
|---|---|---|
| Arquitectura hexagonal | Aislar negocio de frameworks y servicios externos | SSB-ARCH-001/002 |
| Puertos y adaptadores | Definir contratos de entrada/salida e implementaciones tecnológicas | SSB-ARCH-002 |
| Starter/autoconfiguración | Incorporar capacidades transversales sin configuración manual repetida | SSB-PAT-001 |
| Generación condicional | Producir dependencias, configuración y ejemplos según parámetros | SSB-STRUCT-002 |
| Configuración externa | Usar `application.yml` y propiedades locales para componentes seleccionados | SSB-STRUCT-003, SSB-DICT-001 |

## 1.8 Testing y validación arquitectónica

La guía cubre pruebas unitarias e integración y menciona cobertura superior al 70% en el contexto descrito. El arquetipo genera pruebas para ejemplos. El documento de reglas arquitectónicas valida parent POM, autenticación, Actuator, controllers, configuraciones, repositories y librerías. Todavía no se declara un mínimo común entre arquetipos. Evidencia: `SSB-TEST-001`, `SSB-ARCH-003`; PDF-002, pp. 34-38, PDF-011, pp. 1-14.

## 1.9 Integraciones y capacidades

| Capacidad | Evidencia documental | Aplicación |
|---|---|---|
| OpenAPI/Swagger | Dependencias, configuración y ejemplos según variante | Condicional |
| Base de datos/conectores | Opciones del arquetipo y ejemplos de controller/repository | Condicional |
| Altair | Generación desde Copy Book de clases, puertos, adaptadores y pruebas | Condicional |
| Seguridad | Autenticación, autorización, filtros y propiedades | Condicional por componentes |
| Logging/observabilidad | Logging, contexto y propiedades específicas | Propia del perfil, configuración variable |

Evidencia: `SSB-INT-001`, `SSB-INT-002`, `SSB-INT-003`, `SSB-SEC-001`, `SSB-OBS-001`.

## 1.10 Configuración y límites

- Los catálogos de propiedades 1.x y current abarcan múltiples componentes; una propiedad no debe aplicarse si el componente no está presente.
- La versión efectiva se obtendrá del proyecto descargado.
- Los ejemplos generados no se convierten automáticamente en estructura obligatoria.
- Las diferencias exactas entre 1.5.2 y 2.0.0 permanecen pendientes de validación detallada.

# 2. Arsenal

## 2.1 Propósito y generación

Los documentos presentan Arsenal Backend para microservicios Java 17/Spring Boot 3. Indican que las aplicaciones nuevas deben crearse mediante Gluon Portal; usar únicamente el arquetipo omite archivos y configuraciones SDLC y se reserva para pruebas. Evidencia: `ARS-GOV-001`; PDF-012, p. 1.

## 2.2 Versión y variantes documentadas

| Variante o tema | Fuente | Versión visible |
|---|---|---|
| Backend application | PDF-012 | 3.19.1/current |
| Message Driven | PDF-013 | 3.19.1/current |
| Arsenal Starter | PDF-014 | 3.19.1/current |
| Generadores y guías | PDF-015–PDF-025 | 3.19.1/current o current según documento |

Arsenal Starter es un artefacto reutilizable con autoconfiguración, no un microservicio objetivo. Evidencia: `ARS-STRUCT-003`.

## 2.3 Estructura documentada

La guía de ajuste de una aplicación generada enumera estos paquetes y responsabilidades:

```text
<groupId>/
├── app/resource/          # recurso que implementa el delegate generado
├── service/               # interfaz de servicio
├── service/impl/          # implementación del servicio
├── domain/usecase/        # implementación de casos de uso
├── domain/Provider        # contrato Provider
├── domain/entity/         # datos entre infraestructura y dominio
├── domain/mapper/         # conversión entre modelos
└── infra/dataprovider/    # implementación del Provider
```

La lista anterior reproduce responsabilidades documentadas. No se etiqueta como arquitectura hexagonal equivalente a Santander Spring Boot porque los PDF de Arsenal revisados no realizan esa declaración explícita. Evidencia: `ARS-STRUCT-001`; PDF-012, pp. 9-10.

## 2.4 Contrato OpenAPI y recursos

Cuando se proporciona `ApiYaml`, el plugin OpenAPI genera código en `target`; el recurso de la aplicación debe implementar el delegate generado y ajustar sus operaciones al contrato. El documento usa configuración Spring Boot 3, delegate pattern, generación asíncrona y builders dentro del ejemplo del plugin. Estas opciones pertenecen al ejemplo documentado y aún no son reglas universales. Evidencia: `ARS-INT-002`, `ARS-INT-003`; PDF-012, pp. 4-10, PDF-017, pp. 1-14.

## 2.5 Patrones y mecanismos documentados

| Patrón o mecanismo | Uso documentado | Evidencia |
|---|---|---|
| Resource + delegate | Implementar operaciones generadas desde el contrato | ARS-INT-003 |
| Service interfaz/implementación | Separar contrato de servicio e implementación | ARS-STRUCT-001 |
| UseCase + Provider/DataProvider | Separar operación de dominio y acceso externo | ARS-STRUCT-001 |
| Mapper | Transformar modelos y DTO, con MapStruct simple o personalizado | ARS-PAT-002 |
| Lombok | Reducir código repetitivo con soporte del IDE | ARS-PAT-001 |
| Starter/autoconfiguración | Empaquetar funcionalidad reutilizable | ARS-STRUCT-003 |
| Caché local | Ehcache con configuración Spring Cache | ARS-PAT-003 |

## 2.6 Message Driven y Kafka

La variante Message Driven está orientada al procesamiento de mensajes. La guía Kafka usa Spring Cloud Stream Kafka Binder y documenta bindings, broker y seguridad Kerberos/SASL. Esto solo aplica cuando la capacidad Kafka/Message Driven se detecta. Evidencia: `ARS-STRUCT-002`, `ARS-INT-005`; PDF-013, pp. 1-4, PDF-020, pp. 1-9.

## 2.7 Persistencia y cliente HTTP

- El generador JPA transforma DDL SQL en entidades y repositories, pero no genera relaciones bidireccionales automáticamente. Evidencia: `ARS-INT-001`.
- WebClient se documenta para consumo REST asíncrono/no bloqueante e incluye ejemplos de prueba. Evidencia: `ARS-INT-004`.

Fuentes: PDF-015, pp. 1-3, PDF-018, pp. 1-9.

## 2.8 Testing

| Nivel | Herramientas y alcance documentados | Evidencia |
|---|---|---|
| Unitario | JUnit 5, Mockito, aislamiento de colaboradores y JaCoCo | ARS-TEST-001 |
| Integración | `@SpringBootTest`, recorrido completo o slices y base de datos de prueba | ARS-TEST-002 |
| Arquitectónico | ArchUnit para naming, paquetes, configuración, pool y Contract First | ARS-TEST-003 |

Fuentes: PDF-023, PDF-024, PDF-025.

## 2.9 Límites

- Las capacidades JPA, OpenAPI, Contract First, WebClient, caché y Kafka son condicionales.
- No todas las reglas ArchUnit pueden asumirse para cualquier versión sin detectar primero la versión del proyecto.
- Los snippets de los tutoriales son evidencia de uso, no normativa consolidada.
- No existe en los PDF revisados evidencia suficiente para declarar Arsenal idéntico a la arquitectura hexagonal SSB.

# 3. Comparación transversal

| Tema | Santander Spring Boot | Arsenal | Estado |
|---|---|---|---|
| Arquitectura | Hexagonal explícita con Domain/Application/Infrastructure | Paquetes Resource/Service/UseCase/Provider/DataProvider/Mapper | No equivalentes confirmados |
| Generación | Arquetipos con selección de variantes/componentes | Gluon Portal recomendado; arquetipo para pruebas | Específico por perfil |
| OpenAPI | Configuración y ejemplos según variante | Generador y Contract First con delegate | Capacidad en ambos, implementación diferente |
| Persistencia | Cliente/conectores y ejemplos | Generador JPA desde DDL | Capacidad en ambos, mecanismo diferente |
| HTTP saliente | WebClient recomendado en guía | WebClient documentado en guía dedicada | Candidato transversal pendiente |
| Testing | Unitario/integración y reglas SSB | Unitario/integración/ArchUnit Arsenal | Coincidencia conceptual, políticas distintas |
| Artefactos auxiliares | Librería y plugin Altair | Starter y generadores | Específicos |

No se aprueban todavía reglas `COM-*`.

# 4. Capacidades identificadas

| Capacidad | SSB | Arsenal | Activación futura |
|---|---|---|---|
| `openapi-codegen` | Disponible según arquetipo/variante | Generador dedicado | Inferida desde proyecto/prompt |
| `contract-first` | Evidencia parcial | Guía dedicada | Inferida desde contrato/configuración |
| `kafka` | Componentes/configuración relacionados | Kafka Binder/Message Driven | Inferida desde dependencias/configuración |
| `jpa` | DB/conectores | Generador JPA | Inferida desde dependencias/código |
| `http-client` | WebClient recomendado | WebClient documentado | Inferida desde código/dependencias |
| `local-cache` | Componente general citado | Ehcache documentado | Inferida desde dependencias/configuración |
| `altair` | Plugin dedicado | Sin evidencia | SSB únicamente |
| `message-driven` | No confirmado | Quickstart dedicado | Arsenal únicamente |

# 5. Pendientes posteriores a la curación

1. Desglosar reglas arquitectónicas individuales cuando se conviertan en reglas aplicables.
2. Desglosar propiedades únicamente por capacidades presentes, evitando reproducir catálogos irrelevantes.
3. Comparar diferencias exactas entre versiones SSB.
4. Resolver candidatos transversales mediante evidencia doble o decisión antes de crear `COM-*`.
5. Mantener la integración estructural con Spec Kit pendiente hasta la Fase 9.

# 6. Evidencia de proyectos avanzados

## PRJ-ARS-001 — caso-arsenal-bs-anonimizado

Esta fuente secundaria describe un BS Arsenal avanzado y permite contrastar la documentación
oficial con la práctica actual. Su información portable se conserva en el
[caso de estudio BS](case-studies/arsenal-bs.md).

## PRJ-ARS-002 — caso-arsenal-bff-anonimizado

Esta fuente secundaria corresponde a un BFF Arsenal distinto del caso BS. Confirma Arsenal 3.19.3,
Java 17, Spring Boot 3.5.14 observado en reportes, estructura `app/domain/infra`, OpenAPI/Avro,
Kafka productor, Redis de sesión, Azure Blob, clientes HTTP y pruebas parciales. El
[caso de estudio BFF](case-studies/arsenal-bff.md) mantiene separados cumplimiento,
incumplimiento, falta de evidencia y no aplicabilidad.

Coincidencias con los PDF Arsenal:

- Java 17 y Spring Boot 3; organización con `resource`, `service`, `domain/usecase`, `provider/dataprovider`, entidades y mappers.
- OpenAPI Contract First con delegates generados.
- Kafka/Spring Cloud Stream, pruebas JUnit/Mockito/integración/ArchUnit y uso de Lombok/MapStruct.

Extensiones específicas observadas en el proyecto:

- PostgreSQL con autenticación passwordless de Azure, Blob Storage, Event Hub/Kafka/Avro y SFTP.
- Clientes OpenAPI generados dinámicamente, repositorios nativos, proyecciones y un motor de consultas.

Prácticas candidatas, no normativas:

- Resiliencia para mensajería y HTTP, idempotencia, cobertura objetivo y documentación SDLC.
- Estas propuestas solo podrán promoverse si están alineadas con la documentación oficial y se validan en el proyecto o mediante una decisión.

Limitaciones: el resumen no sustituye la inspección del repositorio. Permanecen por confirmar la versión exacta de Arsenal, métricas de pruebas/cobertura, dependencias reales entre capas, seguridad, reintentos/DLQ, configuración de clientes y otros detalles listados como `GAP-*`.
