"""Prints the engines to build as JSON for the build matrix."""
import json, sys
want = sys.argv[1]
e = [{"id": x["id"], "release": x["release"]} for x in json.load(open("engines.json", encoding="utf-8")) if want in ("all", x["id"])]
if not e:
    raise SystemExit("no engine called " + want)
print(json.dumps(e))
