"""
ViaCEP QA runner — executes all test scenarios and drives the reporter.

Usage:
    python demos/viacep/runner.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from shared.http_client import SimpleHTTPClient
from demos.viacep.test_scenarios import SCENARIOS
from demos.viacep.reporter import ViacepReporter

VIACEP_BASE = "https://viacep.com.br/ws"


class ViacepQARunner:
    def __init__(self):
        self.client = SimpleHTTPClient(VIACEP_BASE)

    def run_scenario(self, scenario: dict) -> dict:
        cep = scenario["input"]
        path = f"{cep}/json/" if cep else "//json/"
        resp = self.client.get(path)

        actual_status = resp.status_code
        notes: list[str] = []
        passed = True

        if resp.error:
            notes.append(f"Transport error: {resp.error}")
            passed = False
            return {
                "id": scenario["id"],
                "name": scenario["name"],
                "expected_status": scenario.get("expected_status", "?"),
                "actual_status": 0,
                "passed": False,
                "actual_response": None,
                "notes": "; ".join(notes),
            }

        expected_status = scenario.get("expected_status")
        if expected_status is not None and actual_status != expected_status:
            notes.append(
                f"Expected HTTP {expected_status}, got {actual_status}"
            )
            passed = False

        body = resp.body

        if scenario.get("expected_no_error"):
            if isinstance(body, dict) and body.get("erro"):
                notes.append("Response contained {'erro': true} but success was expected")
                passed = False

        if scenario.get("expected_error"):
            if not (isinstance(body, dict) and body.get("erro")):
                notes.append("Expected {'erro': true} in response body but it was absent")
                passed = False

        if scenario.get("expected_fields") and actual_status == 200:
            missing = [
                f for f in scenario["expected_fields"]
                if not (isinstance(body, dict) and f in body)
            ]
            if missing:
                notes.append(f"Missing fields: {missing}")
                passed = False

        return {
            "id": scenario["id"],
            "name": scenario["name"],
            "expected_status": expected_status if expected_status is not None else "any",
            "actual_status": actual_status,
            "passed": passed,
            "actual_response": body,
            "notes": "; ".join(notes) if notes else "",
        }

    def run_all(self) -> list[dict]:
        results = []
        for scenario in SCENARIOS:
            result = self.run_scenario(scenario)
            results.append(result)
        return results

    def summary(self, results: list[dict]) -> dict:
        total = len(results)
        passed = sum(1 for r in results if r["passed"])
        failed = total - passed
        pass_rate = round(passed / total * 100) if total else 0
        return {
            "total": total,
            "passed": passed,
            "failed": failed,
            "pass_rate": pass_rate,
        }


if __name__ == "__main__":
    runner = ViacepQARunner()
    results = runner.run_all()
    reporter = ViacepReporter(results)
    reporter.save_report()
    reporter.print_summary()
