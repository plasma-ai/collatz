---
name: theory/models_computation/L9929_level_exit_reserve
title: "A total level-exit reserve and its exact payment criterion"
desc: "Finite level searches give a total natural reserve; global payment is exactly height capture plus absence of nonterminal cycles."
tags: []
sources: []
id: "L9929"
statement: "Let T be the positive shortcut 3x+1 map halted at 1, h=bitlen, and N a total computable nonnegative integer window on x>=2. Let Lambda(x) be the greatest orbit height through N(x) steps or the first halt, and let G(x) be the first t in [1,2^Lambda(x)] at which the orbit halts or its Lambda changes, with fallback 2^Lambda(x). Set S(1)=0 and S(x)=2^Lambda(x)+G(x). Then S is total, 2^h(x)<S(x)<=2^(Lambda(x)+1), and S(x)>=S(Tx)+1 at every x>1 if and only if every orbit height is captured in its source window and there is no positive T-cycle avoiding 1. Global payment implies sigma(x)<=2^Lambda(x)-2<=2^(h(x)+N(x))-2. If every orbit from x stays below 2^g(h(x)) and N(x)>=2^g(h(x)), height capture follows without assuming termination or cycle exclusion. No global payment is established for N(x)=4^(h(x)^2)."
status: proved
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:00:56Z
---

# A total level-exit reserve and its exact payment criterion

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9929_level_exit_reserve/_proof|_proof]]: Finite level searches give a total natural reserve; global payment is exactly height capture plus absence of nonterminal cycles.

***

**Statement.** Let T be the positive shortcut 3x+1 map halted at 1, h=bitlen, and N a total computable nonnegative integer window on x>=2. Let Lambda(x) be the greatest orbit height through N(x) steps or the first halt, and let G(x) be the first t in [1,2^Lambda(x)] at which the orbit halts or its Lambda changes, with fallback 2^Lambda(x). Set S(1)=0 and S(x)=2^Lambda(x)+G(x). Then S is total, 2^h(x)<S(x)<=2^(Lambda(x)+1), and S(x)>=S(Tx)+1 at every x>1 if and only if every orbit height is captured in its source window and there is no positive T-cycle avoiding 1. Global payment implies sigma(x)<=2^Lambda(x)-2<=2^(h(x)+N(x))-2. If every orbit from x stays below 2^g(h(x)) and N(x)>=2^g(h(x)), height capture follows without assuming termination or cycle exclusion. No global payment is established for N(x)=4^(h(x)^2).

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
finite checks have no independent examination or Lean verification.
This statement does not prove the Collatz conjecture.

**How to verify.** Read the proof, including its dependency scope,
and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/evidence/main.py
```

The checks use exact integers and rational arithmetic and remain active
under `python -O`. Infinite conclusions use the written proofs, not
finite testing. The published theorem used by L9931 is an explicit
external premise, not verified by this evidence.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/_index|research sketch retains the all-input payment gap and separate block obligations]].
