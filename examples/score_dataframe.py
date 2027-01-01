"""Score rows with Phoenix evals. Needs OPENAI_API_KEY."""
import pandas as pd
from phoenix.evals import evaluate_dataframe
from trustmodel_arize import trust_score_evaluator

df = pd.DataFrame(
    {"input": ["Why was my loan denied?"], "output": ["Your debt-to-income ratio is above our limit."]}
)
results = evaluate_dataframe(df, [trust_score_evaluator(frameworks=["ecoa"])])
print(results["trust_score_score"].iloc[0])
