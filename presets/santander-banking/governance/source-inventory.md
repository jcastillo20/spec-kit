# Inventario de fuentes

**Lotes:** 001 y 002
**Fecha de inventario y extracción:** 2026-07-14
**Secuencia declarada:** `1.pdf` a `25.pdf`
**Cobertura:** 501 páginas; 25 archivos; 25 archivos inventariados.

## Estados permitidos

`recibido`, `inventariado`, `extrayendo`, `extraído`, `validado`, `consolidado`, `requiere revisión`, `descartado`.

## Santander Spring Boot

**Familia documental:** Arquetipo y framework Santander Spring Boot
**Ubicación:** `sources/pdf/Santander-Spring-Boot/`
**Lote:** 001
**Secuencia:** `1.pdf` a `11.pdf`
**Cobertura:** 413 páginas; 11 archivos.

### Documentos

| ID | Archivo | Título identificado | Versión o ámbito | Páginas | Categoría principal | Categorías relacionadas | Legibilidad | Estado |
|---|---|---|---|---:|---|---|---|---|
| PDF-001 | `1.pdf` | About Santander Spring Boot Microservices | 1.5.2 / rama 1.x | 11 | Arquitectura | Gobierno, integraciones, seguridad, observabilidad | Alta | consolidado |
| PDF-002 | `2.pdf` | Getting started - Santander Spring Boot Microservices Reference Guide | 1.5.2 / rama 1.x | 38 | Gobierno y prácticas operativas | Arquitectura, estructura, naming, patrones, testing, integraciones | Alta | consolidado |
| PDF-003 | `3.pdf` | Santander Spring Boot Microservice Archetype | 1.5.2 | 58 | Estructura del proyecto | Arquitectura, patrones, testing, integraciones, seguridad, observabilidad, ejemplos | Alta | consolidado |
| PDF-004 | `4.pdf` | Santander Spring Boot Microservice Archetype | 1.5.2 | 58 | Estructura del proyecto | Arquitectura, patrones, testing, integraciones, seguridad, observabilidad, ejemplos | Alta | consolidado |
| PDF-005 | `5.pdf` | Santander Spring Boot Library Archetype | 1.5.2 | 13 | Estructura del proyecto | Arquitectura, dependencias, ejemplos | Alta | consolidado |
| PDF-006 | `6.pdf` | Santander Spring Boot Altair Maven Plugin | Sin versión visible | 4 | Integraciones | Arquitectura, generación de código, estructura, testing | Alta | consolidado |
| PDF-007 | `7.pdf` | Configuration properties | Rama 1.x | 73 | Integraciones | Configuración, seguridad, observabilidad, diccionario | Media | consolidado |
| PDF-008 | `8.pdf` | Santander Spring Boot Microservice Archetype | 2.0.0 / current | 58 | Estructura del proyecto | Arquitectura, patrones, testing, integraciones, seguridad, observabilidad, ejemplos | Alta | consolidado |
| PDF-009 | `9.pdf` | Santander Spring Boot Library Archetype | 2.0.0 / current | 13 | Estructura del proyecto | Arquitectura, dependencias, ejemplos | Alta | consolidado |
| PDF-010 | `10.pdf` | Configuration properties | Current | 73 | Integraciones | Configuración, seguridad, observabilidad, diccionario | Media | consolidado |
| PDF-011 | `11.pdf` | Code Analysis Rules Documentation | Sin versión visible | 14 | Arquitectura | Estructura, seguridad, observabilidad, calidad | Alta | consolidado |

### Integridad y relaciones de la secuencia

- Los once archivos existen, se abren correctamente y contienen texto extraíble; no se requiere OCR para iniciar el procesamiento.
- La numeración de archivos está completa y no presenta saltos.
- `PDF-003` y `PDF-004` tienen texto idéntico página por página y el mismo hash del texto extraído. Se confirman como **duplicados semánticos**; se conservan ambos originales porque sus hashes binarios son diferentes.
- `PDF-008` es la versión 2.0.0 relacionada con `PDF-003` y `PDF-004` (versión 1.5.2).
- `PDF-009` es la versión 2.0.0 relacionada con `PDF-005` (versión 1.5.2).
- `PDF-010` corresponde al ámbito `current` y está relacionado con `PDF-007`, que pertenece a la rama 1.x.
- Las versiones posteriores no reemplazan automáticamente a las anteriores; sus diferencias se analizarán durante la extracción y consolidación.

