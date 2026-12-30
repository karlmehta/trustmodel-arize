# trustmodel-arize

**TrustModel + Arize Phoenix — compliance trust scoring enriched into every Phoenix span.**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![TrustScore](https://trustmodel.ai/badge/trustmodel-arize.svg)](https://trustmodel.ai/agents/trustmodel-arize)

Arize Phoenix is excellent at detecting model drift. TrustModel adds compliance drift — when your HIPAA safety score or ECOA fairness score degrades, you need to know before it becomes a regulatory issue. TrustScore appears as a custom `trustmodel.*` attribute on every Phoenix span.

## Quick Start

```bash
pip install trustmodel arize-phoenix
```

```python
from trustmodel import auto_init
import phoenix as px

px.launch_app()
auto_init(api_key="tm-...")  # adds trustmodel.* attributes to every Phoenix span

# Every span now carries:
# trustmodel.trust_score: 87
# trustmodel.safety: 0.92
# trustmodel.fairness: 0.78
# trustmodel.compliance: 0.85
# trustmodel.flags: "ECOA_ADVERSE_ACTION"
```

## Phoenix Evaluator

```python
from phoenix.evals import run_evals
from trustmodel_arize import TrustModelEvaluator

results = run_evals(
    dataframe=traces_df,
    evaluators=[TrustModelEvaluator(frameworks=["HIPAA", "ECOA"])]
)
```

## Who uses this

- ML Platform teams using Arize Phoenix — compliance signals in the same Phoenix workspace, no context switch
- Enterprise AI teams in regulated industries — TrustScore attribute makes Phoenix traces auditable for HIPAA/ECOA
- MLOps engineers setting up Phoenix evaluators — compliance scorers alongside built-in Phoenix hallucination/QA evals

## Related

- [trustmodel-evals](https://github.com/karlmehta/trustmodel-evals) — Braintrust-compatible compliance scorers
- [trustmodel.ai/developers/arize](https://trustmodel.ai/developers/arize) — Full integration guide

---

Built with ❤️ by [TrustModel.ai](https://trustmodel.ai) — the AI Assurance Control Plane.
