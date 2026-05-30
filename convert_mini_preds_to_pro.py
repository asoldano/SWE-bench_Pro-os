import json
import sys
from pathlib import Path

inp = Path(sys.argv[1])
out = Path(sys.argv[2])
prefix = sys.argv[3] if len(sys.argv) > 3 else "local_model"

data = json.loads(inp.read_text())

rows = []
for instance_id, rec in data.items():
    patch = rec.get("model_patch") or rec.get("patch") or ""
    rows.append({
        "instance_id": instance_id,
        "patch": patch,
        "prefix": prefix,
    })

out.write_text(json.dumps(rows, indent=2))
print(f"Wrote {len(rows)} patches to {out}")
