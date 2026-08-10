# Componentes Azure y criterios de aplicación

**Madurez:** IMPLEMENTABLE; verificar SDK, servicio y lifecycle antes de implementar.

## Identidad, secretos y red

- Microsoft Entra ID: identidad y autorización; validar tenant, issuer, audience, scopes/roles y expiración.
- Managed Identity: preferida para que workloads accedan a recursos Azure sin secretos almacenados.
- Key Vault: secretos, certificados y claves; aplicar RBAC, rotación, private endpoint, auditoría y caché segura de corta duración.
- Private Link/VNet: acceso privado a PaaS; considerar DNS, rutas, firewall y resolución entre ambientes.
- Azure App Configuration: configuración y feature flags; no sustituye Key Vault para secretos.

## Cómputo

| Servicio | Útil para | Límites/decisión |
|---|---|---|
| AKS | microservicios con control Kubernetes | alta carga operativa; requiere plataforma madura |
| App Service | APIs/web administradas | menos control de orquestación; revisar red y escalado |
| Container Apps | contenedores/event-driven con gestión reducida | validar networking, límites y modelo operativo |
| Functions | triggers, procesamiento corto y event-driven | cold start, tiempo, idempotencia y límites |
| Batch/Data Factory | procesamiento masivo/orquestación de datos | no usar para transacciones online síncronas |

## Integración

- API Management: gateway, autenticación, policies, rate limiting, transformación y productos API. No alojar lógica de negocio compleja en policies.
- Service Bus: comandos/colas/topics empresariales con DLQ, sesiones y transacciones del broker.
- Event Grid: notificaciones y routing reactivo de eventos discretos.
- Event Hubs: ingestión/streaming de alto volumen, consumers y replay por retención.
- Logic Apps: integración/orquestación low-code; controlar secretos, conectores, versionado y soporte operativo.
- Azure Relay: conectividad híbrida puntual cuando no puede exponerse un endpoint directo.

## Datos y almacenamiento

- Azure SQL: motor relacional administrado compatible con necesidades SQL Server.
- PostgreSQL Flexible Server: relacional PostgreSQL, HA/backup/restore y conexión pool.
- Cosmos DB: documentos/clave-valor distribuido; partition key, consistencia y RU son decisiones centrales.
- Azure Managed Redis: caché de baja latencia; nunca fuente única de una transacción bancaria.
- Blob Storage: objetos/archivos; RBAC, lifecycle, malware, checksum y eventos.
- Data Lake: analítica/retención de datos; clasificación, catálogo, linaje y acceso mínimo.

## Seguridad y operación

- Defender for Cloud y escaneos complementan, no reemplazan secure coding.
- Azure Monitor, Application Insights y Log Analytics reciben telemetría con retención y acceso gobernados.
- Azure Policy controla configuración de recursos; IaC (Bicep/Terraform aprobado) hace cambios reproducibles.
- Availability Zones, paired regions/estrategia regional, backups y geo-replicación se seleccionan desde RTO/RPO.
- Cost Management/budgets: observar RU, egress, logs, retention, throughput units, partitions y recursos ociosos.

## Selección entre servicios de eventos

```text
Comando durable / trabajo dirigido       → Service Bus queue
Publicación empresarial a suscriptores   → Service Bus topic
Cambio de recurso / routing reactivo      → Event Grid
Telemetría o stream con replay            → Event Hubs / Kafka
Archivo grande                            → Blob + evento/mensaje de referencia
```

## Implementación Java/Spring

Preferir Azure SDK moderno, `DefaultAzureCredential` para desarrollo/managed identity, clientes singleton/thread-safe cuando lo documente el SDK, timeouts/retries explícitos y encapsulación en adaptadores. Evitar account keys, connection strings en repositorio y SDKs filtrados al dominio.

## Checklist de producción

- [ ] Identidad administrada y RBAC mínimo.
- [ ] Acceso privado/DNS/firewall definidos.
- [ ] Cifrado, claves y rotación.
- [ ] Límites, cuotas, tier y región documentados.
- [ ] HA, RTO/RPO, backup/restore/failover probados.
- [ ] Logs, métricas, trazas, alertas y runbook.
- [ ] SDK vigente y lifecycle del servicio verificado.
- [ ] Coste y escalado modelados.
