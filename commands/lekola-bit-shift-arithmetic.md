---
name: lekola-bit-shift-arithmetic
description: >-
  Use FIRST when designing or changing a forward-path kernel, optimizer step, attention,
  matmul/GEMM, or numeric routine: under the Lekola log-space contract every op is an
  INT64 shift or add, no float libcalls. Routes to existing kernels.
version: "1.1.2"
alwaysApply: false
allowed-tools: Skill(lekola-bit-shift-arithmetic)
argument-hint: What kernel or numeric path to design or audit
---

# /lekola-bit-shift-arithmetic

Load **lekola-bit-shift-arithmetic** from this plugin and follow its `SKILL.md`.
Companion detail lives in `HANDOFF.md` in the same skill folder.

$ARGUMENTS