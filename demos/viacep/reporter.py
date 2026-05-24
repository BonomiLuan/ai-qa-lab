"""
ViaCEP reporter — console table + Markdown report generation.
"""

import sys
from datetime import datetime, timezone
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from rich.console import Console
from rich.table import Table

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

REPORTS_DIR = Path(__file__).parent / "reports"
TEMPLATE_PATH = Path(__file__).resolve().parents[2] / "shared"

console = Console()


class ViacepReporter:
    def __init__(self, results: list[dict]):
        self.results = results
        self.generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        self.timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")

    def _summary(self) -> dict:
        total = len(self.results)
        passed = sum(1 for r in self.results if r["passed"])
        failed = total - passed
        pass_rate = round(passed / total * 100) if total else 0
        return {
            "total": total,
            "passed": passed,
            "failed": failed,
            "pass_rate": pass_rate,
        }

    def _findings(self) -> list[str]:
        findings = []
        for r in self.results:
            if not r["passed"] and r["notes"]:
                findings.append(f"[{r['id']}] {r['name']}: {r['notes']}")
        return findings

    def print_summary(self) -> None:
        summary = self._summary()

        table = Table(title="ViaCEP QA Results", show_lines=True)
        table.add_column("ID", style="cyan", width=6)
        table.add_column("Scenario Name")
        table.add_column("Expected", justify="center", width=10)
        table.add_column("Actual", justify="center", width=8)
        table.add_column("Result", justify="center", width=10)
        table.add_column("Notes")

        for r in self.results:
            result_str = "✅ PASS" if r["passed"] else "❌ FAIL"
            result_style = "green" if r["passed"] else "red"
            table.add_row(
                r["id"],
                r["name"],
                str(r["expected_status"]),
                str(r["actual_status"]),
                f"[{result_style}]{result_str}[/{result_style}]",
                r["notes"] or "—",
            )

        console.print(table)
        console.print(
            f"\n[bold]{summary['total']} scenarios[/bold] | "
            f"[green]{summary['passed']} passed[/green] | "
            f"[red]{summary['failed']} failed[/red] | "
            f"Pass rate: [bold]{summary['pass_rate']}%[/bold]\n"
        )

    def save_report(self) -> Path:
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        summary = self._summary()
        findings = self._findings()

        env = Environment(loader=FileSystemLoader(str(TEMPLATE_PATH)))
        template = env.get_template("report_template.md.j2")
        content = template.render(
            generated_at=self.generated_at,
            summary=summary,
            results=self.results,
            findings=findings,
        )

        out_path = REPORTS_DIR / f"viacep_report_{self.timestamp}.md"
        out_path.write_text(content, encoding="utf-8")
        console.print(f"[dim]Report saved → {out_path}[/dim]")
        return out_path
