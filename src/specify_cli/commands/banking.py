"""``specify banking`` commands for the opt-in Santander governance preset."""

from __future__ import annotations

import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

import typer

from .._console import console, err_console
from ..banking_validation import STAGE_ORDER, find_project_root, validate_banking_project


banking_app = typer.Typer(
    name="banking",
    help="Validate and adopt the opt-in Santander banking governance preset",
    add_completion=False,
)


def _project_root(project: Path | None) -> Path:
    start = project if project is not None else Path.cwd()
    root = find_project_root(start)
    if root is None:
        err_console.print("[red]Error:[/red] No se encontró un proyecto Spec Kit (.specify).")
        raise typer.Exit(code=1)
    return root


@banking_app.command("validate")
def validate(
    stage: str = typer.Option(
        "constitution",
        "--stage",
        help="Etapa a validar: constitution, specify, plan, tasks o implement",
    ),
    project: Path | None = typer.Option(None, "--project", help="Ruta del proyecto Spec Kit"),
    feature: Path | None = typer.Option(None, "--feature", help="Directorio de feature opcional"),
    json_output: bool = typer.Option(False, "--json", help="Emitir resultado JSON"),
) -> None:
    """Validate banking artifacts and return non-zero when a mandatory rule fails."""
    if stage not in STAGE_ORDER:
        valid = ", ".join(STAGE_ORDER)
        err_console.print(f"[red]Error:[/red] Etapa inválida '{stage}'. Valores: {valid}.")
        raise typer.Exit(code=2)

    result = validate_banking_project(_project_root(project), stage, feature)
    if json_output:
        typer.echo(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    elif result.ok:
        console.print(f"[green]PASS[/green] Gobierno bancario válido hasta la etapa {stage}.")
    else:
        err_console.print(
            f"[red]FAIL[/red] Se encontraron {len(result.issues)} incumplimientos bancarios:"
        )
        for issue in result.issues:
            err_console.print(f"- [{issue.code}] {issue.message} ({issue.path})")
    if not result.ok:
        raise typer.Exit(code=1)


@banking_app.command("adopt")
def adopt(
    project: Path | None = typer.Option(None, "--project", help="Ruta del proyecto Spec Kit"),
    force: bool = typer.Option(
        False,
        "--force",
        help="Respaldar y reemplazar una Constitución existente diferente",
    ),
) -> None:
    """Materialize the installed banking constitution without silent overwrite."""
    root = _project_root(project)
    source = (
        root
        / ".specify"
        / "presets"
        / "santander-banking"
        / "templates"
        / "constitution-template.md"
    )
    destination = root / ".specify" / "memory" / "constitution.md"
    if not source.is_file():
        err_console.print(
            "[red]Error:[/red] El preset santander-banking no está instalado o está incompleto."
        )
        raise typer.Exit(code=1)

    source_bytes = source.read_bytes()
    if destination.is_file() and destination.read_bytes() == source_bytes:
        console.print("[green]PASS[/green] La Constitución bancaria ya está adoptada.")
        return
    if destination.exists() and not force:
        err_console.print(
            "[red]Error:[/red] Ya existe una Constitución diferente. Use --force para crear un "
            "respaldo y adoptar la bancaria."
        )
        raise typer.Exit(code=1)

    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        backup = destination.parent / "backups" / f"constitution-{timestamp}.md"
        backup.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(destination, backup)
        console.print(f"[cyan]Respaldo creado:[/cyan] {backup}")
    shutil.copy2(source, destination)
    console.print(f"[green]PASS[/green] Constitución bancaria adoptada en {destination}")


def register(app: typer.Typer) -> None:
    app.add_typer(banking_app, name="banking")
