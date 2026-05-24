"""Test scenario definitions for the ViaCEP API demo."""

SCENARIOS = [
    {
        "id": "TC001",
        "name": "Valid CEP — formatted with hyphen",
        "input": "13140-770",
        "expected_status": 200,
        "expected_fields": ["cep", "logradouro", "bairro", "localidade", "uf"],
        "expected_no_error": True,
    },
    {
        "id": "TC002",
        "name": "Valid CEP — unformatted (no hyphen)",
        "input": "13140770",
        "expected_status": 200,
        "expected_fields": ["cep", "logradouro", "bairro", "localidade", "uf"],
        "expected_no_error": True,
    },
    {
        "id": "TC003",
        "name": "Valid CEP — returns erro field as false or absent",
        "input": "01001000",
        "expected_status": 200,
        "expected_no_error": True,
    },
    {
        "id": "TC004",
        "name": "Non-existent CEP — valid format but no result",
        "input": "99999999",
        "expected_status": 200,
        "expected_error": True,
    },
    {
        "id": "TC005",
        "name": "Too short — 7 digits",
        "input": "1314077",
        "expected_status": 400,
    },
    {
        "id": "TC006",
        "name": "Too long — 9 digits",
        "input": "131407700",
        "expected_status": 400,
    },
    {
        "id": "TC007",
        "name": "Special characters in CEP",
        "input": "13140-77@",
        "expected_status": 400,
    },
    {
        "id": "TC008",
        "name": "Letters only",
        "input": "ABCDEFGH",
        "expected_status": 400,
    },
    {
        "id": "TC009",
        "name": "Empty string",
        "input": "",
        "expected_status": 400,
    },
    {
        "id": "TC010",
        "name": "All zeros — structurally valid but likely non-existent",
        "input": "00000000",
        "expected_status": 200,
        "expected_error": True,
    },
]
