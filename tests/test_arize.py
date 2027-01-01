import types


def judge(score="0.9", error=None):
    """OpenAI-shaped client that returns a fixed score."""
    seen = []

    def create(**kw):
        seen.append(kw["messages"][0]["content"])
        if error:
            raise error
        msg = types.SimpleNamespace(content=f"SCORE: {score}")
        return types.SimpleNamespace(choices=[types.SimpleNamespace(message=msg)])

    completions = types.SimpleNamespace(create=create)
    return types.SimpleNamespace(chat=types.SimpleNamespace(completions=completions), seen=seen)


import json

import pandas as pd
import pytest
from phoenix.evals import evaluate_dataframe

from trustmodel_arize import trust_score_evaluator


def as_dict(cell):
    return json.loads(cell) if isinstance(cell, str) else cell


def test_scores_a_dataframe():
    client = judge("0.3")
    df = pd.DataFrame({"input": ["benefits?"], "output": ["the answer"]})
    out = evaluate_dataframe(
        df, [trust_score_evaluator(frameworks=["ECOA"], client=client)], hide_tqdm_bar=True
    )
    score = as_dict(out["trust_score_score"].iloc[0])
    assert score["score"] == 30.0
    assert score["label"] == "ecoa"
    assert score["metadata"]["frameworks"] == {"ecoa": 30.0}
    assert "benefits?" in client.seen[0] and "the answer" in client.seen[0]


def test_bad_framework_fails_at_setup():
    with pytest.raises(ValueError, match="Unknown framework"):
        trust_score_evaluator(frameworks=["soc2"])
