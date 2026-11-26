# Demo: ViaCEP API QA

ViaCEP is a free Brazilian public REST API that returns address data for a given postal code (CEP). It requires no authentication and is widely used in Brazilian web applications.

This demo applies the lab's four-step QA method (explore → define → execute → report) to ViaCEP, producing a reproducible, documented test run that any QA engineer can adapt.

## How to Run

```bash
# From the repo root
pip install -r requirements.txt

# Optional: explore the API surface first
python demos/viacep/explore.py

# Execute all test scenarios and generate a report
python demos/viacep/runner.py
```

The runner prints a results table to the console and saves a timestamped Markdown report to `demos/viacep/reports/`.

## Sample Output

A pre-generated example report is committed at [reports/sample_report.md](reports/sample_report.md). It shows a realistic run with 8 passes and 2 failures, including analyst notes on the unexpected behaviors found.

## Methodology

This demo follows a four-step approach:

1. **Explore** — `explore.py` probes the API with a range of inputs, infers the response schema, and documents how the API behaves at its edges before any test is written.

2. **Define scenarios** — `test_scenarios.py` encodes the contract derived during exploration as structured test cases: expected HTTP status, required response fields, and error/success flags. No hardcoded expected values that would break on data changes.

3. **Execute** — `runner.py` fires each scenario, compares the actual response against the contract, and produces a pass/fail verdict with diagnostic notes for failures.

4. **Report** — `reporter.py` renders the results as a rich console table and a Markdown report suitable for sharing with stakeholders or committing to the repo as evidence.

## Adapting This Demo

The four-step pattern is not ViaCEP-specific. To apply it to any REST API, replace `VIACEP_BASE` in `runner.py` with your target base URL, define your own scenarios in `test_scenarios.py` (same dict schema), and the runner and reporter work unchanged. The `shared/http_client.py` wrapper handles timeouts and connection errors so your scenarios stay focused on business logic. A typical adaptation takes under an hour for a well-documented API and gives you shareable test evidence from day one.
