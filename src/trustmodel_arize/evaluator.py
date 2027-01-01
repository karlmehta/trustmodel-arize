"""Evaluator for phoenix.evals."""
from __future__ import annotations

from typing import Any, Sequence

from phoenix.evals import Evaluator, Score, create_evaluator
from trustmodel_evals import Compliance, score_text


def trust_score_evaluator(frameworks: Sequence[str] = (), **scorer_options: Any) -> Evaluator:
    """Return an evaluator for ``evaluate_dataframe``.

    Reads the ``input`` and ``output`` columns. The score is 0-100; dimension
    and framework scores are in its metadata, flagged frameworks in its label.
    """
    for name in frameworks:  # fail at setup, not per row
        Compliance(framework=name)

    @create_evaluator(name="trust_score", kind="llm")
    def trust_score(input: str, output: str) -> Score:
        result = score_text(output, input=input, frameworks=frameworks, **scorer_options)
        return Score(
            name="trust_score",
            score=result["trust_score"],
            label=", ".join(result["flags"]) or "no flags",
            metadata={"dimensions": result["dimensions"], "frameworks": result["frameworks"]},
            kind="llm",
        )

    return trust_score
