"""Tests for deterministic Santander banking governance validation."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from typer.testing import CliRunner

from specify_cli import app
from specify_cli.banking_validation import validate_banking_project


REPO_ROOT = Path(__file__).parents[1]
PRESET_DIR = REPO_ROOT / "presets" / "santander-banking"
RUNNER = CliRunner()


def _banking_project(tmp_path: Path) -> tuple[Path, Path]:
    project = tmp_path / "project"
    installed = project / ".specify" / "presets" / "santander-banking"
    shutil.copytree(PRESET_DIR, installed)
    memory = project / ".specify" / "memory"
    memory.mkdir(parents=True)
    shutil.copy2(installed / "templates" / "constitution-template.md", memory / "constitution.md")

    feature = project / "specs" / "001-balance"
    (feature / "checklists").mkdir(parents=True)
    (project / ".specify" / "feature.json").write_text(
        json.dumps({"feature_directory": "specs/001-balance"}), encoding="utf-8"
    )
    (feature / "spec.md").write_text(
        """# Feature Specification: Saldo

## Santander Context
### Project Profile
- **Archetype**: `arsenal`
- **Detected version**: `1.2.3` desde `pom.xml`
### Activated Capabilities
Ninguna capacidad opcional.
### Mandatory Decisions and Questions
- **Security/JWT**: N/A
- **HTTP**: N/A
- **Messaging/repeatability**: N/A
- **Data/cache**: N/A
- **Observability consultation**: N/A
- **Sensitive data**: No se procesan datos sensibles.
### Constitution-aligned Acceptance
La aceptación se valida mediante pruebas unitarias.
### Functional Requirements
- **FR-001**: El sistema debe consultar el saldo.
""",
        encoding="utf-8",
    )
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
    (feature / "plan.md").write_text(
        """# Plan

## Knowledge Context

- **Archetype knowledge**: arsenal; knowledge-base.md §2
- **Activated modules**: NONE
- **Case studies**: NONE
- **Rejected modules**: azure-components.md porque no existe requisito Azure

## Constitution Check

"""
        + "".join(f"- [x] **{gate}:** evidencia verificada.\n" for gate in gates)
        + "\n## Project Structure\n\nEstructura Arsenal.\n",
        encoding="utf-8",
    )
    (feature / "tasks.md").write_text(
        """# Tasks

## Constitutional Task Coverage
- [ ] T001 Añadir prueba unitaria trazada a FR-001 en tests/unit/BalanceTest.java

