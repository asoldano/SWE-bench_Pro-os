import json
import sys
from pathlib import Path

import pandas as pd

if len(sys.argv) != 4:
    raise SystemExit(
        "Usage: python make_eval_csv_from_preds.py "
        "<preds.json> <full_public_csv> <output_csv>"
    )

preds_path = Path(sys.argv[1])
full_csv = Path(sys.argv[2])
out_csv = Path(sys.argv[3])

preds = json.loads(preds_path.read_text())
ids = set(preds.keys())

df = pd.read_csv(full_csv)
df = df[df["instance_id"].isin(ids)]

df.to_csv(out_csv, index=False)

print("rows:", len(df))
if len(df):
    cols = [c for c in ["instance_id", "repo", "repo_language"] if c in df.columns]
    print(df[cols].to_string(index=False))
