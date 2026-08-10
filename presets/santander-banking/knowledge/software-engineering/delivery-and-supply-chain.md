# Entrega, DevSecOps y supply chain

**Madurez:** IMPLEMENTABLE.

## Finalidad

Convertir fuente en artefacto desplegado de forma reproducible, segura, auditable y recuperable.

## Pipeline

La plataforma corporativa ejecuta pipeline, Sonar, Fortify, SAST/SCA, secret scan, SBOM y promoción. El equipo entrega build reproducible, pruebas y configuración analizables, no desactiva gates y corrige los hallazgos recibidos. No se exige recrear localmente la infraestructura corporativa.

## Baseline documental SDLC (`DEC-020`)

Todo proyecto mantiene README/operación local, build reproducible, configuración y variables documentadas, contratos versionados y pruebas. Cuando Spec Kit esté inicializado también mantiene `spec.md`, `plan.md`, `tasks.md` y artefactos derivados. Pipeline/gates, Sonar, Fortify, SBOM/SCA y secret scan son evidencia corporativa externa. ADR se exige para decisiones arquitectónicas materiales; runbook y telemetría se incluyen cuando el cliente/contrato los active.

## Dependencias y artefactos

Usar BOM/starter aprobado, versiones fijadas, repositorios confiables, dependency convergence y actualización incremental. La plataforma genera SBOM y provenance/firma cuando corresponda; el equipo atiende resultados. No usar SDK retirado ni imagen base sin mantenimiento.

## Codegen y migraciones

OpenAPI/Avro se versionan, código se genera en build y no se edita. El proyecto permite comparar generación reproduciblemente y el pipeline corporativo detecta drift. Migraciones DB son backward-compatible para despliegues rolling: expand → migrar → contract. Probar upgrade y rollback permitido; rollback de esquema no siempre es seguro.

## Despliegue

Rolling, blue/green o canary se eligen por riesgo. Readiness, graceful shutdown y connection draining. Feature flags tienen owner, expiración, métricas y retirada. Configuración separada, secretos desde vault e infraestructura como código.

## Seguridad y segregación

Mínimo privilegio del pipeline, approvals/segregación según política, secretos efímeros/identidad federada, logs sin secretos y evidencia inmutable. Proteger ramas y revisar cambios de pipeline/IaC.

## Resiliencia y operación

Pre-deploy checks de cuotas/dependencias; rollback/roll-forward y runbook. Verificar SLO/errores tras despliegue. Backups y restore antes de cambios irreversibles. No confundir despliegue exitoso con servicio saludable.

## SSB y Arsenal

Mantener ejecutables builders/plugins, pruebas y ArchUnit propios de cada arquetipo/versión. No imponer task Maven/Gradle inexistente. Sonar y Fortify siguen políticas corporativas y sus hallazgos se corrigen en el proyecto.

## Pruebas y checklist

El equipo valida reproducibilidad y pruebas aplicables; plataforma valida pipeline-as-code, policy gates, image scan y promoción. Smoke, rollback y disaster recovery se coordinan según alcance.

- [ ] Artefacto inmutable y trazable.
- [ ] Proyecto analizable y hallazgos corporativos atendidos.
- [ ] Codegen y migración validados.
- [ ] Identidad mínima, sin secretos persistentes.
- [ ] Estrategia de despliegue/recuperación.
- [ ] Logs seguros a consola; telemetría adicional consultada al cliente.

## Fuentes/decisiones

`DEC-005/009/018/019/020`; verificar herramientas, arquetipo y lifecycle actuales.
