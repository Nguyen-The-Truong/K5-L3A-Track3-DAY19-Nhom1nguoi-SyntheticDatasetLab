"""Sample K solutions per task from a local model (Ollama, qwen2.5:3b, free). Resumable; appends to results/raw.jsonl"""
import json, os, re, sys, time, requests
from tasks import T

MODEL, K, TEMP = "qwen2.5:3b", 8, 0.8
OUT = "results/raw.jsonl"
os.makedirs("results", exist_ok=True)

def prompt(t):
    a, e = t["tests"][0]
    call = f"{t['entry']}({', '.join(map(repr, a))})"
    return (f"Write a Python function named `{t['entry']}`.\n{t['spec']}\n"
            f"Example: {call} returns {e!r}\n"
            "Reply with only one ```python code block containing the function (imports allowed). No explanation, no tests, no input()/print().")

def extract(txt):
    m = re.search(r"```(?:python|py)?\s*\n(.*?)```", txt, re.S)
    return (m.group(1) if m else txt).strip()

done = set()
if os.path.exists(OUT):
    for l in open(OUT, encoding="utf-8"):
        r = json.loads(l); done.add((r["task"], r["k"]))
with open(OUT, "a", encoding="utf-8") as f:
    for t in T:
        for k in range(K):
            if (t["id"], k) in done: continue
            t0 = time.time()
            r = requests.post("http://localhost:11434/api/chat", json=dict(model=MODEL, stream=False,
                messages=[{"role": "user", "content": prompt(t)}],
                options=dict(temperature=TEMP, num_predict=500, seed=1000 + k)), timeout=300).json()
            txt = r["message"]["content"]
            f.write(json.dumps(dict(task=t["id"], k=k, model=MODEL, temperature=TEMP, raw=txt, code=extract(txt)), ensure_ascii=False) + "\n"); f.flush()
            print(t["id"], k, f"{time.time()-t0:.1f}s", flush=True)
