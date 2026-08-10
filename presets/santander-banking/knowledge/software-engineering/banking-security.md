# Seguridad para desarrollo bancario

**Madurez:** IMPLEMENTABLE; complementar con políticas corporativas/regulatorias vigentes.

## Modelo de riesgo

La seguridad depende del dato, operación, actor, canal y consecuencia. Clasificar PII, datos financieros, credenciales, secretos, documentos, biometría y evidencia auditable. Aplicar defensa en profundidad y mínimo privilegio.

## Autenticación y autorización

- OAuth 2.0/OIDC para identidad federada; JWT debe validar firma, algoritmo permitido, issuer, audience, expiry/not-before y scopes/roles.
- Baseline `DEC-015`: allowlist explícita de algoritmos, rechazo de `none`/algoritmos inesperados, `exp` y `nbf` obligatorios, máximo 60 s de clock skew y claves obtenidas de una fuente confiable con rotación. Validar tipos de token separados para impedir sustitución entre contextos.
- Autorización se valida en servidor y por operación/recurso, no solo por endpoint o UI.
- mTLS es candidato para integraciones de alta confianza B2B/core.
- BFF puede resolver JWT/Redis según contrato aprobado. Specification/Plan identifica si la validación completa ocurre en BFF, starter o plataforma; Redis y la extracción de `jti` no sustituyen validación criptográfica.
- Redis almacena `jti`/hash y metadata mínima, nunca el token en claro; TTL limitado por la vigencia del JWT y fail-closed cuando representa revocación obligatoria.
- Service-to-service usa managed identity/workload identity o credenciales rotables, no secretos embebidos.

## Datos sensibles

- Minimización: no recopilar ni propagar lo que no se necesita.
- Cifrado en tránsito y reposo; evaluar claves administradas por cliente cuando la política lo exija.
- Tokenización para identificadores de alto riesgo; PAN/CVV requieren controles específicos y CVV no debe conservarse indebidamente.
- Enmascarar logs, trazas, errores, métricas y DLQ.
- Retención y borrado siguen propósito, regulación y legal hold.

## API y aplicación

- Validación declarativa y límites de tamaño/formato.
- Protección contra injection, broken object-level authorization, mass assignment y SSRF.
- Rate limiting, anti-automation y detección de abuso según canal.
- CORS/CSRF/cookies seguras cuando corresponda al tipo de cliente.
- Errores no revelan stack, SQL, secretos o existencia de recursos sensibles.
- Deserialización segura y allowlist de tipos/campos.

## Transacciones bancarias

- Idempotency key y nonce/replay protection donde corresponda.
- Límites por cliente/cuenta/canal, segregación de funciones y doble control para operaciones administrativas.
- Evidencia auditable inmutable: quién, qué, cuándo, origen, decisión y resultado; sin almacenar secretos.
- Step-up authentication o firma transaccional para riesgo elevado según política.
- Controles de fraude no se mezclan silenciosamente con reglas de negocio; registrar decisión y explicación permitida.

## Secretos y supply chain

- Key Vault/secret manager, rotación, expiración, ownership y revocación.
- Sonar, Fortify, SAST/SCA, secret scanning, SBOM, firmas/provenance y gates son responsabilidad de plataforma corporativa; el equipo mantiene el proyecto analizable y corrige hallazgos.
- Imágenes mínimas, usuario no root, filesystem read-only cuando sea viable y parcheo definido.
- Código generado también se escanea, pero se corrige en especificación/generador.

## Archivos, SFTP y Blob

Validar host keys, extensiones y MIME real, tamaño, checksum, firma, malware, path traversal y zip bombs. Procesar en zona de cuarentena. Usar permisos mínimos y enlaces temporales de alcance/TTL reducido solo cuando sean necesarios.

## Verificación

OWASP ASVS sirve como base de requisitos verificables; OWASP API Security orienta riesgos de API. Complementar con políticas bancarias, threat modeling, pruebas de autorización, pentest, DAST y revisión manual. Ningún escáner demuestra por sí solo seguridad.

## Respuesta a incidentes

Definir detección, preservación de evidencia, revocación, aislamiento, comunicación y recuperación. Los logs de auditoría necesitan acceso restringido, integridad y retención. Probar playbooks para credenciales filtradas, fraude, mensajes manipulados y exfiltración.
