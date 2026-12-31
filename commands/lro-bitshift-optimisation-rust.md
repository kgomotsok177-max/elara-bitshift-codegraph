---
name: lro-bitshift-optimisation-rust
description: >-
  Integer LRO bitshift stack: oracle decode(encode(x))==x, send-score encode_ns+80*bytes,
  witness JSON. Pair with elara-codegraph-networkx for graph proofs and profiling.
version: "1.0.0"
alwaysApply: false
allowed-tools: Skill(lro-bitshift-optimisation-rust)
argument-hint: Product path and what to beat (gzip-9, search_ns, send covering)
---

# /lro-bitshift-optimisation-rust

Alias of `/lro`. Load **lro-bitshift-optimisation-rust** from this plugin.

Oracle `decode(encode(x)) == x` before any speed claim. Send-score is `encode_ns + 80 * stored_bytes`.
100 GB/s is TARGET, not measured. ~480k× is a CFD profile-path figure, not a compression ratio.

$ARGUMENTS