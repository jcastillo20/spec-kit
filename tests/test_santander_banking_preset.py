"""Contract tests for the bundled Santander banking governance preset."""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path

import yaml

from specify_cli.commands.init import ensure_constitution_from_template
from specify_cli.presets import PresetManager, PresetResolver


REPO_ROOT = Path(__file__).parents[1]
PRESET_DIR = REPO_ROOT / "presets" / "santander-banking"


def test_manifest_declares_portable_banking_constitution() -> None:
    manifest = yaml.safe_load((PRESET_DIR / "preset.yml").read_text(encoding="utf-8"))

    assert manifest["preset"]["id"] == "santander-banking"
    assert manifest["preset"]["version"] == "2.4.0"
    assert manifest["integration_defaults"] == {
        "copilot": {"options": "--skills"}
    }
    assert manifest["requires"]["speckit_version"] == ">=0.14.4"
    entries = manifest["provides"]["templates"]
    template_names = {entry["name"] for entry in entries if entry["type"] == "template"}
    command_names = {entry["name"] for entry in entries if entry["type"] == "command"}
    assert template_names == {
        "constitution-template",
        "spec-template",
        "plan-template",
        "tasks-template",
        "checklist-template",
    }
    assert command_names == {
        "speckit.specify",
        "speckit.clarify",
        "speckit.plan",
        "speckit.tasks",
        "speckit.analyze",
        "speckit.implement",
        "speckit.checklist",
        "speckit.constitution",
        "speckit.converge",
        "speckit.taskstoissues",
    }
    assert all(entry.get("strategy") == "wrap" for entry in entries if entry["type"] == "command")


def test_constitution_and_portable_references_are_complete() -> None:
    constitution = (PRESET_DIR / "templates" / "constitution-template.md").read_text(
        encoding="utf-8"
    )

    assert "**Version**: 2.0.1" in constitution
    assert "`santander-spring-boot` o `arsenal`" in constitution
    assert "Decisión: `DEC-012`." in constitution
    assert "no binarios grandes. Decisión: `DEC-012`." not in constitution

    references = PRESET_DIR / "references"
    decision_registry = (references / "decision-registry.md").read_text(
        encoding="utf-8"
    )
    traceability = (references / "traceability-index.md").read_text(encoding="utf-8")
    glossary = (references / "glossary.md").read_text(encoding="utf-8")

    for number in range(1, 22):
        assert f"DEC-{number:03d}" in decision_registry
    assert "SSB-ARCH-001/002/003" in traceability
    assert "ARS-STRUCT-001/002/003" in traceability
    assert "PRJ-ARS-002" in traceability
    assert "| JWT |" in glossary
    assert "| DLQ |" in glossary


def test_catalog_and_wheel_include_banking_preset() -> None:
    catalog = json.loads((REPO_ROOT / "presets" / "catalog.json").read_text(encoding="utf-8"))
    entry = catalog["presets"]["santander-banking"]
    assert entry["bundled"] is True
    assert entry["version"] == "2.4.0"
    assert entry["provides"] == {"commands": 10, "templates": 5}

    with (REPO_ROOT / "pyproject.toml").open("rb") as pyproject_file:
        pyproject = tomllib.load(pyproject_file)
    force_include = pyproject["tool"]["hatch"]["build"]["targets"]["wheel"][
        "force-include"
    ]
    assert force_include["presets/santander-banking"] == (
        "specify_cli/core_pack/presets/santander-banking"
    )


def test_installation_resolves_banking_constitution_before_core(tmp_path: Path) -> None:
    templates = tmp_path / ".specify" / "templates"
    templates.mkdir(parents=True)
    (templates / "constitution-template.md").write_text(
        "# Core constitution\n", encoding="utf-8"
    )

    PresetManager(tmp_path).install_from_directory(PRESET_DIR, "0.15.0")

    resolver = PresetResolver(tmp_path)
    resolved = resolver.resolve("constitution-template")
    assert resolved is not None
    assert "santander-banking" in resolved.parts
    assert "**Version**: 2.0.1" in resolved.read_text(encoding="utf-8")

    ensure_constitution_from_template(tmp_path)
    materialized = tmp_path / ".specify" / "memory" / "constitution.md"
    assert materialized.is_file()
    assert "**Version**: 2.0.1" in materialized.read_text(encoding="utf-8")


def test_banking_templates_propagate_mandatory_sections() -> None:
    templates = PRESET_DIR / "templates"
    spec = (templates / "spec-template.md").read_text(encoding="utf-8")
    plan = (templates / "plan-template.md").read_text(encoding="utf-8")
    tasks = (templates / "tasks-template.md").read_text(encoding="utf-8")
    checklist = (templates / "checklist-template.md").read_text(encoding="utf-8")

    assert spec.index("## Santander Context") < spec.index("### Functional Requirements")
    assert "**Archetype**" in spec
    assert "**Observability consultation**" in spec
    assert "*GATE: MUST pass before research" in plan
    assert "**Calidad:**" in plan
    assert tasks.index("## Constitutional Task Coverage") < tasks.index("## Phase 1:")
    assert "Every behavior-changing task MUST include unit tests" in tasks
    assert "OPTIONAL - only if tests requested" not in tasks
    assert "contenido generado para personas debe redactarse en español" in checklist


