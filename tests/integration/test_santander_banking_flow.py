"""End-to-end smoke tests for Santander banking preset initialization."""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest
from typer.testing import CliRunner

from specify_cli import app


@pytest.mark.parametrize(
    ("integration", "command_path"),
    [
        ("codex", Path(".agents/skills/speckit-specify/SKILL.md")),
        ("gemini", Path(".gemini/commands/speckit.specify.toml")),
        ("copilot", Path(".github/skills/speckit-specify/SKILL.md")),
    ],
)
def test_init_installs_banking_governance_for_supported_agents(
    tmp_path: Path,
    integration: str,
    command_path: Path,
    recwarn,
) -> None:
    project = tmp_path / f"banking-{integration}"
    previous_cwd = Path.cwd()
    try:
        os.chdir(tmp_path)
        result = CliRunner().invoke(
            app,
            [
                "init",
                str(project),
                "--integration",
                integration,
                "--script",
                "py",
                "--ignore-agent-tools",
                "--preset",
                "santander-banking",
            ],
            catch_exceptions=False,
        )
    finally:
        os.chdir(previous_cwd)

    assert result.exit_code == 0, result.output
    constitution = project / ".specify" / "memory" / "constitution.md"
    assert "**Version**: 2.0.1" in constitution.read_text(encoding="utf-8")
    assert (project / ".specify" / "presets" / "santander-banking" / "preset.yml").is_file()

    spec_template = project / ".specify" / "presets" / "santander-banking" / "templates" / "spec-template.md"
    assert "## Santander Context" in spec_template.read_text(encoding="utf-8")
    knowledge_index = (
        project
        / ".specify"
        / "presets"
        / "santander-banking"
        / "knowledge"
        / "knowledge-index.md"
    )
    assert "cualquier integración o modelo" in knowledge_index.read_text(encoding="utf-8")

    generated_command = (project / command_path).read_text(encoding="utf-8")
    assert "Santander Banking Mandatory Override" in generated_command
    assert "Redactar en español" in generated_command
    assert "specify banking validate --stage specify --json" in generated_command

    validation = CliRunner().invoke(
        app,
        ["banking", "validate", "--project", str(project), "--stage", "constitution", "--json"],
    )
    assert validation.exit_code == 0, validation.output
    assert '"ok": true' in validation.stdout

    if integration == "copilot":
        init_options = (project / ".specify" / "init-options.json").read_text(
            encoding="utf-8"
        )
        assert '"ai_skills": true' in init_options
        assert not (project / ".github" / "agents").exists()
        assert not any("legacy markdown mode" in str(item.message) for item in recwarn)


def test_explicit_copilot_options_override_preset_defaults(tmp_path: Path) -> None:
    project = tmp_path / "banking-copilot-explicit"
    result = CliRunner().invoke(
        app,
        [
            "init",
            str(project),
            "--integration",
            "copilot",
            "--integration-options",
            "--events false",
            "--ignore-agent-tools",
            "--preset",
            "santander-banking",
        ],
        catch_exceptions=False,
    )

    assert result.exit_code == 0, result.output
    assert (project / ".github" / "agents" / "speckit.specify.agent.md").is_file()
    assert not (project / ".github" / "skills" / "speckit-specify").exists()


def test_init_without_banking_preset_remains_generic(tmp_path: Path) -> None:
    project = tmp_path / "generic-speckit"
    result = CliRunner().invoke(
        app,
        [
            "init",
            str(project),
            "--integration",
            "codex",
            "--script",
            "py",
            "--ignore-agent-tools",
        ],
        catch_exceptions=False,
    )

    assert result.exit_code == 0, result.output
    assert not (project / ".specify" / "presets" / "santander-banking").exists()
    constitution = (project / ".specify" / "memory" / "constitution.md").read_text(
        encoding="utf-8"
    )
    command = (
        project / ".agents" / "skills" / "speckit-specify" / "SKILL.md"
    ).read_text(encoding="utf-8")
    assert "Constitución de speak-Santander" not in constitution
    assert "Santander Banking Mandatory Override" not in command
    assert not (project / ".specify" / "presets").joinpath(
        "santander-banking", "knowledge", "knowledge-index.md"
    ).exists()


