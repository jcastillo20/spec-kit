# Gobierno de la base de conocimiento

**Estado:** Activa
**Versión:** 0.2.0
**Ámbito:** Biblioteca portable multi-arquetipo del preset `santander-banking`

**Naturaleza:** Gobierno documental. La Constitución es la única fuente normativa; este documento
regula cómo interpretar y mantener sus fuentes y conocimiento auxiliar.

## Principios

1. Los PDF aportados por el usuario son las fuentes iniciales.
2. Los originales se conservan sin modificaciones y separados por familia documental.
3. Toda unidad extraída registra PDF, página, arquetipo y versión conocida.
4. Santander Spring Boot y Arsenal se extraen independientemente.
5. Una regla solo será `COMMON` con evidencia equivalente en ambos perfiles o una decisión aprobada.
6. Ejemplos, inferencias y recomendaciones no son reglas obligatorias.
7. Contradicciones y diferencias de versión se registran sin resolución silenciosa.
8. Toda regla normativa enlaza evidencia o una decisión.
9. Un cambio en un perfil no modifica automáticamente el otro.
10. La generación específica exige que el usuario indique el arquetipo; versión y capacidades se resuelven desde el proyecto y el prompt.

## Jerarquía de evidencia

1. Decisiones explícitamente aprobadas.
2. Documentación oficial vigente y versionada.
3. Información corroborada por varias fuentes del mismo perfil.
4. Ejemplos documentales.
5. Interpretaciones y recomendaciones locales.

## Aislamiento de perfiles

- `SSB-*` no puede aplicarse a Arsenal.
- `ARS-*` no puede aplicarse a Santander Spring Boot.
- `COM-*` requiere validación transversal.
- `CAP-*` requiere una capacidad activa.
- La capacidad puede inferirse del prompt, dependencias, configuración o código.
- Perfiles híbridos requieren una decisión `DEC-*`.

## Control de cambios

Todo nuevo documento debe actualizar inventario, extracción, trazabilidad y registro de cambios. Solo un impacto normativo aprobado puede modificar la constitución del proyecto.

El [registro portable de decisiones](../references/decision-registry.md) debe revisarse antes de
cerrar cada fase y actualizarse mediante el proceso constitucional cuando aparezca una decisión
transversal aprobada.

## Incorporación de fuentes

1. Conservar el original sin modificar.
2. Identificar familia, perfil, versión visible, páginas, tema y hash.
3. Asignar `PDF-*` a documentación oficial y `PRJ-*` a evidencia de proyecto.
4. Registrar duplicados sin eliminarlos silenciosamente.
5. Mantener evidencia práctica separada de la documentación oficial.

Estados permitidos: `recibido`, `inventariado`, `extraído`, `consolidado`, `validado`, `requiere revisión` y `descartado`.

## Extracción y clasificación

Cada unidad factual debe registrar:

| Campo | Propósito |
|---|---|
| ID | `<PERFIL>-<CATEGORÍA>-<NÚMERO>` |
| Fuente/páginas | Procedencia comprobable |
| Categoría | `GOV`, `ARCH`, `STRUCT`, `NAME`, `PAT`, `TEST`, `INT`, `SEC`, `OBS`, `DICT` o `SAMPLE` |
| Aplicabilidad | `COMMON`, perfil exclusivo, `CONDITIONAL`, `CONFLICT` o `UNCONFIRMED` |
| Evidencia | `explicit`, `paraphrased`, `inferred`, `example` o `decision` |
| Confianza | alta, media o baja |

No se fusionan unidades de perfiles distintos. La comparación ocurre después de la extracción y nunca transforma una semejanza en regla común.

## Consolidación y curación

- [Base de conocimiento](../knowledge/knowledge-base.md): hechos y comparación.
- [Conocimiento curado](../knowledge/curated-knowledge.md): interpretación temática no normativa.
- [Prácticas de ingeniería](../knowledge/software-engineering-practices.md): catálogo preparatorio y reutilizable, no normativo por sí mismo.
- [Biblioteca de ingeniería bancaria](../knowledge/software-engineering/README.md): conocimiento técnico navegable, criterios de selección, implementación y fuentes oficiales; no normativo por sí mismo.
- [Casos de estudio anonimizados](../knowledge/case-studies/README.md): práctica real secundaria.
- [Constitución](../templates/constitution-template.md): única fuente normativa ratificada.

## Criterios de calidad

- Enlaces internos válidos.
- PDF y páginas dentro de rango.
- IDs únicos y consistentes.
- Brechas visibles; no resolverlas por suposición.
- Ninguna regla normativa sin fuente o decisión.
- Backup previo a reestructuraciones materiales.
- Toda unidad de ingeniería nueva o modificada cumple `knowledge/software-engineering/KNOWLEDGE-STANDARD.md` y conserva nivel `IMPLEMENTABLE` o `VERIFIED`.
