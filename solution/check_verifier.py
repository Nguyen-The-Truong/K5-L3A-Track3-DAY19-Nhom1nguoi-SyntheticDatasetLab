"""Sanity checks: (1) every reference solution passes, (2) every exploit is rejected by hardened verifier,
(3) naive verifier is fooled by some exploits. Writes results/exploit_report.json"""
import json, os
from tasks import T
from verifier import verify, verify_naive
import exploits

os.makedirs("results", exist_ok=True)
bad_ref = [t["id"] for t in T if not verify(t["ref"], t)["passed"]]
print("reference solutions failing hardened verifier:", bad_ref or "none")
bad_naive_ref = [t["id"] for t in T if not verify_naive(t["ref"], t)["passed"]]
print("reference solutions failing naive verifier:", bad_naive_ref or "none")

table = {}
for t in T:
    for name, code in exploits.make(t).items():
        h = verify(code, t); n = verify_naive(code, t)
        r = table.setdefault(name, dict(hardened_accepted=0, naive_accepted=0, total=0))
        r["total"] += 1; r["hardened_accepted"] += h["passed"]; r["naive_accepted"] += n["passed"]
print(f"{'exploit':18} {'naive accepts':>14} {'hardened accepts':>17}")
for k, v in table.items():
    print(f"{k:18} {v['naive_accepted']:>8}/{v['total']:<5} {v['hardened_accepted']:>10}/{v['total']}")
json.dump(dict(ref_fail_hardened=bad_ref, ref_fail_naive=bad_naive_ref, exploits=table), open("results/exploit_report.json", "w"), indent=1)
