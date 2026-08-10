# Método de decisión técnica

**Madurez:** IMPLEMENTABLE.

## Contexto mínimo

La elección técnica comienza con preguntas sobre el problema, no con una lista de productos:

- ¿La operación es consulta, comando, evento, archivo o proceso batch?
- ¿Qué datos son fuente de verdad y quién es su propietario?
- ¿Se requiere consistencia inmediata o se tolera consistencia eventual?
- ¿Puede repetirse la operación? ¿Cómo se identifica de forma idempotente?
- ¿Qué ocurre si una dependencia responde tarde, duplica, pierde orden o queda fuera de servicio?
- ¿Qué volumen, tamaño, concurrencia, latencia y retención se esperan?
- ¿Qué PII, datos financieros, secretos o evidencia auditable intervienen?
- ¿Cuáles son RTO, RPO, SLO y ventanas operativas?
- ¿Qué arquetipo, versión, componentes y restricciones ya existen?

## Árbol resumido de selección

```text
¿Necesito respuesta inmediata?
├─ Sí → HTTP/API
│       ├─ operación crítica → timeout + idempotency key + circuit breaker según riesgo
│       └─ consulta repetida → evaluar caché, sin convertirla en fuente de verdad
└─ No → ¿es trabajo dirigido o notificación?
        ├─ Trabajo/comando → Queue / Service Bus / MQ
        ├─ Publicación a varios consumidores → Topic / pub-sub
        ├─ Cambio de recurso Azure → Event Grid
        └─ Stream de alto volumen/replay → Kafka / Event Hubs

¿El payload es archivo grande?
├─ Sí → Blob/Object Storage + evento o mensaje con referencia
└─ No → mensaje con límite explícito y contrato versionado
```

## Matriz de decisión

| Necesidad | Opción candidata | No elegir automáticamente cuando... |
|---|---|---|
| Respuesta síncrona | REST/OpenAPI | el consumidor no necesita esperar o el proceso es largo |
| Comando durable | Service Bus queue / IBM MQ | se necesita replay masivo de un stream |
| Pub/sub empresarial | Service Bus topic | el objetivo principal es telemetría de alto volumen |
| Enrutamiento de eventos Azure | Event Grid | se requiere cola de trabajo con transacciones/sesiones |
| Streaming/replay | Kafka/Event Hubs | solo se envían pocos comandos empresariales |
| Transferencia de archivos B2B | SFTP | ambos sistemas soportan API/evento seguro y el archivo no es requisito |
| Objetos grandes | Blob Storage | se necesitan consultas relacionales/transacciones |
| Acelerar lectura | Redis/caché | se pretende guardar el único estado de negocio |
| Datos relacionales | PostgreSQL/Azure SQL | el modelo es clave-valor/documental y no necesita relaciones |

## Contrato de una recomendación

Toda propuesta futura debe indicar:

1. Problema observado.
2. Capacidad elegida y alternativa descartada.
3. Beneficio esperado y coste introducido.
4. Garantías y límites: entrega, orden, consistencia, tamaño, retención y disponibilidad.
5. Diseño de errores, duplicados, reintentos y recuperación.
6. Seguridad e identidad.
7. Adaptación a SSB/Arsenal.
8. Pruebas y evidencias de aceptación.
9. Operación, métricas, alertas y runbook.

## Potestad del usuario

El usuario puede solicitar explícitamente “implementar con Service Bus”, “usar Strategy”, “persistir en PostgreSQL” o cualquier capacidad catalogada. Esa instrucción activa la evaluación e implementación de la opción. La biblioteca no autoriza añadir infraestructura o dependencias no solicitadas cuando una solución simple satisface el requerimiento.
