"""Deterministic validation for the opt-in Santander banking preset."""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


BANKING_PRESET_ID = "santander-banking"
ALLOWED_ARCHETYPES = {"arsenal", "santander-spring-boot"}
STAGE_ORDER = {"constitution": 0, "specify": 1, "plan": 2, "tasks": 3, "implement": 4}


@dataclass(frozen=True)
class BankingIssue:
    code: str
    message: str
    path: str
    severity: str = "ERROR"


@dataclass(frozen=True)
class BankingValidationResult:
    ok: bool
    stage: str
    project_root: str
    feature_directory: str | None
    issues: tuple[BankingIssue, ...]

    def to_dict(self) -> dict:
        return {
            "ok": self.ok,
            "stage": self.stage,
            "project_root": self.project_root,
            "feature_directory": self.feature_directory,
            "issues": [asdict(issue) for issue in self.issues],
        }


def find_project_root(start: Path) -> Path | None:
    """Return the nearest parent containing ``.specify``."""
    current = start.resolve()
    for candidate in (current, *current.parents):
        if (candidate / ".specify").is_dir():
            return candidate
    return None


def _read_text(path: Path, issues: list[BankingIssue], code: str) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        issues.append(BankingIssue(code, "No se encontró el artefacto obligatorio.", str(path)))
    except (OSError, UnicodeError) as exc:
        issues.append(
            BankingIssue(code, f"No se pudo leer el artefacto como UTF-8: {exc}", str(path))
        )
    return None


def _section(text: str, heading: str) -> str | None:
    match = re.search(rf"(?m)^{re.escape(heading)}\s*$", text)
    if not match:
        return None
    level = len(heading) - len(heading.lstrip("#"))
    next_heading = re.search(rf"(?m)^#{{1,{level}}}\s+", text[match.end() :])
    end = match.end() + next_heading.start() if next_heading else len(text)
    return text[match.start() : end]


def _append_missing_headings(
    text: str,
    path: Path,
    headings: Iterable[str],
    issues: list[BankingIssue],
    code: str,
) -> None:
    positions: list[int] = []
    for heading in headings:
        position = text.find(heading)
        if position < 0:
            issues.append(
                BankingIssue(code, f"Falta la sección constitucional obligatoria: {heading}", str(path))
            )
        positions.append(position)
    present_positions = [position for position in positions if position >= 0]
    if present_positions != sorted(present_positions):
        issues.append(
            BankingIssue(code, "Las secciones constitucionales no respetan el orden requerido.", str(path))
        )


def _resolve_feature_directory(
    project_root: Path,
    explicit_feature: Path | None,
    issues: list[BankingIssue],
) -> Path | None:
    if explicit_feature is not None:
        candidate = explicit_feature if explicit_feature.is_absolute() else project_root / explicit_feature
    else:
        pointer = project_root / ".specify" / "feature.json"
        try:
            payload = json.loads(pointer.read_text(encoding="utf-8"))
            value = payload.get("feature_directory") if isinstance(payload, dict) else None
        except FileNotFoundError:
            issues.append(
                BankingIssue("BANK-FEATURE-001", "No existe .specify/feature.json.", str(pointer))
            )
            return None
        except (json.JSONDecodeError, OSError, UnicodeError) as exc:
            issues.append(
                BankingIssue(
                    "BANK-FEATURE-002",
                    f"No se pudo interpretar .specify/feature.json: {exc}",
                    str(pointer),
                )
            )
            return None
        if not isinstance(value, str) or not value.strip():
            issues.append(
                BankingIssue(
                    "BANK-FEATURE-003",
                    "feature.json no contiene feature_directory válido.",
                    str(pointer),
                )
            )
            return None
        candidate = project_root / value

    resolved = candidate.resolve()
    if not resolved.is_relative_to(project_root.resolve()):
        issues.append(
            BankingIssue(
                "BANK-FEATURE-004",
                "El directorio de la feature sale del proyecto.",
                str(candidate),
            )
        )
        return None
    return resolved


