"""Tests a finished download itself with its real model, installed by Engine Hub's own code. Runs on Windows, Linux and macOS.
release_test.py ENGINE_ID HUB_FOLDER WORK_FOLDER MODEL.gguf [PORT]
WORK_FOLDER/ENGINE_ID.json holds the release as GitHub gives it (gh api), with the files next to it. Prints one line of JSON at the end.
Passes only if the checksum is right, the model loads, it answers correctly twice, and it finds the graphics card. Whether it also used a tool is reported, not required."""
import json, os, re, subprocess, sys, time, urllib.request
eid, hub, work, model = sys.argv[1:5]
port = int(sys.argv[5]) if len(sys.argv) > 5 else 18333
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, hub)
import plat, serve_specs
import new_model_engines as N
x = dict(next(e for e in json.load(open(os.path.join(HERE, "..", "engines.json"), encoding="utf-8")) if e["id"] == eid))
x["status"] = {k: "untested" for k in x["status"]}
key = "llamacpp_" + re.sub(r"[^a-z0-9]+", "_", eid)
N.BY_ID[key] = x
out = {"id": eid, "system": N.KEY, "pass": False}
real = N._json


def release(url):
    if "/tags/" not in url:
        return real(url)
    r = json.load(open(os.path.join(work, eid + ".json"), encoding="utf-8"))
    for a in r["assets"]:
        a["browser_download_url"] = "file:///" + os.path.join(work, a["name"]).replace(os.sep, "/").lstrip("/")
    return r


N._json = release
root = os.path.join(os.path.expanduser("~") if N.KEY == "linux" else work, "release_test_engines")
os.makedirs(root, exist_ok=True)
serve_specs.engine_root = lambda: root


def ask(messages, **more):
    body = dict({"messages": messages, "temperature": 0, "max_tokens": 1500}, **more)
    q = urllib.request.Request("http://127.0.0.1:%d/v1/chat/completions" % port, json.dumps(body).encode(), {"Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(q, timeout=1500))
    return r["choices"][0]["message"], r.get("timings") or {}


p, logp = None, os.path.join(root, eid + "_server.txt")
try:
    N.install(key, lambda m: print("  " + m, flush=True))
    dev = subprocess.run([N.program(key), "--list-devices"], capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=300, creationflags=plat.NO_WINDOW, env=dict(os.environ, **({"LD_LIBRARY_PATH": "/usr/lib/wsl/lib"} if N.KEY == "linux" else {})))
    out["cards"] = re.findall(r"(?:CUDA|MTL)\w*: ([^(\n]+?) \(", dev.stdout + dev.stderr)
    s = N.spec(key)({"model": model, "context_k_tokens": 8}, {}, port)
    env = dict(os.environ, **s["env"])
    if os.path.isfile(os.path.join(work, "cards.txt")):      # only these cards, for example 1,0
        env["CUDA_VISIBLE_DEVICES"] = open(os.path.join(work, "cards.txt")).read().strip()
    if N.KEY == "linux":      # WSL: the driver's own files are here
        env["LD_LIBRARY_PATH"] = "/usr/lib/wsl/lib"
    log = open(logp, "w", encoding="utf-8", errors="replace")
    t0 = time.time()
    p = subprocess.Popen(s["args"], cwd=s["cwd"], env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=log, creationflags=plat.NO_WINDOW)
    while True:
        if p.poll() is not None:
            raise RuntimeError("the engine stopped while loading, code %s" % p.returncode)
        if time.time() - t0 > 2400:
            raise RuntimeError("did not load within 40 minutes")
        try:
            if json.load(urllib.request.urlopen("http://127.0.0.1:%d/health" % port, timeout=5)).get("status") == "ok":
                break
        except Exception:
            time.sleep(2)
    out["load_s"] = round(time.time() - t0)
    print("  loaded in %d s" % out["load_s"], flush=True)
    m, t = ask([{"role": "user", "content": "What is 17 + 25? Answer with the number only."}])
    out["sum"] = "42" in (m.get("content") or "")
    m, t = ask([{"role": "user", "content": "Name the capital city of France and of Japan in one short sentence."}])
    out["answer"] = (m.get("content") or "")[-200:]
    out["words"] = "Paris" in out["answer"] and "Tokyo" in out["answer"]
    out["tokens_per_s"] = round(t.get("predicted_per_second") or 0, 1)
    tool = {"type": "function", "function": {"name": "get_weather", "description": "Weather now in a city", "parameters": {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]}}}
    m, t = ask([{"role": "user", "content": "What is the weather in Toronto right now? Use the tool."}], tools=[tool])
    c = m.get("tool_calls") or []
    out["tool"] = bool(c) and c[0]["function"]["name"] == "get_weather" and "toronto" in c[0]["function"]["arguments"].lower()
    out["pass"] = out["sum"] and out["words"] and bool(out["cards"])      # an engine that quietly runs on the processor only does not pass
except Exception as e:
    out["error"] = "%s: %s" % (type(e).__name__, str(e)[:300])
finally:
    if p and p.poll() is None:
        p.terminate()
        try:
            p.wait(30)
        except subprocess.TimeoutExpired:
            p.kill()
if os.path.isfile(logp):
    text = open(logp, encoding="utf-8", errors="replace").read()
    out["offloaded"] = (re.findall(r"offloaded \d+/\d+ layers", text) or [""])[-1]
    out["log_errors"] = [l.strip()[:200] for l in text.splitlines() if re.search(r"error|failed", l, re.I)][:4]
print("RESULT " + json.dumps(out, ensure_ascii=False))