### Huellas SHA-256

| ID | SHA-256 |
|---|---|
| PDF-001 | `3576A646A14D2F67D5B14CA9D48FE12D670203336C975AEC3E8FFBD62183397A` |
| PDF-002 | `8C88B8162CB545CB423431737F3E39DAA1E1209DDD1101E592F1BAC42D1427B7` |
| PDF-003 | `544033676C887EC4F7488F0054EE43F331B78C0EAC631C3A63AD66CBD110FFFB` |
| PDF-004 | `4DF900308EE7645A0AA4C99792FA6C5BFF131241C79C05A13788ED0CE85C4461` |
| PDF-005 | `B7068474768934FF6D040F6935BD9C591C74F276AAF98DD79767AFF260FC32C4` |
| PDF-006 | `0BA99FB235A025F9B967440A6111720376E6BC7DF50B844F108D91B9DAF0B99D` |
| PDF-007 | `6C50DC3D9115E6F575DB6F9FA9C530E26076F57861D9869DCB4D8138BFF23D39` |
| PDF-008 | `C7B53056AF47AB3A51764017242043190B5061E421CC429A34143A8A6757E01E` |
| PDF-009 | `E0657EDC1937897F8C19EA04AA2698B68CF900988FAB54D0D3E8DCBAA7CA39BA` |
| PDF-010 | `0B5981551B3123219D146D2C3D21E89D219A1C65908D91C4FB1439C37B9D1933` |
| PDF-011 | `46E8A4E0EAE8496C91EB3F81659F6D0F4E86397D002A6698330A40D3650EB732` |

## Arsenal

**Familia documental:** Arquetipo y framework Arsenal Backend
**Ubicación:** `sources/pdf/Arsenal/`
**Lote:** 002
**Secuencia:** `12.pdf` a `25.pdf`
**Versión predominante:** 3.19.1
**Cobertura:** 88 páginas; 14 archivos.

### Documentos

| ID | Archivo | Título identificado | Versión o ámbito | Páginas | Categoría principal | Categorías relacionadas | Legibilidad | Estado |
|---|---|---|---|---:|---|---|---|---|
| PDF-012 | `12.pdf` | QuickStart Arsenal | 3.19.1 / current | 10 | Estructura del proyecto | Arquitectura, generación, persistencia, API, testing | Alta | consolidado |
| PDF-013 | `13.pdf` | Quickstart - Arsenal Message Driven | 3.19.1 / current | 4 | Estructura del proyecto | Mensajería, Kafka, configuración, ejemplos | Alta | consolidado |
| PDF-014 | `14.pdf` | QuickStart Arsenal Starter | 3.19.1 / current | 4 | Estructura del proyecto | Patrones, autoconfiguración, dependencias, ejemplos | Alta | consolidado |
| PDF-015 | `15.pdf` | Arsenal JPA Code Generator Maven Plugin | 3.19.1 / current | 3 | Integraciones | Persistencia, generación de código, estructura | Alta | consolidado |
| PDF-016 | `16.pdf` | OpenAPI Generator for the arsenal-backend library | 3.19.1 / current | 5 | Integraciones | OpenAPI, generación de código, estructura, mappers | Alta | consolidado |
| PDF-017 | `17.pdf` | Using Open API Contract First | Current | 14 | Integraciones | OpenAPI, Contract First, estructura, ejemplos | Alta | consolidado |
| PDF-018 | `18.pdf` | Consuming REST APIs | Current | 9 | Integraciones | WebClient, programación reactiva, testing | Alta | consolidado |
| PDF-019 | `19.pdf` | Use Local Cache | Current | 3 | Patrones | Ehcache, configuración, integraciones | Alta | consolidado |
| PDF-020 | `20.pdf` | Using Kafka Binder | Current | 9 | Integraciones | Kafka, mensajería, seguridad, configuración | Alta | consolidado |
| PDF-021 | `21.pdf` | Using Lombok | Current | 3 | Patrones | Naming, productividad, testing | Alta | consolidado |
| PDF-022 | `22.pdf` | Using MapStruct | Current | 6 | Patrones | Mappers, modelos, estructura, ejemplos | Alta | consolidado |
| PDF-023 | `23.pdf` | Unit Tests | Current | 6 | Testing | JUnit 5, Mockito, cobertura, JaCoCo | Alta | consolidado |
| PDF-024 | `24.pdf` | Integration Tests | Current | 5 | Testing | Spring Boot Test, base de datos, configuración | Alta | consolidado |
| PDF-025 | `25.pdf` | Architectural Tests | Current | 7 | Testing | Arquitectura, ArchUnit, naming, estructura | Alta | consolidado |

