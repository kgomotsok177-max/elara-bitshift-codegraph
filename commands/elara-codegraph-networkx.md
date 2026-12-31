---
name: elara-codegraph-networkx
description: >-
  AST → NetworkX → Z3 codegraph: static/runtime call and dataflow layers, orphan and cycle
  certificates, Markov CFG kernel, LRO min-cost on the calling layer. Self-test must fail
  planted orphan, cycle, and extra edge fixtures.
version: "1.0.0"
alwaysApply: false
allowed-tools: Skill(elara-codegraph-networkx)
argument-hint: Path to the code cone, or --self-test
---

# /elara-codegraph-networkx

Load **elara-codegraph-networkx** from this plugin.

Before a product cone, run the engine self-test:

```bash
python skills/elara-codegraph-networkx/engine/cli.py --self-test
```

Install deps once: `pip install -r skills/elara-codegraph-networkx/engine/requirements.txt` and
`npm install` inside `skills/elara-codegraph-networkx/engine/` (acorn for JS).

$ARGUMENTS