def _validate_constitution(project_root: Path, issues: list[BankingIssue]) -> None:
    preset_root = project_root / ".specify" / "presets" / BANKING_PRESET_ID
    if not (preset_root / "preset.yml").is_file():
        issues.append(
            BankingIssue(
                "BANK-PRESET-001",
                "El preset santander-banking no está instalado en este proyecto.",
                str(preset_root),
            )
        )
        return

    constitution_path = project_root / ".specify" / "memory" / "constitution.md"
    constitution = _read_text(constitution_path, issues, "BANK-CONSTITUTION-001")
    if constitution is not None:
        version = re.search(r"\*\*Version\*\*:\s*(\d+)\.(\d+)\.(\d+)", constitution)
        if not version or tuple(map(int, version.groups())) < (2, 0, 1):
            issues.append(
                BankingIssue(
                    "BANK-CONSTITUTION-002",
                    "La Constitución bancaria debe tener versión 2.0.1 o superior.",
                    str(constitution_path),
                )
            )
        for profile in sorted(ALLOWED_ARCHETYPES):
            if profile not in constitution:
                issues.append(
                    BankingIssue(
                        "BANK-CONSTITUTION-003",
                        f"La Constitución no declara el perfil obligatorio {profile}.",
                        str(constitution_path),
                    )
                )

    for filename in ("decision-registry.md", "traceability-index.md", "glossary.md"):
        reference = preset_root / "references" / filename
        if not reference.is_file():
            issues.append(
                BankingIssue(
                    "BANK-REFERENCE-001",
                    f"Falta la referencia portable {filename}.",
                    str(reference),
                )
            )

    knowledge_files = (
        "knowledge/knowledge-index.md",
        "knowledge/knowledge-base.md",
        "knowledge/curated-knowledge.md",
        "knowledge/software-engineering/README.md",
        "knowledge/software-engineering/CATALOG.md",
        "knowledge/software-engineering/KNOWLEDGE-STANDARD.md",
        "knowledge/software-engineering/decision-method.md",
        "knowledge/case-studies/README.md",
        "knowledge/case-studies/arsenal-bs.md",
        "knowledge/case-studies/arsenal-bff.md",
        "governance/governance.md",
        "governance/traceability.md",
        "governance/source-inventory.md",
    )
    for relative_path in knowledge_files:
        knowledge_path = preset_root / relative_path
        if not knowledge_path.is_file():
            issues.append(
                BankingIssue(
                    "BANK-KNOWLEDGE-001",
                    f"Falta conocimiento empresarial obligatorio del preset: {relative_path}.",
                    str(knowledge_path),
                )
            )


def _validate_spec(feature_dir: Path, issues: list[BankingIssue]) -> None:
    path = feature_dir / "spec.md"
    text = _read_text(path, issues, "BANK-SPEC-001")
    if text is None:
        return

    headings = (
        "## Santander Context",
        "### Project Profile",
        "### Activated Capabilities",
        "### Mandatory Decisions and Questions",
        "### Constitution-aligned Acceptance",
        "### Functional Requirements",
    )
    _append_missing_headings(text, path, headings, issues, "BANK-SPEC-002")

    archetype_match = re.search(r"(?mi)^-\s*\*\*Archetype\*\*:\s*(.+)$", text)
    if not archetype_match:
        issues.append(
            BankingIssue("BANK-SPEC-003", "No se declaró el arquetipo del proyecto.", str(path))
        )
    else:
        value = archetype_match.group(1).strip().strip("`").lower()
        selected = {profile for profile in ALLOWED_ARCHETYPES if profile in value}
        if len(selected) != 1 or value not in ALLOWED_ARCHETYPES:
            issues.append(
                BankingIssue(
                    "BANK-SPEC-004",
                    "Archetype debe contener exactamente arsenal o santander-spring-boot.",
                    str(path),
                )
            )

    version_match = re.search(r"(?mi)^-\s*\*\*Detected version\*\*:\s*(.+)$", text)
    if not version_match:
        issues.append(
            BankingIssue("BANK-SPEC-005", "No se declaró la versión detectada.", str(path))
        )
    else:
        version_line = version_match.group(1)
        if "UNKNOWN" in version_line.upper():
            context = text[version_match.start() : version_match.start() + 500]
            if not re.search(r"(?i)pom\.xml|dependenc|plugin|metadat|criterio|discovery", context):
                issues.append(
                    BankingIssue(
                        "BANK-SPEC-006",
                        "UNKNOWN requiere un criterio verificable para descubrir la versión.",
                        str(path),
                    )
                )

    mandatory_fields = (
        "**Security/JWT**",
        "**HTTP**",
        "**Messaging/repeatability**",
        "**Data/cache**",
        "**Observability consultation**",
        "**Sensitive data**",
    )
    for field in mandatory_fields:
        if field not in text:
            issues.append(
                BankingIssue(
                    "BANK-SPEC-007",
                    f"Falta la decisión constitucional {field}.",
                    str(path),
                )
            )


