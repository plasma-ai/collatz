---
name: theory/models_computation/L12009_incoming_odd_root_coordinates
title: "Exact incoming odd-root coordinates for unit ranks"
desc: "An explicit native root and odd clock conjugate the even-unit graph to a weighted root graph; height and odd-clock features alone fail."
tags: []
sources: []
id: "L12009"
statement: "For positive ternary units the explicit A in the proof is the least unit predecessor along consecutive actual odd steps, with the halt guard. Its root domain is r=1 mod3 or r=5 mod9 or r=2. With J(1)=0, J(x)=v2(x+1) for x>1 and E the terminal even state, E bijects nonterminal roots with even units and A is its inverse. A natural F on roots gives S(x)=F(A(x))+J(x) paying every unit edge exactly when F(r)>=F(A(E(r)/2))+1+J(E(r)/2) at every r>1. Existence of such a total natural F is equivalent to C. No F depending only on (bitlen(r),J(r)) can pay: the actual root edge 187->211 has cost 3 and equal features (8,2)."
status: proved
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:25:08Z
---

# Exact incoming odd-root coordinates for unit ranks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12009_incoming_odd_root_coordinates/_proof|_proof]]: An explicit native root and odd clock conjugate the even-unit graph to a weighted root graph; height and odd-clock features alone fail.

***

**Statement.** For positive ternary units the explicit A in the proof is the least unit predecessor along consecutive actual odd steps, with the halt guard. Its root domain is r=1 mod3 or r=5 mod9 or r=2. With J(1)=0, J(x)=v2(x+1) for x>1 and E the terminal even state, E bijects nonterminal roots with even units and A is its inverse. A natural F on roots gives S(x)=F(A(x))+J(x) paying every unit edge exactly when F(r)>=F(A(E(r)/2))+1+J(E(r)/2) at every r>1. Existence of such a total natural F is equivalent to C. No F depending only on (bitlen(r),J(r)) can pay: the actual root edge 187->211 has cost 3 and equal features (8,2).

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
