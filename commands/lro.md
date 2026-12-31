---
name: lro
description: >-
  Run the integer LRO bitshift stack (oracle, send-score encode_ns+80*bytes, witness).
  Use when the user types /lro, /lro-bitshift, or asks to debug or cut LRO search.
version: "1.0.0"
alwaysApply: false
allowed-tools: Skill(lro-bitshift-optimisation-rust)
argument-hint: What to measure or cut (search_ns, send covering, density, gzip floor)
---

# /lro

Load **lro-bitshift-optimisation-rust** from this plugin. See also **elara-codegraph-networkx**
for NetworkX+Z3 graph certificates on the same cone.

Do not confirm formal LRO Phase-2 verification in the same turn a lock is requested.

$ARGUMENTS