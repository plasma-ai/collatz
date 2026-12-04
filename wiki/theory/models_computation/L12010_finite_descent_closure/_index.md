---
name: theory/models_computation/L12010_finite_descent_closure
title: "Finite descent closure and the scope of scalar comparison"
desc: "A total finite descent recursion pays globally exactly under its glide-window hypothesis; conditional scalar comparisons are not construction barriers."
tags: []
sources: []
id: "L12010"
statement: "For any total computable natural window W, the recursion F^W(1)=0 and F^W(x)=tau(x)+F^W(T^tau(x)x) when the first strict descent tau(x)<=W(x), otherwise zero, is total and natural. It pays every halted shortcut edge exactly when tau(x)<=W(x) for every x>1. If a global natural scalar rank S has a total computable envelope B>=S, then the latter condition holds for B and F^B pays. This conditional statement is neither a pointwise universality claim nor a coordinatewise path-length bound for finite natural lexicographic tuples."
status: proved
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:25:08Z
---

# Finite descent closure and the scope of scalar comparison

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12010_finite_descent_closure/_proof|_proof]]: A total finite descent recursion pays globally exactly under its glide-window hypothesis; conditional scalar comparisons are not construction barriers.

***

**Statement.** For any total computable natural window W, the recursion F^W(1)=0 and F^W(x)=tau(x)+F^W(T^tau(x)x) when the first strict descent tau(x)<=W(x), otherwise zero, is total and natural. It pays every halted shortcut edge exactly when tau(x)<=W(x) for every x>1. If a global natural scalar rank S has a total computable envelope B>=S, then the latter condition holds for B and F^B pays. This conditional statement is neither a pointwise universality claim nor a coordinatewise path-length bound for finite natural lexicographic tuples.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite checks have no independent examination or Lean verification.
No global payment or proof of the Collatz conjecture is asserted.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/evidence/main.py
```

The default check includes the complete declared finite base; `--quick`
omits that base and is not evidence for its coverage. Infinite conclusions
use the written arguments. All checks remain active under `python -O`.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/source_ordered/_index|source-ordered research sketch]]
retains the unbounded coverage, compatible payment and separate block gaps.
