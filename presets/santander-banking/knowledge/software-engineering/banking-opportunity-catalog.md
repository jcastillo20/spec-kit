# Catálogo opcional de oportunidades bancarias

**Madurez:** IMPLEMENTABLE como inventario de activación; cada capacidad remite a su ficha técnica y se verifica antes de implementarse.

## Cómo usarlo

Este inventario amplía las opciones disponibles. Ningún elemento se aplica automáticamente. Se activa por solicitud del usuario o por una necesidad detectada y aceptada. Cada activación debe consultar el módulo técnico correspondiente y producir diseño, seguridad, pruebas y operación.

## Canales y experiencia

- BFF por canal web/móvil, API gateway y composición controlada.
- Autenticación OIDC/OAuth2, JWT, MFA y step-up authentication.
- Sesión/revocación en Redis cuando el contrato lo exige.
- Notificaciones push, SMS, correo y bandeja segura con preferencias/consentimiento.
- Accesibilidad, internacionalización, moneda, zona horaria y fecha de negocio.
- Rate limiting, anti-bot, device binding y gestión de riesgo de canal.

## Clientes, identidad y cumplimiento

- Onboarding, KYC/KYB, AML, screening, PEP/sanciones y beneficiario final.
- Gestión de documentos en Blob, OCR, clasificación y firma electrónica.
- Consentimiento, privacidad, minimización, retención y derecho aplicable.
- Customer 360/MDM, deduplicación, golden record y calidad de datos.
- Auditoría, segregación de funciones y four-eyes approval.

## Cuentas, pagos y transacciones

- Cuentas, saldos disponibles/contables, holds y movimientos.
- Transferencias internas/externas, pagos, débitos, reversos y devoluciones.
- Idempotencia, ledger de doble entrada, límites y comisiones.
- Conciliación intradía/fin de día, settlement, clearing y excepciones.
- ISO 20022, SWIFT, archivos de compensación y adaptadores anti-corrupción.
- FX, tasas, redondeo, fechas valor, calendarios y feriados.
- Orquestación Saga, Outbox/Inbox y compensaciones.

## Tarjetas y fraude

- Tokenización, autorización, clearing, chargebacks y disputas.
- Controles PCI, enmascaramiento de PAN y prohibición de retención indebida de CVV.
- Reglas/score de fraude en tiempo real, velocity checks y listas.
- Event streaming con Kafka/Event Hubs para señales y analítica.
- Case management, evidencia, explicabilidad y revisión humana.

## Crédito y riesgo

- Originación, evaluación, scoring, límites y pricing.
- Workflow de aprobación, documentos y verificaciones.
- Desembolso, cronograma, intereses, mora, cobranza y reestructuración.
- Model risk management, versionado de modelos, bias/drift y explicabilidad.
- Stress testing, exposición, garantías y reservas.

## Datos y persistencia

- PostgreSQL/Azure SQL, JPA, migraciones, índices, locking y Hikari.
- Cosmos/document DB para modelos con partición apropiada.
- Redis/Azure Managed Redis para caché, rate limits o sesiones no autoritativas.
- Blob Storage para documentos/lotes; Data Lake para analítica gobernada.
- CDC, outbox, data lineage, catálogo, calidad y enmascaramiento.
- Backup, point-in-time restore, HA zonal y DR regional.

## Integración y legado

- REST/OpenAPI, SOAP cuando el legado lo exige y gRPC interno cuando esté aprobado.
- Kafka, Event Hubs, Service Bus queues/topics y Event Grid.
- IBM MQ/JMS, AS400/mainframe, request/reply y formatos fixed-width/copybook.
- SFTP/PGP, archivos batch, checksum, trailer y reproceso.
- API Management, Logic Apps, Functions y conectividad híbrida.
- Webhooks con firma, replay protection y delivery status.

## Azure y plataforma

- Entra ID, Managed Identity, Key Vault y App Configuration.
- AKS, App Service, Container Apps, Functions y Batch.
- Private Link, VNet, DNS, firewall, WAF y DDoS protection.
- APIM, Service Bus, Event Grid, Event Hubs y Storage.
- Azure Monitor, Application Insights, Log Analytics y alertas.
- Policy, IaC, Defender, cost governance y landing zones.

## Arquitectura y desarrollo

- Hexagonal SSB; estructura Arsenal por versión.
- DDD, bounded contexts, aggregates, value objects y domain events.
- Strategy, Factory, Adapter, Facade, Decorator, State, Chain y Mapper.
- Microservicios, modular monolith cuando convenga, CQRS, Saga y Strangler.
- Java/Spring, Bean Validation, transacciones, reactive y concurrencia.
- Clean code, SOLID, DRY/KISS/YAGNI y secure coding.

## Calidad, seguridad y operación

- Unit, integration, contract, architecture, mutation, performance y security tests.
- SAST, SCA, DAST, secret scanning, SBOM y provenance.
- Logs estructurados, métricas, trazas, correlation ID y auditoría.
- Timeout, retry, backoff, circuit breaker, bulkhead, DLQ e idempotencia.
- SLO/SLI, capacity, chaos/fault injection, backup/restore y runbooks.
- CI/CD, despliegue progresivo, feature flags y rollback.

## Capacidades futuras que deben poder añadirse

- Open Banking y consentimiento/API de terceros.
- Pagos instantáneos y procesamiento 24x7.
- Confidential computing, HSM y gestión avanzada de claves.
- IA/ML para fraude, atención o documentos con gobierno y supervisión.
- Streaming analytics, lakehouse y detección de anomalías.
- Blockchain/DLT únicamente con un caso regulatorio y operativo demostrado.
- Nuevos rails, normas, proveedores y componentes cloud conforme evolucionen.

## Plantilla de activación

```yaml
capability:
  requested_or_detected: "service-bus | redis | blob | strategy | ..."
  business_problem: ""
  archetype: "santander-spring-boot | arsenal"
  evidence: "prompt | dependency | configuration | code | decision"
  guarantees_required:
    consistency: ""
    delivery: ""
    ordering: ""
    latency: ""
    availability: ""
  security_and_data: ""
  selected_option: ""
  rejected_alternatives: []
  implementation_plan: ""
  tests_and_operations: ""
```
