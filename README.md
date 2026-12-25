# Engine Hub Engines

Ready-made, free downloads of [llama.cpp](https://github.com/ggml-org/llama.cpp) for brand-new AI models that the main llama.cpp cannot run yet.

When a new model comes out, its support in llama.cpp often starts as a proposal or in the model maker's own copy. Until it is accepted, everyone has to build it from source. This page does that step for you. The same engines can be installed from [Engine Hub](https://github.com/AcidSecs/engine-hub).

**We did not write these engines.** llama.cpp and the code for each model were written by the people named below. We build them, test them, and sometimes change a few lines so that they work on another system. Every change is in the folder `patches`.

## Engines

<!-- table -->
<!-- /table -->

"Tested" means that we ran the download itself with the real model. "Untested" means that it was built and its program starts, but nobody here has run the model on that system yet. Please tell us in Issues if it works for you.

An engine is published only after it has run its model properly on at least one system. When the main llama.cpp supports a model, use the main llama.cpp instead.

## What we changed

<!-- changes -->
<!-- /changes -->

## How to use one

1. Open [Releases](../../releases) and download the file for your system.
2. Unpack it.
3. For an NVIDIA card, also get the CUDA 13 runtime files from the [llama.cpp releases](https://github.com/ggml-org/llama.cpp/releases) (`cudart-llama-bin-win-cuda-13.5-x64.zip` for Windows, `cudart-llama-...-ubuntu-cuda-13.5-x64.tar.gz` for Linux) and unpack them next to `llama-server`. Without them it runs on the processor only.
4. Start it: `llama-server -m MODEL.gguf --host 127.0.0.1 --port 8080 --jinja`

The programs are not code-signed. On macOS, run `xattr -dr com.apple.quarantine llama-server` once in the unpacked folder if macOS refuses to start it.

## Safety

Every download is built by GitHub from the exact source that is written in [engines.json](engines.json); you can follow each build under Actions. A new model can still obey orders that a stranger hid in a web page or a mail, so be careful when you give it tools. [Engine Hub](https://github.com/AcidSecs/engine-hub) has Stranger Shield for that.

## Credits and licence

llama.cpp is made by Georgi Gerganov and the ggml/llama.cpp authors. The code for each model is made by the people in the table. All of it is under the [MIT licence](LICENSE), and so are our changes and the files on this page. This is an unofficial project: the authors above are not involved in it and do not support these builds. If you are one of them and want something changed or removed, open an issue.
