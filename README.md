# LLM JSON Pointer Extraction Workbench

**GOVIND AI LABS — Govind Singh Kushwah**

Resolve explicit JSON Pointer paths against fictional structured model responses and report missing paths.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

JSON Pointer string form only (not URI fragments); escape ~0 and ~1. Missing path is distinct from null. No arbitrary code or expressions; limits pointer count and depth. Use synthetic data only.

## Research Context and Attribution

- [ollama/ollama](https://github.com/ollama/ollama) — register #59, reported license: MIT; research reference only.
- [interviewflowai/interviewflowai-mcp](https://github.com/interviewflowai/interviewflowai-mcp) — register #118, reported license: MIT; research reference only.

Independently written with AI assistance. No upstream source, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