@pytest.mark.parametrize(
    ("profile", "architecture_evidence"),
    [
        ("arsenal", "Resource/delegate → Service/UseCase → Provider/DataProvider"),
        (
            "santander-spring-boot",
            "Infrastructure adapter → Application port/use case → Domain",
        ),
    ],
)
def test_designed_banking_feature_passes_all_stages_after_real_init(
    tmp_path: Path,
    profile: str,
    architecture_evidence: str,
) -> None:
    project = tmp_path / f"designed-{profile}"
    initialized = CliRunner().invoke(
        app,
        [
            "init",
            str(project),
            "--integration",
            "codex",
            "--script",
            "py",
            "--ignore-agent-tools",
            "--preset",
            "santander-banking",
        ],
        catch_exceptions=False,
    )
    assert initialized.exit_code == 0, initialized.output

    feature = project / "specs" / "001-account-balance"
    (feature / "checklists").mkdir(parents=True)
    (project / ".specify" / "feature.json").write_text(
        json.dumps({"feature_directory": "specs/001-account-balance"}),
        encoding="utf-8",
    )
    (feature / "spec.md").write_text(
        f"""# Feature Specification: Consultar saldo

## Santander Context
### Project Profile
- **Archetype**: `{profile}`
- **Detected version**: `1.0.0` detectada desde `pom.xml`
### Activated Capabilities
| Capability | Trigger/evidence | Rules activated |
|---|---|---|
| HTTP/OpenAPI | Consulta síncrona solicitada | Contrato, resiliencia y seguridad |
### Mandatory Decisions and Questions
- **Security/JWT**: la plataforma autentica; autorización validada antes del caso de uso
- **HTTP**: SLA y baseline DEC-014 registrados en Plan
- **Messaging/repeatability**: N/A
- **Data/cache**: sistema de cuentas es fuente de verdad; sin caché
- **Observability consultation**: logs seguros aceptados; capacidades avanzadas pendientes del cliente
- **Sensitive data**: saldo clasificado y enmascarado en logs
### Constitution-aligned Acceptance
La consulta autorizada retorna el saldo contractual y prueba timeout, error sanitizado y logs.
### Functional Requirements
- **FR-001**: El sistema debe consultar el saldo para una cuenta autorizada.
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
        f"""# Implementation Plan: Consultar saldo

## Knowledge Context
- **Archetype knowledge**: {profile}; knowledge-base.md
- **Activated modules**: integration-and-messaging.md, resilience-observability.md, banking-security.md
- **Case studies**: NONE
- **Rejected modules**: data-and-storage.md porque no se persiste ni usa caché

## Constitution Check
"""
        + "".join(f"- [x] **{gate}:** evidencia verificada.\n" for gate in gates)
        + f"""
## Project Structure
{architecture_evidence}
""",
        encoding="utf-8",
    )
    (feature / "tasks.md").write_text(
        """# Tasks: Consultar saldo

## Constitutional Task Coverage
- [ ] T001 Crear pruebas unitarias y de contrato para FR-001 en tests/
- [ ] T002 Probar timeout y error sanitizado en tests/integration/

## Phase 1: Setup (Shared Infrastructure)
- [ ] T003 Implementar FR-001 respetando el límite del perfil en src/
""",
        encoding="utf-8",
    )
    (feature / "checklists" / "requirements.md").write_text(
        "# Checklist\n\n- [x] Perfil, contrato, seguridad y resiliencia verificados\n",
        encoding="utf-8",
    )

    for stage in ("constitution", "specify", "plan", "tasks", "implement"):
        validation = CliRunner().invoke(
            app,
            [
                "banking",
                "validate",
                "--project",
                str(project),
                "--stage",
                stage,
                "--json",
            ],
        )
        assert validation.exit_code == 0, (stage, validation.output)
        assert '"ok": true' in validation.stdout
