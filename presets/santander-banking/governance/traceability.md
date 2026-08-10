# Matriz de trazabilidad

## Prefijos

`PDF` fuente; `SSB` Santander Spring Boot; `ARS` Arsenal; `PRJ` proyecto real; `PRA` práctica observada; `COM` común; `CAP` capacidad; `CF` conflicto; `DEC` decisión.

## Santander Spring Boot

| ID | Concepto | Versión | Fuente/páginas | Categoría | Aplicabilidad | Estado |
|---|---|---|---|---|---|---|
| SSB-GOV-001 | Propósito del framework | 1.x | PDF-001 pp. 1-3 | Gobierno | SANTANDER_SPRING_BOOT_ONLY | extraído |
| SSB-PAT-001 | Starters y autoconfiguración | 1.x | PDF-001 pp. 1-10 | Patrones | SANTANDER_SPRING_BOOT_ONLY | extraído |
| SSB-ARCH-001 | Capas hexagonales | 1.x/1.5.2 | PDF-002 pp. 8-10; PDF-003 pp. 1-2 | Arquitectura | SANTANDER_SPRING_BOOT_ONLY | extraído |
| SSB-ARCH-002 | Puertos y adaptadores | 1.x | PDF-002 pp. 8-11 | Arquitectura | SANTANDER_SPRING_BOOT_ONLY | extraído |
| SSB-STRUCT-001 | Variantes Web/NotWeb/Reactive | 1.x/1.5.2 | PDF-001 pp. 3-5; PDF-003 pp. 1-4 | Estructura | SANTANDER_SPRING_BOOT_ONLY | extraído |
| SSB-GOV-002 | Plataforma Java/Spring | 1.x | PDF-001 p. 11; PDF-002 pp. 1-3 | Gobierno | SANTANDER_SPRING_BOOT_ONLY | extraído |
| SSB-STRUCT-002 | Opciones de generación | 1.5.2/2.0.0 | PDF-003 pp. 4-22; PDF-008 pp. 4-22 | Estructura | SANTANDER_SPRING_BOOT_ONLY | extraído |
| SSB-STRUCT-003 | Layout del microservicio | 1.5.2/2.0.0 | PDF-003 pp. 23-33; PDF-008 pp. 23-33 | Estructura | SANTANDER_SPRING_BOOT_ONLY | extraído |
| SSB-STRUCT-004 | Arquetipo de librería | 1.5.2/2.0.0 | PDF-005/PDF-009 pp. 1-13 | Estructura | SANTANDER_SPRING_BOOT_ONLY | extraído |
| SSB-INT-001 | OpenAPI/Swagger | 1.5.2/2.0.0 | PDF-003/PDF-008 pp. 10-12, 34-39 | Integraciones | CONDITIONAL | extraído |
| SSB-INT-002 | Base de datos y conectores | 1.5.2/2.0.0 | PDF-003/PDF-008 pp. 19-22, 39-54 | Integraciones | CONDITIONAL | extraído |
| SSB-INT-003 | Generación Altair | no visible | PDF-006 pp. 1-4 | Integraciones | CONDITIONAL | extraído |
| SSB-OBS-001 | Logging y contexto | 1.x | PDF-001 pp. 6-10; PDF-007 pp. 32-53 | Observabilidad | SANTANDER_SPRING_BOOT_ONLY | extraído |
| SSB-SEC-001 | Seguridad y filtros | 1.x | PDF-001 pp. 4-10; PDF-007 pp. 56-72 | Seguridad | CONDITIONAL | extraído |
| SSB-DICT-001 | Propiedades de configuración | 1.x/current | PDF-007/PDF-010 pp. 1-73 | Diccionario | SANTANDER_SPRING_BOOT_ONLY | extraído |
| SSB-TEST-001 | Estrategia y cobertura de pruebas | 1.x | PDF-002 p. 7, pp. 34-38 | Testing | SANTANDER_SPRING_BOOT_ONLY | extraído |
| SSB-ARCH-003 | Reglas automáticas de arquitectura | no visible | PDF-011 pp. 1-14 | Arquitectura | SANTANDER_SPRING_BOOT_ONLY | extraído |

## Arsenal

