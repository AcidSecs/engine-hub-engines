"""Sets the status of an engine, rewrites the table and the release text, and makes its release public. publish_engine.py ID linux="..." windows="..." macos="..."  Then commit and push."""
import json, os, subprocess, sys, tempfile
Q = "AcidSecs/engine-hub-engines"
eid, new = sys.argv[1], dict(a.split("=", 1) for a in sys.argv[2:])
E = json.load(open("engines.json", encoding="utf-8"))
x = next(e for e in E if e["id"] == eid)
assert set(new) <= {"linux", "windows", "macos"}
x["status"].update(new)
json.dump(E, open("engines.json", "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False)
subprocess.run([sys.executable, "-X", "utf8", "tools/make_readme.py"], check=True)
notes = os.path.join(tempfile.gettempdir(), eid + "_notes.md")
open(notes, "w", encoding="utf-8").write(subprocess.run([sys.executable, "-X", "utf8", "tools/about.py", eid], capture_output=True, text=True, encoding="utf-8", check=True).stdout)
public = any(v.lower().startswith("tested") for v in x["status"].values())
print(subprocess.run(["gh", "release", "edit", x["release"], "-R", Q, "--notes-file", notes, "--target", "main"] + (["--draft=false"] if public else []), capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout, x["status"])