def _validate_plan(project_root: Path, feature_dir: Path, issues: list[BankingIssue]) -> None:
    path = feature_dir / "plan.md"
    text = _read_text(path, issues, "BANK-PLAN-001")
    if text is None:
        return
    knowledge = _section(text, "## Knowledge Context")
    constitution_position = text.find("## Constitution Check")
    knowledge_position = text.find("## Knowledge Context")
    if knowledge is None or knowledge_position > constitution_position:
        issues.append(
            BankingIssue(
                "BANK-KNOWLEDGE-002",
                "Knowledge Context debe existir antes de Constitution Check.",
                str(path),
            )
        )
    else:
        required_fields = (
            "**Archetype knowledge**",
            "**Activated modules**",
            "**Case studies**",
            "**Rejected modules**",
        )
        for field in required_fields:
            if field not in knowledge:
                issues.append(
                    BankingIssue(
                        "BANK-KNOWLEDGE-003",
                        f"Knowledge Context no declara {field}.",
                        str(path),
                    )
                )

        spec_path = feature_dir / "spec.md"
        spec_text = _read_text(spec_path, issues, "BANK-SPEC-001")
        archetype = None
        if spec_text is not None:
            match = re.search(r"(?mi)^-\s*\*\*Archetype\*\*:\s*(.+)$", spec_text)
            if match:
                candidate = match.group(1).strip().strip("`").lower()
                if candidate in ALLOWED_ARCHETYPES:
                    archetype = candidate
        if archetype is not None and archetype not in knowledge.lower():
            issues.append(
                BankingIssue(
                    "BANK-KNOWLEDGE-004",
                    "Knowledge Context no corresponde al arquetipo de la Specification.",
                    str(path),
                )
            )

        activated = re.search(r"(?mi)^-\s*\*\*Activated modules\*\*:\s*(.+)$", knowledge)
        if activated and activated.group(1).strip().upper() != "NONE":
            module_names = re.findall(r"[\w./-]+\.md", activated.group(1))
            if not module_names:
                issues.append(
                    BankingIssue(
                        "BANK-KNOWLEDGE-005",
                        "Activated modules debe usar rutas .md existentes o NONE.",
                        str(path),
                    )
                )
            available = {
                candidate.name
                for candidate in (
                    project_root / ".specify" / "presets" / BANKING_PRESET_ID / "knowledge"
                ).rglob("*.md")
            }
            for module_name in module_names:
                if Path(module_name).name not in available:
                    issues.append(
                        BankingIssue(
                            "BANK-KNOWLEDGE-006",
                            f"El módulo activado no existe en el preset: {module_name}.",
                            str(path),
                        )
                    )
    section = _section(text, "## Constitution Check")
    if section is None:
        issues.append(
            BankingIssue("BANK-PLAN-002", "Falta Constitution Check.", str(path))
        )
        return

    gates = (
        "Contexto resuelto",
        "Trazabilidad",
        "Arquitectura",
        "Contratos y datos",
        "Seguridad",
        "Calidad",
        "Resiliencia y consistencia",
        "Operación",
        "Simplicidad",
    )
    for gate in gates:
        if gate not in section:
            issues.append(
                BankingIssue("BANK-PLAN-003", f"Falta el gate bancario {gate}.", str(path))
            )
    if re.search(r"(?m)^\s*-\s*\[\s\]", section):
        issues.append(
            BankingIssue(
                "BANK-PLAN-004",
                "Constitution Check contiene gates sin aprobar.",
                str(path),
            )
        )
    if "NEEDS CLARIFICATION" in text:
        issues.append(
            BankingIssue(
                "BANK-PLAN-005",
                "Plan conserva decisiones NEEDS CLARIFICATION.",
                str(path),
            )
        )


