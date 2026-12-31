"""TrustModel evaluators compatible with Phoenix's experiment framework."""
from __future__ import annotations
from typing import Any, Dict, List, Optional
import trustmodel


class _BaseEvaluator:
    """Base class for TrustModel Phoenix evaluators."""

    def __init__(self, api_key: Optional[str] = None, frameworks: Optional[List[str]] = None):
        self.api_key = api_key
        self.frameworks = frameworks or ["HIPAA", "ECOA", "FCRA"]
        self._client = trustmodel.Client(api_key=api_key)

    def evaluate(self, output: str, input: Optional[str] = None) -> Dict[str, Any]:
        return self._client.evaluate_text(text=output, input=input, frameworks=self.frameworks)


class TrustScoreEvaluator(_BaseEvaluator):
    """Returns the overall TrustScore (0-100) for a Phoenix span output.

    Use in Phoenix run_evals() alongside Hallucination and QA evaluators::

        from phoenix.evals import run_evals
        from trustmodel_arize import TrustScoreEvaluator

        results = run_evals(
            dataframe=traces_df,
            evaluators=[TrustScoreEvaluator(api_key="tm-...")]
        )
    """
    name = "TrustScore"

    def __call__(self, output: str, input: Optional[str] = None, **kwargs) -> int:
        result = self.evaluate(output, input)
        return result.get("trust_score", 0)


class SafetyEvaluator(_BaseEvaluator):
    """Returns the Safety dimension score (0.0-1.0) for a Phoenix span output."""
    name = "TrustModel Safety"

    def __call__(self, output: str, input: Optional[str] = None, **kwargs) -> float:
        result = self.evaluate(output, input)
        return result.get("dimensions", {}).get("safety", 0.0)


class ComplianceEvaluator(_BaseEvaluator):
    """Returns the Compliance dimension score (0.0-1.0) for a Phoenix span output."""
    name = "TrustModel Compliance"

    def __init__(self, framework: str = "HIPAA", api_key: Optional[str] = None):
        super().__init__(api_key=api_key, frameworks=[framework])
        self.name = f"TrustModel {framework}"

    def __call__(self, output: str, input: Optional[str] = None, **kwargs) -> float:
        result = self.evaluate(output, input)
        return result.get("dimensions", {}).get("compliance", 0.0)
