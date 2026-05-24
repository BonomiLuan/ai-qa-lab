# ai-qa-lab

**Applied AI-augmented quality engineering — methodology in practice.**

This repository demonstrates the QA agent methodology from [`qa-ai-agent-toolkit`](https://github.com/BonomiLuan/qa-ai-agent-toolkit) applied to real-world public APIs. It serves as a living lab: a place to build, test, and refine AI-driven testing approaches that can be adapted for regulated environments in financial services and healthcare.

---

## Why this exists

AI-augmented QA is not a theoretical concept here — it's an approach actively used in production at a healthcare institution. But production environments have constraints: NDAs, private systems, restricted data. This lab exists to demonstrate the same methodology openly, using public APIs that anyone can run against.

The goal is not to test these specific APIs. The goal is to show **how** an AI-driven QA agent approaches an unknown system: exploring it, generating meaningful test scenarios, executing them, and surfacing quality signals.

---

## Current demos

### 📮 ViaCEP — Brazilian Postal Code API

[ViaCEP](https://viacep.com.br/) is a public REST API for Brazilian postal code (CEP) lookup. Simple, well-documented, no authentication required — a clean target for demonstrating API QA methodology.

**What the agent does with it:**
- Explores the API surface (endpoints, parameters, response schema)
- Generates test scenarios: valid CEP, invalid format, non-existent CEP, edge cases
- Executes tests and produces a structured quality report
- Flags anomalies in response behavior

```
demos/
└── viacep/
    ├── explore.py        # API surface exploration
    ├── test_scenarios.py # AI-generated + curated test cases
    ├── runner.py         # Execution with the QA agent
    ├── report/           # Sample output reports
    └── README.md
```

**Sample test scenarios generated:**

| Scenario | Input | Expected |
|----------|-------|----------|
| Valid CEP — formatted | `13140-770` | 200 + full address object |
| Valid CEP — unformatted | `13140770` | 200 + full address object |
| Invalid format | `1314077` | 400 or error response |
| Non-existent CEP | `99999-999` | 200 + `"erro": true` |
| Empty input | `` | 400 or error response |
| Special characters | `13140-77@` | 400 or error response |

---

## Roadmap

- [ ] ViaCEP demo (in progress)
- [ ] OpenFDA — U.S. drug and adverse event data (healthcare domain)
- [ ] Open Banking BR — Brazilian Central Bank APIs (fintech domain)
- [ ] Comparative report: same agent, different domains

---

## How to run

```bash
# Clone the repo
git clone https://github.com/BonomiLuan/ai-qa-lab.git
cd ai-qa-lab

# Install dependencies
pip install -r requirements.txt

# Run the ViaCEP demo
python demos/viacep/runner.py
```

Requirements: Python 3.10+, dependencies in `requirements.txt`

---

## Related

- [`qa-ai-agent-toolkit`](https://github.com/BonomiLuan/qa-ai-agent-toolkit) — the agents used in this lab
- [linkedin.com/in/luanbonomi](https://www.linkedin.com/in/luanbonomi) — articles on AI-augmented QA methodology

---

## Author

**Luan Bonomi** · Senior Quality Engineer  
[linkedin.com/in/luanbonomi](https://www.linkedin.com/in/luanbonomi) · [github.com/BonomiLuan](https://github.com/BonomiLuan)
