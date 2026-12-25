"""The text file that goes into every download, and the text of the release."""
import json, sys
x = next(x for x in json.load(open("engines.json", encoding="utf-8")) if x["id"] == sys.argv[1])
OS = {"linux": "Linux (NVIDIA card)", "windows": "Windows (NVIDIA card)", "macos": "macOS (Apple Silicon)"}
print("""%s

What it is: llama.cpp with support for one new model, %s. That support is not in the main llama.cpp yet.

Who made it:
- llama.cpp: Georgi Gerganov and the ggml/llama.cpp authors, https://github.com/ggml-org/llama.cpp (MIT licence)
- The code for this model: %s, %s
- The model: %s

Exact source: %s, commit %s
Our changes: %s

This is an unofficial build. The authors above did not make it and do not support it, so please report problems with it here, not to them.

Tested with the real model:""" % (x["name"], x["model"], x["model_code_by"], x["pull_request"] or x["source"] + "/tree/" + x["ref"], x["model_page"], x["source"], x["commit"], x["our_changes"]))
for k, v in x["status"].items():
    print("- %s: %s" % (OS[k], v))
print("""
What you need: a processor with AVX2 (Linux and Windows). For an NVIDIA card also the CUDA 13 runtime files: "cudart-llama-bin-win-cuda-13.5-x64.zip" (Windows) or
"cudart-llama-...-ubuntu-cuda-13.5-x64.tar.gz" (Linux) from the llama.cpp releases, unpacked next to llama-server. Without them it runs on the processor only.

Start it: llama-server -m MODEL.gguf --host 127.0.0.1 --port 8080 --jinja""")
