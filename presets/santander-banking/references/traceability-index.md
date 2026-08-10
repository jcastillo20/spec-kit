# Índice portable de trazabilidad

## Convenciones de identificadores

| Prefijo | Significado | Autoridad |
|---|---|---|
| `DEC-*` | Decisión normativa aprobada | Registro de decisiones |
| `SSB-*` | Evidencia de Santander Spring Boot | Documentación oficial del framework/arquetipo |
| `ARS-*` | Evidencia de Arsenal | Documentación oficial del arquetipo |
| `PRJ-ARS-*` | Evaluación de un proyecto Arsenal observado | Evidencia de proyecto, no norma por sí sola |

## Categorías

| Código | Categoría |
|---|---|
| `ARCH` | Arquitectura y límites |
| `STRUCT` | Estructura de proyecto y variantes |
| `INT` | Integraciones, contratos y capacidades |
| `PAT` | Patrones y mecanismos del arquetipo |
| `TEST` | Estrategia y herramientas de pruebas |
| `SEC` | Seguridad |
| `OBS` | Observabilidad |
| `GOV` | Gobierno y generación del proyecto |

## Unidades Santander Spring Boot citadas

| ID o familia | Evidencia resumida |
|---|---|
| `SSB-ARCH-001/002/003` | Capas hexagonales, puertos/adapters y validación de límites arquitectónicos. |
| `SSB-STRUCT-001/002/003/004` | Variantes y estructuras Web, NotWeb, Reactive, librería y Altair según versión. |
| `SSB-INT-001` | Contract First y generación de código contractual. |
| `SSB-PAT-001` | Starters y autoconfiguración del perfil. |
| `SSB-SEC-001` | Autenticación, autorización, filtros y propiedades condicionadas. |
| `SSB-TEST-001` | Estrategia de pruebas del perfil Santander Spring Boot. |
| `SSB-OBS-001` | Capacidades observadas de observabilidad del perfil. |

## Unidades Arsenal citadas

| ID o familia | Evidencia resumida |
|---|---|
| `ARS-STRUCT-001/002/003` | Estructura Application, Message Driven y Starter. |
| `ARS-INT-001/002/003/004/005` | Integraciones Arsenal, Contract First, codegen y mecanismos de seguridad soportados. |
| `ARS-PAT-001/002/003` | Patrones, componentes y mappers provistos por Arsenal. |
| `ARS-TEST-001/002/003` | JUnit/Mockito, integración y validación arquitectónica con ArchUnit. |

## Evidencia de proyectos

`PRJ-ARS-002` identifica la evaluación del proyecto `per-newobw-arsbkfloorplan`. Su evidencia se
utilizó para corregir la interpretación del flujo JWT/Redis: el responsable confirmó validación
previa del token y `JwtServiceImpl` solo extrae `jti`. Esta observación no sustituye la obligación
normativa de validación completa definida por DEC-021.

## Regla de autoridad

Una práctica observada en un proyecto no se convierte en norma. Para aplicar una regla técnica se
debe identificar el principio constitucional, el perfil o la capacidad activa correspondiente. Si
la fuente detallada no forma parte del proyecto consumidor, este índice permite interpretar el
alcance, pero una auditoría documental completa debe consultar el repositorio de gobierno
controlado por la organización.

