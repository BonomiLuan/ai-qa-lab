"""Unit tests for ViacepQARunner using mocked HTTP responses."""

import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from demos.viacep.runner import ViacepQARunner


def _mock_response(status_code: int, body: dict | None, error: str | None = None):
    resp = MagicMock()
    resp.status_code = status_code
    resp.body = body
    resp.error = error
    resp.ok = error is None
    return resp


@pytest.fixture
def runner():
    return ViacepQARunner()


class TestRunScenario:
    def test_valid_cep_passes(self, runner):
        scenario = {
            "id": "TC001",
            "name": "Valid CEP",
            "input": "13140-770",
            "expected_status": 200,
            "expected_fields": ["cep", "logradouro", "bairro", "localidade", "uf"],
            "expected_no_error": True,
        }
        body = {
            "cep": "13140-770",
            "logradouro": "Avenida Alexandre Martins Laroca",
            "bairro": "Parque Santa Terezinha",
            "localidade": "Paulínia",
            "uf": "SP",
            "ibge": "3536505",
        }
        with patch.object(runner.client, "get", return_value=_mock_response(200, body)):
            result = runner.run_scenario(scenario)
        assert result["passed"] is True
        assert result["actual_status"] == 200
        assert result["notes"] == ""

    def test_nonexistent_cep_expects_erro_true(self, runner):
        scenario = {
            "id": "TC004",
            "name": "Non-existent CEP",
            "input": "99999999",
            "expected_status": 200,
            "expected_error": True,
        }
        with patch.object(runner.client, "get", return_value=_mock_response(200, {"erro": True})):
            result = runner.run_scenario(scenario)
        assert result["passed"] is True

    def test_missing_erro_flag_fails(self, runner):
        scenario = {
            "id": "TC004",
            "name": "Non-existent CEP",
            "input": "99999999",
            "expected_status": 200,
            "expected_error": True,
        }
        # API returns a normal body instead of erro:true
        body = {"cep": "99999-999", "logradouro": "Unexpected"}
        with patch.object(runner.client, "get", return_value=_mock_response(200, body)):
            result = runner.run_scenario(scenario)
        assert result["passed"] is False
        assert "Expected {'erro': true}" in result["notes"]

    def test_wrong_status_code_fails(self, runner):
        scenario = {
            "id": "TC005",
            "name": "Too short",
            "input": "1314077",
            "expected_status": 400,
        }
        with patch.object(runner.client, "get", return_value=_mock_response(200, {"erro": True})):
            result = runner.run_scenario(scenario)
        assert result["passed"] is False
        assert "Expected HTTP 400" in result["notes"]

    def test_transport_error_fails(self, runner):
        scenario = {
            "id": "TC001",
            "name": "Valid CEP",
            "input": "13140-770",
            "expected_status": 200,
            "expected_no_error": True,
        }
        with patch.object(
            runner.client,
            "get",
            return_value=_mock_response(0, None, error="Request timed out after 10s"),
        ):
            result = runner.run_scenario(scenario)
        assert result["passed"] is False
        assert "Transport error" in result["notes"]

    def test_missing_expected_fields_fails(self, runner):
        scenario = {
            "id": "TC001",
            "name": "Valid CEP",
            "input": "13140-770",
            "expected_status": 200,
            "expected_fields": ["cep", "logradouro", "bairro", "localidade", "uf"],
            "expected_no_error": True,
        }
        # Response is missing 'bairro' and 'uf'
        body = {"cep": "13140-770", "logradouro": "Av. X", "localidade": "Paulínia"}
        with patch.object(runner.client, "get", return_value=_mock_response(200, body)):
            result = runner.run_scenario(scenario)
        assert result["passed"] is False
        assert "Missing fields" in result["notes"]

    def test_unexpected_erro_on_valid_cep_fails(self, runner):
        scenario = {
            "id": "TC003",
            "name": "Valid CEP no error",
            "input": "01001000",
            "expected_status": 200,
            "expected_no_error": True,
        }
        with patch.object(runner.client, "get", return_value=_mock_response(200, {"erro": True})):
            result = runner.run_scenario(scenario)
        assert result["passed"] is False
        assert "{'erro': true}" in result["notes"]


class TestSummary:
    def test_summary_counts(self, runner):
        results = [
            {"passed": True},
            {"passed": True},
            {"passed": False},
        ]
        s = runner.summary(results)
        assert s["total"] == 3
        assert s["passed"] == 2
        assert s["failed"] == 1
        assert s["pass_rate"] == 67

    def test_summary_all_pass(self, runner):
        results = [{"passed": True}] * 5
        s = runner.summary(results)
        assert s["pass_rate"] == 100
        assert s["failed"] == 0

    def test_summary_empty(self, runner):
        s = runner.summary([])
        assert s["total"] == 0
        assert s["pass_rate"] == 0
