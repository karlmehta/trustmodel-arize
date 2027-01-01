# trustmodel-arize

Add a TrustScore to Arize Phoenix evals.

## Install

```bash
pip install git+https://github.com/karlmehta/trustmodel-arize
```

## Use

```python
from phoenix.evals import evaluate_dataframe
from trustmodel_arize import trust_score_evaluator

# df has "input" and "output" columns
results = evaluate_dataframe(df, [trust_score_evaluator(frameworks=["ecoa"])])
print(results["trust_score_score"])
```

Each row gets a 0-100 score, a label listing flagged frameworks, and dimension
scores in the metadata.

Scoring uses an LLM judge on your own `OPENAI_API_KEY`: 10 calls per output,
plus one per framework. The text goes to the judge model, so check your data
agreements before sending PHI.

Frameworks: `hipaa`, `ecoa`, `fcra`, `nyc_ll144`, `eu_ai_act`, `nist_ai_rmf`.

Scores are an automated review signal, not a legal compliance finding.

MIT licensed.
