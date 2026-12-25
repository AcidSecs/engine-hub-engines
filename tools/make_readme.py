"""Writes the table in README.md from engines.json. Run it after a status changed."""
import json, re
E = json.load(open("engines.json", encoding="utf-8"))
row = lambda x: "| **%s** | [%s](%s) | %s ([source](%s)) | %s | %s | %s |" % (x["name"], x["model"], x["model_page"], x["model_code_by"], x["pull_request"] or x["source"] + "/tree/" + x["ref"], x["status"]["linux"], x["status"]["windows"], x["status"]["macos"])
t = "| Engine | For the model | Model code written by | Linux | Windows | macOS |\n|---|---|---|---|---|---|\n" + "\n".join(map(row, E))
c = "\n".join("- **%s:** %s Why it is here: %s%s" % (x["name"], x["our_changes"], x["why"], " ([patch](patches/%s))" % x["patch"] if x["patch"] else "") for x in E)
s = open("README.md", encoding="utf-8").read()
s = re.sub(r"(<!-- table -->\n).*?(\n<!-- /table -->)", lambda m: m.group(1) + t + m.group(2), s, flags=re.S)
s = re.sub(r"(<!-- changes -->\n).*?(\n<!-- /changes -->)", lambda m: m.group(1) + c + m.group(2), s, flags=re.S)
open("README.md", "w", encoding="utf-8", newline="\n").write(s)
