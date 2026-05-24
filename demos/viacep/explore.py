"""
ViaCEP API surface exploration.

Runs a structured probe of the ViaCEP API across valid and invalid inputs,
then prints a rich summary table and saves exploration_summary.json.

Usage:
    python demos/viacep/explore.py
"""

import json
import sys
from pathlib import Path
from typing import Any

from rich.console import Console
from rich.table import Table

# Allow imports from repo root when running directly
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from shared.http_client import SimpleHTTPClient

VIACEP_BASE = "https://viacep.com.br/ws"
REPORTS_DIR = Path(__file__).parent / "reports"

PROBE_INPUTS = [
    ("13140-770", "valid — with hyphen"),
    ("13140770", "valid — no hyphen"),
    ("01001000", "valid — São Paulo centre"),
    ("20040020", "valid — Rio de Janeiro centre"),
    ("99999999", "non-existent CEP"),
    ("1314077", "too short (7 digits)"),
    ("131407700", "too long (9 digits)"),
    ("ABCDEFGH", "letters only"),
    ("13140-77@", "special character"),
]

console = Console()


def probe(client: SimpleHTTPClient, cep: str) -> dict[str, Any]:
    path = f"{cep}/json/" if cep else "//json/"
    resp = client.get(path)
    return {
        "cep": cep,
        "status_code": resp.status_code,
        "body": resp.body,
        "error_flag": resp.body.get("erro") if isinstance(resp.body, dict) else None,
        "fields": sorted(resp.body.keys()) if isinstance(resp.body, dict) else [],
        "transport_error": resp.error,
    }


def infer_schema(results: list[dict]) -> dict[str, str]:
    """Collect all fields seen across valid responses and their Python types."""
    schema: dict[str, set] = {}
    for r in results:
        if r["status_code"] == 200 and not r["error_flag"] and r["fields"]:
            for field in r["fields"]:
                value = r["body"].get(field)
                schema.setdefault(field, set()).add(type(value).__name__)
    return {k: " | ".join(sorted(v)) for k, v in schema.items()}


def main() -> None:
    client = SimpleHTTPClient(VIACEP_BASE)
    results = []

    console.print("\n[bold cyan]ViaCEP API — Surface Exploration[/bold cyan]\n")

    for cep, label in PROBE_INPUTS:
        console.print(f"  Probing [yellow]{cep!r}[/yellow] ({label})...", end=" ")
        result = probe(client, cep)
        result["label"] = label
        results.append(result)
        status = result["status_code"]
        color = "green" if status == 200 else "red"
        console.print(f"[{color}]{status}[/{color}]")

    # Print results table
    table = Table(title="Exploration Results", show_lines=True)
    table.add_column("CEP Input", style="cyan")
    table.add_column("Label")
    table.add_column("HTTP Status", justify="center")
    table.add_column("erro flag", justify="center")
    table.add_column("Fields Returned")

    for r in results:
        status_str = str(r["status_code"]) if r["status_code"] else "ERR"
        erro = str(r["error_flag"]) if r["error_flag"] is not None else "—"
        fields = ", ".join(r["fields"]) if r["fields"] else "—"
        table.add_row(repr(r["cep"]), r["label"], status_str, erro, fields)

    console.print(table)

    # Schema inference
    schema = infer_schema(results)
    console.print("\n[bold]Inferred response schema (valid CEPs):[/bold]")
    for field, types in schema.items():
        console.print(f"  {field}: {types}")

    # Save JSON summary
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    summary = {
        "api_base": VIACEP_BASE,
        "probes": results,
        "inferred_schema": schema,
    }
    out_path = REPORTS_DIR / "exploration_summary.json"
    out_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    console.print(f"\n[dim]Saved exploration summary → {out_path}[/dim]\n")


if __name__ == "__main__":
    main()