| ID | Concepto | Versión | Fuente/páginas | Categoría | Aplicabilidad | Estado |
|---|---|---|---|---|---|---|
| ARS-GOV-001 | Generación mediante Gluon Portal | 3.19.1 | PDF-012/013/014 p. 1 | Gobierno | ARSENAL_ONLY | extraído |
| ARS-STRUCT-001 | Estructura de aplicación Arsenal | 3.19.1 | PDF-012 pp. 1-10 | Estructura | ARSENAL_ONLY | extraído |
| ARS-STRUCT-002 | Variante Message Driven | 3.19.1 | PDF-013 pp. 1-4 | Estructura | CONDITIONAL | extraído |
| ARS-STRUCT-003 | Arsenal Starter | 3.19.1 | PDF-014 pp. 1-4 | Estructura | ARSENAL_ONLY | extraído |
| ARS-INT-001 | Generador JPA | 3.19.1 | PDF-015 pp. 1-3 | Integraciones | CONDITIONAL | extraído |
| ARS-INT-002 | Generador OpenAPI | 3.19.1 | PDF-016 pp. 1-5 | Integraciones | CONDITIONAL | extraído |
| ARS-INT-003 | Contract First | current | PDF-017 pp. 1-14 | Integraciones | CONDITIONAL | extraído |
| ARS-INT-004 | WebClient | current | PDF-018 pp. 1-9 | Integraciones | CONDITIONAL | extraído |
| ARS-PAT-003 | Caché local Ehcache | current | PDF-019 pp. 1-3 | Patrones | CONDITIONAL | extraído |
| ARS-INT-005 | Kafka Binder y seguridad | current | PDF-020 pp. 1-9 | Integraciones | CONDITIONAL | extraído |
| ARS-PAT-001 | Lombok | current | PDF-021 pp. 1-3 | Patrones | ARSENAL_ONLY | extraído |
| ARS-PAT-002 | MapStruct | current | PDF-022 pp. 1-6 | Patrones | ARSENAL_ONLY | extraído |
| ARS-TEST-001 | Pruebas unitarias | current | PDF-023 pp. 1-6 | Testing | ARSENAL_ONLY | extraído |
| ARS-TEST-002 | Pruebas de integración | current | PDF-024 pp. 1-5 | Testing | ARSENAL_ONLY | extraído |
| ARS-TEST-003 | Pruebas arquitectónicas | current | PDF-025 pp. 1-7 | Testing | ARSENAL_ONLY | extraído |

## Relaciones transversales preliminares

| SSB | Arsenal | Relación | Clasificación | Estado |
|---|---|---|---|---|
| SSB-ARCH-001/002 | ARS-STRUCT-001, ARS-TEST-003 | Separación arquitectónica | UNCONFIRMED | pendiente de consolidación |
| SSB-GOV-002 | ARS-STRUCT-001 | Java 17/Spring Boot 3 | UNCONFIRMED | validar por versión |
| SSB-TEST-001 | ARS-TEST-001/002 | Estrategia de pruebas | UNCONFIRMED | políticas diferentes |
| SSB-ARCH-003 | ARS-TEST-003 | Validación arquitectónica | UNCONFIRMED | reglas diferentes |
| SSB-INT-001 | ARS-INT-002/ARS-INT-003 | OpenAPI | CONDITIONAL | implementaciones diferentes |

No existen todavía reglas `COM-*` aprobadas.

## Evidencia práctica de proyectos

| Fuente | Proyecto | Coincidencias documentales | Extensiones observadas | Estado |
|---|---|---|---|---|
| PRJ-ARS-001 | caso-arsenal-bs-anonimizado | ARS-STRUCT-001, ARS-INT-003/005, ARS-PAT-001/002, ARS-TEST-001/002/003 | PostgreSQL/Azure passwordless, Blob, Event Hub/Avro, SFTP, clientes generados y consultas nativas | evaluado; repositorio pendiente |
| PRJ-ARS-002 | caso-arsenal-bff-anonimizado | ARS-STRUCT-001, ARS-INT-002/003/005, ARS-PAT-001/002, ARS-TEST-001/003; DEC-003/004/005/006/013/014/015/017 | BFF WebFlux, Redis de sesión, Azure Blob, productor Kafka/Avro, clientes generados y evidencia parcial de pruebas | evaluación constitucional completada; evidencia secundaria transferida |