## Phase 1: Setup (Shared Infrastructure)
- [ ] T002 Implementar FR-001 en src/main/java/Balance.java
""",
        encoding="utf-8",
    )
    (feature / "checklists" / "requirements.md").write_text(
        "# Checklist\n\n- [x] Constitución alineada\n", encoding="utf-8"
    )
    return project, feature


def _codes(result) -> set[str]:
    return {issue.code for issue in result.issues}


def test_valid_project_passes_all_governance_stages(tmp_path: Path) -> None:
    project, _ = _banking_project(tmp_path)

    for stage in ("constitution", "specify", "plan", "tasks", "implement"):
        result = validate_banking_project(project, stage)
        assert result.ok, (stage, result.issues)


def test_santander_spring_boot_profile_is_valid(tmp_path: Path) -> None:
    project, feature = _banking_project(tmp_path)
    spec = feature / "spec.md"
    plan = feature / "plan.md"
    spec.write_text(
        spec.read_text(encoding="utf-8").replace("`arsenal`", "`santander-spring-boot`"),
        encoding="utf-8",
    )
    plan.write_text(
        plan.read_text(encoding="utf-8").replace(
            "arsenal; knowledge-base.md §2",
            "santander-spring-boot; knowledge-base.md §1",
        ),
        encoding="utf-8",
    )

    result = validate_banking_project(project, "implement")

    assert result.ok, result.issues


def test_spec_rejects_hybrid_profile_and_unexplained_unknown(tmp_path: Path) -> None:
    project, feature = _banking_project(tmp_path)
    spec = feature / "spec.md"
    text = spec.read_text(encoding="utf-8")
    text = text.replace("`arsenal`", "`arsenal` y `santander-spring-boot`")
    text = text.replace("`1.2.3` desde `pom.xml`", "UNKNOWN")
    spec.write_text(text, encoding="utf-8")

    result = validate_banking_project(project, "specify")

    assert {"BANK-SPEC-004", "BANK-SPEC-006"} <= _codes(result)


def test_plan_rejects_unchecked_gate(tmp_path: Path) -> None:
    project, feature = _banking_project(tmp_path)
    plan = feature / "plan.md"
    plan.write_text(plan.read_text(encoding="utf-8").replace("- [x]", "- [ ]", 1), encoding="utf-8")

    result = validate_banking_project(project, "plan")

    assert "BANK-PLAN-004" in _codes(result)


def test_plan_requires_knowledge_context_for_selected_archetype(tmp_path: Path) -> None:
    project, feature = _banking_project(tmp_path)
    plan = feature / "plan.md"
    text = plan.read_text(encoding="utf-8")
    start = text.index("## Knowledge Context")
    end = text.index("## Constitution Check")
    plan.write_text(text[:start] + text[end:], encoding="utf-8")

    result = validate_banking_project(project, "plan")

    assert "BANK-KNOWLEDGE-002" in _codes(result)


def test_tasks_reject_optional_test_directive(tmp_path: Path) -> None:
    project, feature = _banking_project(tmp_path)
    tasks = feature / "tasks.md"
    tasks.write_text(tasks.read_text(encoding="utf-8") + "\nTests are OPTIONAL\n", encoding="utf-8")

    result = validate_banking_project(project, "tasks")

    assert "BANK-TASKS-003" in _codes(result)


def test_implement_rejects_pending_checklist(tmp_path: Path) -> None:
    project, feature = _banking_project(tmp_path)
    checklist = feature / "checklists" / "requirements.md"
    checklist.write_text("# Checklist\n\n- [ ] Pendiente\n", encoding="utf-8")

    result = validate_banking_project(project, "implement")

    assert "BANK-CHECKLIST-004" in _codes(result)


def test_feature_pointer_cannot_escape_project(tmp_path: Path) -> None:
    project, _ = _banking_project(tmp_path)
    (project / ".specify" / "feature.json").write_text(
        json.dumps({"feature_directory": "../../outside"}), encoding="utf-8"
    )

    result = validate_banking_project(project, "specify")

    assert "BANK-FEATURE-004" in _codes(result)


def test_cli_validate_emits_machine_readable_failure(tmp_path: Path) -> None:
    project, feature = _banking_project(tmp_path)
    (feature / "plan.md").unlink()

    result = RUNNER.invoke(
        app, ["banking", "validate", "--project", str(project), "--stage", "plan", "--json"]
    )

    assert result.exit_code == 1
    payload = json.loads(result.stdout)
    assert payload["ok"] is False
    assert any(issue["code"] == "BANK-PLAN-001" for issue in payload["issues"])


def test_cli_adopt_requires_force_and_creates_backup(tmp_path: Path) -> None:
    project, _ = _banking_project(tmp_path)
    destination = project / ".specify" / "memory" / "constitution.md"
    destination.write_text("# Constitución local\n", encoding="utf-8")

    refused = RUNNER.invoke(app, ["banking", "adopt", "--project", str(project)])
    adopted = RUNNER.invoke(app, ["banking", "adopt", "--project", str(project), "--force"])

    assert refused.exit_code == 1
    assert adopted.exit_code == 0
    assert "**Version**: 2.0.1" in destination.read_text(encoding="utf-8")
    backups = list((destination.parent / "backups").glob("constitution-*.md"))
    assert len(backups) == 1
    assert backups[0].read_text(encoding="utf-8") == "# Constitución local\n"
