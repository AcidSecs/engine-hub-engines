"""Writes Engine Hub's new_model_list.py: only the engines that were tested on at least one system. make_hub_list.py PATH_OF_new_model_list.py"""
import json, sys
E = [x for x in json.load(open("engines.json", encoding="utf-8")) if any(str(v).lower().startswith("tested") for v in x["status"].values())]
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write('"""Made by tools/make_hub_list.py of github.com/AcidSecs/engine-hub-engines from its engines.json. Do not edit by hand."""\nLIST = ' + json.dumps(E, indent=1, ensure_ascii=False) + "\n")
print(len(E), "engines")