Las unidades `PRA-*` describen prácticas observadas o candidatas, `PROP-*` requieren aprobación antes de ser normativas y `GAP-*` permanecen abiertas. Ninguna de ellas reemplaza una unidad `ARS-*` respaldada por PDF.

## Salidas de curación — Fase 5

| Categoría | Documento | Unidades principales | Estado |
|---|---|---|---|
| Arquitectura | [Conocimiento curado §1](../knowledge/curated-knowledge.md#1-arquitectura) | SSB-ARCH-001/002/003; ARS-STRUCT-001; ARS-TEST-003 | curado |
| Estructura | [Conocimiento curado §2](../knowledge/curated-knowledge.md#2-estructura-del-proyecto) | SSB-STRUCT-001/002/003/004; ARS-STRUCT-001/002/003 | curado |
| Naming | [Conocimiento curado §3](../knowledge/curated-knowledge.md#3-naming) | SSB-ARCH-003; ARS-TEST-003 | curado parcial |
| Patrones | [Conocimiento curado §4](../knowledge/curated-knowledge.md#4-patrones) | SSB-PAT-001; ARS-PAT-001/002/003 | curado |
| Testing | [Conocimiento curado §5](../knowledge/curated-knowledge.md#5-testing) | SSB-TEST-001; ARS-TEST-001/002/003 | curado |
| Integraciones | [Conocimiento curado §6](../knowledge/curated-knowledge.md#6-integraciones) | SSB-INT-001/002/003; ARS-INT-001/002/003/004/005 | curado |
| Seguridad | [Conocimiento curado §7](../knowledge/curated-knowledge.md#7-seguridad) | SSB-SEC-001; ARS-INT-005 | evidencia limitada |
| Observabilidad | [Conocimiento curado §8](../knowledge/curated-knowledge.md#8-observabilidad) | SSB-OBS-001 | brecha Arsenal |

## Salida normativa — Fase 6

| Principio/sección | Evidencia o decisión principal | Estado |
|---|---|---|
| I. Trazabilidad | Gobierno, matriz, `DEC-007/008` | normativo 2.0.0 |
| II. Arquetipo y arquitectura | `SSB-ARCH-001/002/003`, `ARS-STRUCT-001`, `ARS-TEST-003`, `DEC-009` | normativo 2.0.0 |
| III. Contratos/codegen | `SSB-INT-001`, `ARS-INT-002/003`, `DEC-005/020` | normativo 2.0.0 |
| IV. Seguridad | `SSB-SEC-001`, `ARS-INT-005`, `DEC-004/009/015/020/021` | normativo 2.0.0 |
| V. Calidad/pruebas | `SSB-TEST-001`, `ARS-TEST-001/002/003`, `DEC-009/010/018` | normativo 2.0.0 |
| VI. Resiliencia/consistencia | `DEC-002/003/013/014` | normativo 2.0.0 |
| VII. Observabilidad/operación | `SSB-OBS-001`, `DEC-019/020` | normativo 2.0.0 |
| VIII. Simplicidad/capacidades | `DEC-008/009`, biblioteca no normativa | normativo 2.0.0 |
| Perfil SSB | `SSB-ARCH-*`, `SSB-STRUCT-*`, `SSB-PAT-001` | normativo 2.0.0 |
| Perfil Arsenal | `ARS-STRUCT-*`, `ARS-INT-*`, `ARS-PAT-*`, `ARS-TEST-*`, `DEC-004/021` | normativo 2.0.0 |
| Reglas por capacidad | `DEC-002/003/005/011/012/013/014/015/016/018/019/020/021` | normativo 2.0.0 |
| Diccionario | [Conocimiento curado §9](../knowledge/curated-knowledge.md#9-diccionario) | Gobierno y vocabulario | curado |
| Ejemplos | [Conocimiento curado §10](../knowledge/curated-knowledge.md#10-ejemplos) | SSB, Arsenal y proyectos `PRJ-ARS-*` | no normativo |

La curación no crea por sí misma reglas `COM-*`; estas requieren evidencia equivalente o decisión explícita durante la constitución.