def test_banking_command_wrapper_frontmatter_is_valid() -> None:
    commands = PRESET_DIR / "commands"
    for command_file in commands.glob("*.md"):
        text = command_file.read_text(encoding="utf-8")
        assert text.startswith("---\n"), command_file.name
        _, frontmatter_text, body = text.split("---", 2)
        frontmatter = yaml.safe_load(frontmatter_text)
        assert frontmatter["strategy"] == "wrap", command_file.name
        assert frontmatter["description"], command_file.name
        assert "{CORE_TEMPLATE}" in body, command_file.name
        assert "## Santander Banking Mandatory Override" in body, command_file.name


def test_banking_command_wrappers_preserve_core_and_add_mandatory_rules(
    tmp_path: Path,
) -> None:
    templates = tmp_path / ".specify" / "templates"
    templates.mkdir(parents=True)
    (templates / "constitution-template.md").write_text("# Core\n", encoding="utf-8")

    PresetManager(tmp_path).install_from_directory(PRESET_DIR, "0.15.0")
    resolver = PresetResolver(tmp_path)

    specify = resolver.resolve_content("speckit.specify", "command")
    tasks = resolver.resolve_content("speckit.tasks", "command")
    analyze = resolver.resolve_content("speckit.analyze", "command")

    assert specify is not None and "## Santander Banking Mandatory Override" in specify
    assert "Specification Quality Validation" in specify
    assert tasks is not None and "pruebas como opcionales queda expresamente reemplazada" in tasks
    assert "**Tests are OPTIONAL**" in tasks  # retained core text is explicitly superseded
    assert analyze is not None and "Emitir el reporte y todos los hallazgos en español" in analyze

    manifest = yaml.safe_load((PRESET_DIR / "preset.yml").read_text(encoding="utf-8"))
    command_names = [
        entry["name"]
        for entry in manifest["provides"]["templates"]
        if entry["type"] == "command"
    ]
    for command_name in command_names:
        composed = resolver.resolve_content(command_name, "command")
        assert composed is not None, command_name
        assert "{CORE_TEMPLATE}" not in composed, command_name
        assert "## Santander Banking Mandatory Override" in composed, command_name


def test_banking_wrappers_invoke_deterministic_validation() -> None:
    commands = PRESET_DIR / "commands"
    expected_stages = {
        "speckit.specify.md": "specify",
        "speckit.clarify.md": "specify",
        "speckit.plan.md": "plan",
        "speckit.tasks.md": "tasks",
        "speckit.analyze.md": "tasks",
        "speckit.implement.md": "implement",
        "speckit.checklist.md": "specify",
        "speckit.converge.md": "tasks",
        "speckit.taskstoissues.md": "tasks",
    }
    for filename, stage in expected_stages.items():
        text = (commands / filename).read_text(encoding="utf-8")
        assert f"specify banking validate --stage {stage} --json" in text


def test_enterprise_knowledge_is_complete_and_non_normative() -> None:
    knowledge = PRESET_DIR / "knowledge"
    engineering = knowledge / "software-engineering"
    expected_modules = {
        "architecture-and-design.md",
        "azure-components.md",
        "banking-opportunity-catalog.md",
        "banking-security.md",
        "data-and-storage.md",
        "decision-method.md",
        "delivery-and-supply-chain.md",
        "distributed-systems-patterns.md",
        "fundamentals-and-principles.md",
        "integration-and-messaging.md",
        "java-spring-quality.md",
        "resilience-observability.md",
        "testing-strategy.md",
    }
    assert expected_modules <= {path.name for path in engineering.glob("*.md")}
    assert len(list((engineering / "design-patterns").glob("*.md"))) == 10

    index = (knowledge / "knowledge-index.md").read_text(encoding="utf-8")
    assert "cualquier integración o modelo" in index
    assert "No activa tecnologías" in index
    assert "## Registro en Plan" in index

    for case_name in ("arsenal-bs.md", "arsenal-bff.md"):
        case = (knowledge / "case-studies" / case_name).read_text(encoding="utf-8")
        assert "evidencia secundaria anonimizada; no normativa" in case
        assert "per-newobw" not in case


def test_enterprise_knowledge_has_no_broken_local_links() -> None:
    for markdown_file in PRESET_DIR.rglob("*.md"):
        text = markdown_file.read_text(encoding="utf-8")
        for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
            raw_target = match.group(1).split("#", 1)[0]
            if not raw_target or raw_target.startswith(("http://", "https://", "mailto:")):
                continue
            target = (markdown_file.parent / raw_target).resolve()
            assert target.exists(), f"Broken link in {markdown_file}: {raw_target}"
