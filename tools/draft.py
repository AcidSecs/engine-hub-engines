"""Makes a draft release for each engine that has none. A draft is not public."""
import json, subprocess, sys
want, repo, sha = sys.argv[1:4]
for x in json.load(open("engines.json", encoding="utf-8")):
    if want not in ("all", x["id"]):
        continue
    if subprocess.run(["gh", "release", "view", x["release"], "-R", repo], capture_output=True).returncode == 0:
        continue
    notes = subprocess.run([sys.executable, "tools/about.py", x["id"]], capture_output=True, text=True, check=True).stdout
    subprocess.run(["gh", "release", "create", x["release"], "-R", repo, "--target", sha, "--draft", "--title", x["name"], "--notes", notes], check=True)
