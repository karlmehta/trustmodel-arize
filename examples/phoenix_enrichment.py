"""Arize Phoenix + TrustModel integration examples."""
import os
import phoenix as px
import pandas as pd
from trustmodel_arize import enrich_phoenix_spans, TrustScoreEvaluator, ComplianceEvaluator

# ── Example 1: Auto-enrich all Phoenix spans ──────────────────────────────────
px.launch_app()
enrich_phoenix_spans(
    api_key=os.environ["TRUSTMODEL_API_KEY"],
    frameworks=["HIPAA", "ECOA"],
)
# Every Phoenix span now carries trustmodel.trust_score, trustmodel.safety, etc.

# ── Example 2: TrustModel evaluators in Phoenix experiments ──────────────────
traces_df = px.Client().get_spans_dataframe()

from phoenix.evals import run_evals
results = run_evals(
    dataframe=traces_df,
    evaluators=[
        TrustScoreEvaluator(api_key=os.environ["TRUSTMODEL_API_KEY"]),
        ComplianceEvaluator(framework="HIPAA", api_key=os.environ["TRUSTMODEL_API_KEY"]),
    ],
)
print(results[["TrustScore", "TrustModel HIPAA"]].describe())
