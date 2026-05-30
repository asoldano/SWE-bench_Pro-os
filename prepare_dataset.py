from datasets import load_dataset
import json

ds = load_dataset("ScaleAI/SWE-bench_Pro", split="test")

# CSV per evaluator
ds.to_pandas().to_csv("swe_bench_pro_public.csv", index=False)

# Gold patches per testare che l'evaluator funzioni
gold = []
for row in ds:
    gold.append({
        "instance_id": row["instance_id"],
        "patch": row["patch"],
        "prefix": "gold"
    })

with open("gold_patches.json", "w") as f:
    json.dump(gold, f, indent=2)

print(f"Saved {len(ds)} instances")
