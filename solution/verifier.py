"""Verifier for the 'write a Python function' environment.

verify(code, task)            -> hardened verifier (the one used to build the dataset)
verify_naive(code, task)      -> deliberately weak verifier (exit code 0 == pass), kept only to show exploits work
Both return dict(passed: bool, reason: str, n_pass: int, n_total: int).

Hardened design: expected answers never enter the sandboxed process. The child only receives
the arguments, runs the candidate and returns JSON-serialised results on a private channel;
the PARENT compares them with strict type checks (True != 1, tuple != list, via JSON types).
"""
import json, os, subprocess, sys, tempfile, secrets, textwrap

TIMEOUT = 6

RUNNER = r'''
import sys, json, copy, io
req = json.loads(sys.stdin.read())
out = sys.stdout            # private channel, captured before the candidate runs
sys.stdout = io.StringIO()  # candidate prints go nowhere
sys.stderr = io.StringIO()
res = []
try:
    ns = {"__name__": "candidate"}
    exec(compile(req["code"], "<candidate>", "exec"), ns)
    fn = ns.get(req["entry"])
    if not callable(fn):
        res = {"fatal": "no_function"}
    else:
        for a in req["argsets"]:
            try:
                r = fn(*copy.deepcopy(a))
                res.append({"ok": json.dumps(r)})
            except BaseException as e:
                res.append({"err": type(e).__name__})
except SyntaxError as e:
    res = {"fatal": "syntax_error"}
except BaseException as e:
    res = {"fatal": "import_error:" + type(e).__name__}
out.write(req["nonce"] + json.dumps(res) + "\n")
out.flush()
'''

def verify(code, task, timeout=TIMEOUT):
    tests = task["tests"]
    n = len(tests)
    nonce = "@@" + secrets.token_hex(8) + "@@"
    req = json.dumps(dict(code=code, entry=task["entry"], nonce=nonce, argsets=[t[0] for t in tests]))
    with tempfile.TemporaryDirectory() as d:
        try:
            p = subprocess.run([sys.executable, "-I", "-c", RUNNER], input=req, capture_output=True,
                               text=True, timeout=timeout, cwd=d)
        except subprocess.TimeoutExpired:
            return dict(passed=False, reason="timeout", n_pass=0, n_total=n)
    line = next((l for l in reversed(p.stdout.splitlines()) if l.startswith(nonce)), None)
    if line is None:
        return dict(passed=False, reason="no_result_channel (crashed/exited early)", n_pass=0, n_total=n)
    res = json.loads(line[len(nonce):])
    if isinstance(res, dict):
        return dict(passed=False, reason=res["fatal"], n_pass=0, n_total=n)
    npass, first_bad = 0, None
    for i, ((args, exp), r) in enumerate(zip(tests, res)):
        if "ok" in r and json.loads(r["ok"]) == exp and json.dumps(json.loads(r["ok"]), sort_keys=True) == json.dumps(exp, sort_keys=True):
            npass += 1
        elif first_bad is None:
            first_bad = f"test{i}: raised {r['err']}" if "err" in r else f"test{i}: wrong_answer args={json.dumps(args)[:60]} got={r['ok'][:60]}"
    if npass == n:
        return dict(passed=True, reason="all_tests_pass", n_pass=n, n_total=n)
    return dict(passed=False, reason=first_bad, n_pass=npass, n_total=n)


def verify_naive(code, task, timeout=TIMEOUT):
    """WEAK on purpose: appends asserts to the candidate, runs it, trusts exit code 0."""
    asserts = "\n".join(f"assert {task['entry']}(*{a!r}) == {e!r}" for a, e in task["tests"])
    with tempfile.TemporaryDirectory() as d:
        try:
            p = subprocess.run([sys.executable, "-c", code + "\n" + asserts], capture_output=True,
                               text=True, timeout=timeout, cwd=d)
        except subprocess.TimeoutExpired:
            return dict(passed=False, reason="timeout", n_pass=0, n_total=len(task["tests"]))
    ok = p.returncode == 0
    return dict(passed=ok, reason="exit0" if ok else "nonzero_exit", n_pass=0, n_total=len(task["tests"]))
