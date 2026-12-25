"""Regenerate the static demo data from the repository root."""
import json
from pathlib import Path
import pandas as pd
from app import evaluate
cases = pd.read_csv("cases.csv")
results = []
for step in range(21):
    result = evaluate(cases, step/20)
    results.append([[int(r) if pd.notna(r) else 0, doc]
                    for r,doc in zip(result["rank"],result.retrieved)])
payload = dict(cases=cases.values.tolist(),results=results)
Path("docs/data.js").write_text("const lab="+json.dumps(payload,allow_nan=False)+";", encoding="utf8")
