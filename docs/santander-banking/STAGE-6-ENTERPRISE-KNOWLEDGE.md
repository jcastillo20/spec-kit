# Etapa 6 — Conocimiento empresarial y diseño neutral

## Objetivo y convivencia

Las etapas 1–5 establecieron autoridad constitucional, templates, comandos, enforcement y pruebas
de humo. Esta etapa no reemplaza esos mecanismos: añade información para que el diseño pueda tomar
decisiones fundadas sin inventar estructura, capacidades o prácticas de los arquetipos.

La jerarquía final es:

1. Constitución y decisiones `DEC-*`: obligatorias.
2. Evidencia `SSB-*`/`ARS-*`: específica del perfil y versión.
3. Biblioteca de ingeniería: consultiva y condicional.
4. Casos BS/BFF: evidencia secundaria no normativa.
5. Defaults y ejemplos core de Spec Kit: secundarios y opcionales cuando sean compatibles.

## Material incorporado

Se trasladó el contenido completo útil de:

- `governance/governance.md`, `traceability.md` y `source-inventory.md`;
- `knowledge/knowledge-base.md` y `curated-knowledge.md`;
- `knowledge/software-engineering-practices.md`;
- todos los módulos y patrones de `knowledge/software-engineering/`.

No se resumieron las fichas técnicas. Se conservaron definición, finalidad, criterios de selección,
implementación, adaptación SSB/Arsenal, seguridad, resiliencia, operación, pruebas, antipatrones,
alternativas y fuentes presentes en la documentación original.

## Adaptaciones realizadas

- Rutas internas convertidas a la estructura portable del preset.
- Enlaces a PDFs no distribuidos reemplazados por sus referencias `PDF-*` y páginas conservadas en
  texto; el inventario documenta procedencia, versiones y huellas.
- Referencias a la Constitución dirigidas al template ratificado del preset.
- Referencias de proyectos dirigidas a casos anonimizados.
- Ámbito de gobierno cambiado desde el repositorio documental de origen al preset consumidor.

No se alteraron baselines, decisiones ni aplicabilidad de capacidades.

## Material excluido

- PDFs originales: fuentes internas pesadas, no necesarias en cada proyecto consumidor.
- Backups y extracciones históricas: auditoría del repositorio de conocimiento, no contexto de una
  feature.
- Changelog de construcción: sustituido por el registro portable de decisiones vigente.
- Dossiers y resúmenes crudos identificables: sustituidos por casos BS/BFF anonimizados.

## Enrutamiento independiente del modelo

`knowledge/knowledge-index.md` usa Markdown y rutas relativas. Selecciona:

- sección completa de Santander Spring Boot o Arsenal;
- módulos técnicos activados por evidencia de HTTP, mensajería, datos, Redis, archivos, reactive,
  Azure, seguridad, pruebas o supply chain;
- patrón exacto únicamente cuando existe una justificación;
- caso de estudio solo cuando tipo de solución y capacidades coinciden.

No contiene nombres, tools, memoria o sintaxis exclusiva de un proveedor. Spec Kit compone el mismo
comando neutral en skills, TOML, Markdown u otros formatos soportados por sus integraciones.

## Propagación SDD

| Flujo | Uso del conocimiento |
|---|---|
| Specify | Lee gobierno, base mínima e índice; no elige tecnología |
| Clarify | Usa el método de decisión para preguntas de negocio y operación |
| Plan | Selecciona perfil/módulos/caso y registra `Knowledge Context` |
| Tasks | Solo propaga decisiones ya justificadas en Plan |
| Analyze | Distingue incumplimiento, desviación, recomendación y falta de evidencia |
| Implement | Consulta únicamente módulos asociados a la tarea actual |
| Checklist/Converge/Issues | Conservan autoridad y carácter consultivo |

## Enforcement

La validación `plan` y posteriores exige:

- `Knowledge Context` antes de Constitution Check;
- los campos Archetype knowledge, Activated modules, Case studies y Rejected modules;
- coincidencia del perfil con Specification;
- rutas de módulos existentes o `NONE`;
- presencia de los documentos esenciales del paquete durante la validación constitucional.

## Pruebas

Las pruebas verifican paquete completo, patrones, anonimización, enlaces, neutralidad, instalación
durante init, composición de comandos, ambos perfiles y todos los gates existentes. La regresión
final se ejecuta sobre las suites bancarias y las integraciones representativas.

Resultado final: 151 pruebas aprobadas en Codex/skills, Gemini/TOML, Copilot/Markdown, validación
bancaria, preset y contrato de distribución. Las advertencias observadas pertenecen a la deprecación
ya existente del modo Markdown legacy de Copilot.
