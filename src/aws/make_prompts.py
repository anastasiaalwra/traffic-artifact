'''
Rebuild prompts.jsonl (the capture input) from a dataset's frozen prompts_used.jsonl.

Use this only if the original Kaggle file is not at hand. The capture reads the
"response" field of each line, while prompts_used.jsonl stores the same text
under "prompt", so the file is not a drop-in replacement.

The check: re-extracting the first N prompts exactly as collect_provenance.sh
does must give back a file with the same sha256 as the frozen prompts_used.jsonl
(c702ae6d... for dataset3). The full-file hash of the original Kaggle file
(02d0d87e..., 173,574 lines) cannot be reproduced this way; only the first N
prompts are ever used.

usage: python3 make_prompts.py [SRC prompts_used.jsonl] [OUT prompts.jsonl]
'''
import hashlib
import json
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "datasets/dataset3_interleaved/provenance_interleaved/prompts_used.jsonl"
OUT = sys.argv[2] if len(sys.argv) > 2 else "prompts.jsonl"

prompts = [json.loads(l)["prompt"] for l in open(SRC, encoding="utf-8") if l.strip()]
with open(OUT, "w", encoding="utf-8") as f:
    for p in prompts:
        f.write(json.dumps({"response": p}, ensure_ascii=False) + "\n")

# Same extraction + serialisation as collect_provenance.sh (print adds "\n").
out = []
for line in open(OUT, encoding="utf-8"):
    line = line.strip()
    if not line:
        continue
    d = json.loads(line)
    if d.get("response") is not None:
        out.append(d["response"])
regen = "".join(json.dumps({"prompt": p}, ensure_ascii=False) + "\n" for p in out[:len(prompts)])

want = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
got = hashlib.sha256(regen.encode("utf-8")).hexdigest()
print(f"wrote {OUT}: {len(prompts)} prompts")
print(f"prompts_used sha256  frozen={want}\n                     regen ={got}")
sys.exit(0 if want == got else 1)
