"""Gets the exact source of one engine into the folder source, checks the commit and puts our patch on it."""
import json, subprocess, sys
x = next(x for x in json.load(open("engines.json", encoding="utf-8")) if x["id"] == sys.argv[1])
run = lambda *a, **k: subprocess.run(a, check=True, **k)
run("git", "init", "-q", "source")
run("git", "-C", "source", "fetch", "-q", "--depth", "1", x["source"], x["commit"])
run("git", "-C", "source", "checkout", "-q", "FETCH_HEAD")
have = subprocess.run(["git", "-C", "source", "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
if have != x["commit"]:
    raise SystemExit("wrong commit: " + have)
if x["patch"]:
    run("git", "-C", "source", "apply", "--ignore-whitespace", "../patches/" + x["patch"])
print("source of", x["name"], have, "patch:", x["patch"] or "none")