def _validate_tasks(feature_dir: Path, issues: list[BankingIssue]) -> None:
    path = feature_dir / "tasks.md"
    text = _read_text(path, issues, "BANK-TASKS-001")
    if text is None:
        return
    coverage = text.find("## Constitutional Task Coverage")
    phase = text.find("## Phase 1:")
    if coverage < 0 or phase < 0 or coverage > phase:
        issues.append(
            BankingIssue(
                "BANK-TASKS-002",
                "Constitutional Task Coverage debe existir antes de Phase 1.",
                str(path),
            )
        )
    if re.search(
        r"(?i)tests are optional|optional\s*-\s*only if tests requested|if tests requested",
        text,
    ):
        issues.append(
            BankingIssue(
                "BANK-TASKS-003",
                "Tasks presenta pruebas de comportamiento como opcionales.",
                str(path),
            )
        )
    if not re.search(r"(?i)prueba|test", text):
        issues.append(
            BankingIssue(
                "BANK-TASKS-004",
                "Tasks no contiene trabajo explícito de pruebas.",
                str(path),
            )
        )


def _validate_checklists(feature_dir: Path, issues: list[BankingIssue]) -> None:
    checklist_dir = feature_dir / "checklists"
    if not checklist_dir.is_dir():
        issues.append(
            BankingIssue(
                "BANK-CHECKLIST-001",
                "No existe el directorio de checklists de la feature.",
                str(checklist_dir),
            )
        )
        return
    checklist_files = sorted(checklist_dir.glob("*.md"))
    if not checklist_files:
        issues.append(
            BankingIssue("BANK-CHECKLIST-002", "No existen checklists.", str(checklist_dir))
        )
    for path in checklist_files:
        text = _read_text(path, issues, "BANK-CHECKLIST-003")
        if text is not None and re.search(r"(?m)^\s*-\s*\[\s\]", text):
            issues.append(
                BankingIssue(
                    "BANK-CHECKLIST-004",
                    "El checklist contiene controles pendientes.",
                    str(path),
                )
            )


def validate_banking_project(
    project_root: Path,
    stage: str,
    feature_directory: Path | None = None,
) -> BankingValidationResult:
    """Validate banking governance through the requested workflow stage."""
    if stage not in STAGE_ORDER:
        raise ValueError(f"Etapa bancaria desconocida: {stage}")

    root = project_root.resolve()
    issues: list[BankingIssue] = []
    _validate_constitution(root, issues)

    feature_dir: Path | None = None
    if STAGE_ORDER[stage] >= STAGE_ORDER["specify"]:
        feature_dir = _resolve_feature_directory(root, feature_directory, issues)
        if feature_dir is not None:
            _validate_spec(feature_dir, issues)
    if feature_dir is not None and STAGE_ORDER[stage] >= STAGE_ORDER["plan"]:
        _validate_plan(root, feature_dir, issues)
    if feature_dir is not None and STAGE_ORDER[stage] >= STAGE_ORDER["tasks"]:
        _validate_tasks(feature_dir, issues)
    if feature_dir is not None and STAGE_ORDER[stage] >= STAGE_ORDER["implement"]:
        _validate_checklists(feature_dir, issues)

    return BankingValidationResult(
        ok=not issues,
        stage=stage,
        project_root=str(root),
        feature_directory=str(feature_dir) if feature_dir is not None else None,
        issues=tuple(issues),
    )
