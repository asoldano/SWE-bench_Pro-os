import json
import sys

if len(sys.argv) != 3:
    raise SystemExit("Usage: python print_gold_patch.py <gold_patches.json> <instance_id>")

gold_path = sys.argv[1]
iid = sys.argv[2]

with open(gold_path) as f:
    gold = json.load(f)

for p in gold:
    if p["instance_id"] == iid:
        print(p["patch"])
        break
else:
    raise SystemExit(f"Instance not found: {iid}")
