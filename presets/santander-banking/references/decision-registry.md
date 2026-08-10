# Registro portable de decisiones bancarias

Este registro explica las referencias `DEC-*` utilizadas por la Constitución. La regla normativa
aplicable está expresada en la propia Constitución; este documento conserva su procedencia y
alcance para auditoría.

| ID | Decisión | Alcance |
|---|---|---|
| DEC-001 | Cobertura mínima original de 85% y objetivo cercano a 100%; superada por DEC-018. | Ambos perfiles |
| DEC-002 | Todo consumidor de mensajería define retries, backoff, DLQ, idempotencia y mensajes no procesables. | Mensajería |
| DEC-003 | Todo cliente HTTP externo define timeouts, retry seguro/idempotente y circuit breaker según criticidad. | HTTP |
| DEC-004 | Arsenal delega autenticación y autorización en plataforma/starter salvo necesidad contractual; un BFF puede requerir JWT y Redis. | Arsenal y seguridad |
| DEC-005 | OpenAPI/Avro se versiona; el código se genera en build, no se edita y el pipeline valida drift. | Contratos y codegen |
| DEC-006 | Baseline original de observabilidad completa; superada por DEC-019. | Ambos perfiles |
| DEC-007 | No existen excepciones locales a la Constitución; una incompatibilidad exige enmienda previa. | Gobierno |
| DEC-008 | Las reglas se clasifican como `MUST`, `SHOULD` y `MAY`. | Gobierno |
| DEC-009 | Código limpio, seguro, testeable y alineado al perfil; patrones y anotaciones solo con propósito. | Ambos perfiles |
| DEC-010 | Evitar validaciones de negocio dispersas con `null`; validar límites e invariantes explícitamente. | Ambos perfiles |
| DEC-011 | Hikari se parametriza por ambiente y métricas, sin tamaño universal. | Persistencia |
| DEC-012 | SFTP de producción valida host keys mediante `known_hosts`; se prohíbe `allowUnknownKeys(true)`. | SFTP y seguridad |
| DEC-013 | Mensajería usa hasta 3 retries de transporte; procesamiento permite hasta 5 entregas antes de DLQ e idempotencia por al menos 30 días o la ventana mayor de replay. | Kafka, Service Bus y MQ |
| DEC-014 | HTTP interactivo usa baseline 2 s de conexión, 5 s de respuesta, 10 s total, hasta 2 retries transitorios seguros y circuit breaker definido. | HTTP externo |
| DEC-015 | JWT valida algoritmo, firma, issuer, audience, `exp` y `nbf`; Redis no guarda el token en claro y falla cerrado para sesión/revocación obligatoria. | BFF, JWT y Redis |
| DEC-016 | Hikari inicia con `maximumPoolSize=10`, sin `minimumIdle`, `connectionTimeout=3s`, `validationTimeout=1s` y límites globales de conexiones/lifetime. | JDBC/JPA |
| DEC-017 | Baseline SDLC original; responsabilidades reasignadas por DEC-020. | Ambos perfiles |
| DEC-018 | Cobertura oficial mínima de 90% en Sonar corporativo y objetivo 100% cuando sea razonable. | Ambos perfiles |
| DEC-019 | Logs estructurados y sanitizados a consola son obligatorios; observabilidad avanzada se consulta al cliente. | Ambos perfiles |
| DEC-020 | La plataforma ejecuta Sonar, Fortify, SAST/SCA, secret scanning, SBOM y gates; el equipo mantiene el proyecto analizable y corrige hallazgos. | Ambos perfiles |
| DEC-021 | Todo JWT se valida completamente antes del negocio; Specification/Plan identifica al responsable y extraer `jti` no autentica. | Seguridad y BFF |

## Reglas de lectura

- Una decisión superada conserva valor histórico, pero no prevalece sobre su reemplazo.
- La decisión no activa por sí sola una capacidad opcional; la activación requiere evidencia del
  requerimiento o del proyecto.
- `DEC-012` respalda exclusivamente el control de host keys SFTP. No respalda por sí sola las reglas
  de malware, Blob Storage, checksums o procesamiento de archivos.

