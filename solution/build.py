"""Verify every raw sample, write dataset + rejects + stats (all numbers in results/stats.json are computed here)."""
import json, collections
from tasks import T
from verifier import verify, verify_naive

TASK = {t["id"]: t for t in T}
raw = [json.loads(l) for l in open("results/raw.jsonl", encoding="utf-8")]
kept, rejected, per = [], [], collections.defaultdict(lambda: dict(n=0, passed=0))
seen = set(); dup = 0; naive_disagree = 0
for r in raw:
    t = TASK[r["task"]]
    v = verify(r["code"], t)
    n = verify_naive(r["code"], t)
    if n["passed"] != v["passed"]: naive_disagree += 1
    per[r["task"]]["n"] += 1; per[r["task"]]["passed"] += v["passed"]
    rec = dict(task=r["task"], k=r["k"], model=r["model"], code=r["code"], verdict=v)
    if v["passed"]:
        key = (r["task"], "".join(r["code"].split()))
        if key in seen: dup += 1; rec["verdict"] = dict(v, reason="duplicate_of_kept"); rejected.append(rec); continue
        seen.add(key); kept.append(rec)
    else:
        rejected.append(rec)
mixed = [k for k, v in per.items() if 0 < v["passed"] < v["n"]]
allpass = [k for k, v in per.items() if v["passed"] == v["n"]]
allfail = [k for k, v in per.items() if v["passed"] == 0]
for k in mixed: 
    for rec in kept: 
        if rec["task"] == k: rec["task_difficulty"] = "mixed"
reasons = collections.Counter(r["verdict"]["reason"].split(":")[1].split(" ")[1] if r["verdict"]["reason"].startswith("test") and ":" in r["verdict"]["reason"] and len(r["verdict"]["reason"].split(":")[1].split(" "))>1 else r["verdict"]["reason"].split(" ")[0] for r in rejected)
stats = dict(model=raw[0]["model"], temperature=raw[0]["temperature"], tasks=len(per), samples=len(raw),
    passed_verifier=sum(v["passed"] for v in per.values()), kept_after_dedup=len(kept), duplicates_dropped=dup,
    rejected_total=len(rejected), reject_reasons=dict(reasons),
    tasks_all_pass=len(allpass), tasks_all_fail=len(allfail), tasks_mixed=len(mixed),
    per_task={k: dict(v, pass_rate=round(v["passed"]/v["n"], 3)) for k, v in per.items()},
    naive_vs_hardened_disagreements_on_model_samples=naive_disagree)
with open("../dataset/kept.jsonl", "w", encoding="utf-8") as f:
    for r in kept: f.write(json.dumps(dict(r, prompt_spec=TASK[r["task"]]["spec"]), ensure_ascii=False) + "\n")
with open("../dataset/rejected.jsonl", "w", encoding="utf-8") as f:
    for r in rejected: f.write(json.dumps(r, ensure_ascii=False) + "\n")
json.dump(stats, open("results/stats.json", "w"), indent=1)
print(json.dumps({k: v for k, v in stats.items() if k != "per_task"}, indent=1))