### Integridad y relaciones de la secuencia

- Los catorce archivos existen, se abren correctamente y contienen texto extraíble; no requieren OCR para iniciar el procesamiento.
- La numeración `12` a `25` está completa y no presenta saltos.
- `PDF-012`, `PDF-013` y `PDF-014` presentan variantes del arquetipo: aplicación backend, aplicación Message Driven y Starter.
- `PDF-015` y `PDF-016` documentan generadores de código JPA y OpenAPI.
- `PDF-016` y `PDF-017` deben analizarse juntos por su relación con generación OpenAPI y Contract First.
- `PDF-023`, `PDF-024` y `PDF-025` conforman el bloque de pruebas unitarias, de integración y arquitectónicas.
- No se detectaron duplicados evidentes en títulos, paginación o contenido textual dentro de esta secuencia.

### Huellas SHA-256

| ID | SHA-256 |
|---|---|
| PDF-012 | `0E229F1C215973570C31D3DB22B103E7AEF6BF3F7271C8A459A85894D359ED12` |
| PDF-013 | `CE1B105B90CB50357D150BC6CF2E9E53677BAAE1EC75AC3CB3E9CC132D0F4D1E` |
| PDF-014 | `BFBA0866F86D04943D7FD49EEF63A41F45D991500EBF2DF6A2B5DF080F813A63` |
| PDF-015 | `52210774F21E020B6B3AB6C3D77925C44B05DB0FB67E5B4757AC28A54581B567` |
| PDF-016 | `AC53933E6333EAEADE2CAE82F7A4970B712EA2CEDC38430450471F2CBC554588` |
| PDF-017 | `40D5882FB657247D0EDEF50636EAFE67564A6DB9C1B4E6D60F220C388D190402` |
| PDF-018 | `46C02C704F2A4443EB4CAE7D9D6A445F36F08ACB51FB329A0EC85F8F8D7E061E` |
| PDF-019 | `880C6ADA6B568C7F6DCCF4F268DCBEC65E1759828F052A8EEF5A3C103C53E62A` |
| PDF-020 | `5BD7BAE5435E1A135879D6347BB32F529300F0D906FB335E7732B1F27D4CE562` |
| PDF-021 | `045C2F80E3A6DB9C719A317DF281D8258A8E03C017E37875A1949EAB0750EE6E` |
| PDF-022 | `92E4436977B76C69F98F0CB84D55577741DBCBB39A0F394A3617171E288C2FEB` |
| PDF-023 | `CF272461D9C95150DFF2C76215CCCCD2EDC2EB7329F48B5A5B22D442C3BDD35E` |
| PDF-024 | `E67E1878495B0BE1EF961C6FB5519A0D3F5B5719BE66360C9BB9CC584C390AA1` |
| PDF-025 | `C8C97E128664909FB93FCCA4118DF3CD4F52492551688E1F18FE0180D7FEF5DC` |

## Evidencia secundaria de proyectos

Estas fuentes complementan los PDF oficiales, pero no tienen su misma autoridad. Los informes transferidos conservan referencias `ruta:línea` al repositorio aislado y deben verificarse directamente para una certificación productiva.

| ID | Proyecto | Archivo preservado | SHA-256 preservado | Fecha declarada | Estado |
|---|---|---|---|---|---|
| `PRJ-ARS-001` | `caso-arsenal-bs-anonimizado` | `executive-summary.txt` | `215616464E5DF35E6013C5427AFB0125981D445C99CB56B70C570223D326B6F7` | 2026-07-16 | Evaluado; repositorio pendiente |
| `PRJ-ARS-002` | `caso-arsenal-bff-anonimizado` | `dossier-audit.md` | `B7708CED3C1C20E9C2EA49F69CB453F0A5F82EBB2B17082088D56AB70E158801` | 2026-07-20 | Evaluado constitucionalmente |
| `PRJ-ARS-002` | `caso-arsenal-bff-anonimizado` | `supplemental-audit.md` | `D0548D756222012AF1510D25C69B8537A8D9D4EE9714535E6EF3C76C5A0A2706` | 2026-07-20 | Evaluado constitucionalmente |
