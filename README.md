# ai-qa-lab

[![tests](https://github.com/BonomiLuan/ai-qa-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/BonomiLuan/ai-qa-lab/actions/workflows/tests.yml)

**A hands-on lab for API quality engineering: explore an API, define its contract, test it, and report what you found.**

Most of my professional QA work happens on private systems under NDA. This repo is where I show the same approach in public, on APIs that anyone can run against.

The point isn't to test these particular APIs. It's to show **how** I approach a system I don't know yet: map how it behaves, turn that into explicit test contracts, run them, and report findings in a form that developers and product people can act on.

---

## The method

Each demo follows the same four steps:

1. **Explore**: probe the API with a range of inputs, infer the response schema, and document edge behavior *before* writing tests.
2. **Define scenarios**: write the observed contract down as structured, data-driven test cases (expected status, required fields, error flags). No brittle hardcoded values.
3. **Execute**: run every scenario against the live API and give a verdict with diagnostic notes.
4. **Report**: render a console summary plus a Markdown report you can share with stakeholders or attach to a PR.

---

## Current demos

### 📮 ViaCEP: Brazilian postal code API

[ViaCEP](https://viacep.com.br/) is a public REST API for Brazilian postal code (CEP) lookup, with no auth required.

**What the lab found:** it covers 10 scenarios (valid, boundary, malformed, empty and non-existent input) and flags two behaviors that downstream consumers should know about:

- The API **silently strips non-numeric characters**, so `13140-77@` returns `200` instead of being rejected.
- An empty CEP returns **`404` instead of `400`**, which breaks error handling that only checks for `400`.

See the full [sample report](demos/viacep/reports/sample_report.md).

```
demos/viacep/
├── explore.py         # API surface exploration
├── test_scenarios.py  # data-driven test contracts
├── runner.py          # execution + verdicts
├── reporter.py        # console table + Markdown report
└── reports/           # sample output
shared/
├── http_client.py     # timeout/error-safe HTTP wrapper
└── report_template.md.j2
tests/                 # pytest suite for the runner
```

---

## How to run

```bash
git clone https://github.com/BonomiLuan/ai-qa-lab.git
cd ai-qa-lab
pip install -r requirements.txt

python demos/viacep/explore.py   # optional: explore the API surface
python demos/viacep/runner.py    # run scenarios + generate a report
pytest                           # run the test suite
```

Requires Python 3.10+.

---

## Roadmap

- [x] ViaCEP demo
- [x] CI with GitHub Actions
- [ ] Second public API with authentication and pagination
- [ ] LLM-assisted scenario generation, with human review before anything runs
- [ ] Playwright E2E demo on a public web app

---

## Author

**Luan Bonomi** · Senior QA Engineer · open to remote roles
[linkedin.com/in/luanbonomi](https://www.linkedin.com/in/luanbonomi) · [github.com/BonomiLuan](https://github.com/BonomiLuan)
