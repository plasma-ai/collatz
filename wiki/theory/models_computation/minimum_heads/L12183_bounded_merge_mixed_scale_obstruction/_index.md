---
name: theory/models_computation/minimum_heads/L12183_bounded_merge_mixed_scale_obstruction
desc: "Deep recurrent shared-divisor pairs admit no contracting pure-scale chain with bounded whole-block merges."
tags: []
sources: []
id: L12183
statement: |
  Let the input alphabet be either {010,0110110} or
  {01110110,01011110}. In a tape product_i 1^d_i R_i suppose both
  alphabet words occur infinitely often, every d_i>=8, and d_i tends
  to infinity. Partition the tape into stretches 1^b_i V_i by grouping
  at most K consecutive whole input blocks, for any fixed finite K.
  There is no pure-scale word-identity chain with fixed reduced positive
  p/q prime to 6, states (e_i,a_i) in Z^2, e_0>=0,
  0<(p/q)3^e_0/2^a_0<1, a_i<=b_i, and 0-starting output words S_i,
  satisfying a_(i+1)=|S_i|-|V_i|,
  e_(i+1)=e_i+O(S_i)-O(V_i)-a_i, and
  D(S_i)=(p/q)3^e_(i+1)D(V_i) for every i.
  Here D(W)=C(W)-3^O(W)+2^|W|. This is a compiler obstruction,
  not an exclusion of positive ordinary sources with those tapes.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T22:33:34Z
updated: 2026-10-29T22:33:34Z
---

# theory/models_computation/minimum_heads/L12183_bounded_merge_mixed_scale_obstruction

[[theory/models_computation/minimum_heads/_index|..]]

[[theory/models_computation/minimum_heads/L12183_bounded_merge_mixed_scale_obstruction/_proof|_proof]]: Derived finite scale graphs and eventual de-merging under exact deep-run hypotheses.

***

Deep recurrent shared-divisor pairs admit no contracting pure-scale chain with bounded whole-block merges.

[[theory/models_computation/minimum_heads/L12183_bounded_merge_mixed_scale_obstruction/_proof|The complete author proof]] states the reductions, native hypotheses and controls.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. [[research/minimum_source_descent/ordinary_heads/evidence/_index|The exact evidence]] checks the finite identities, native histories and derived finite tables used here. From the repository root:

```sh
uv run --no-sync python -O wiki/research/minimum_source_descent/ordinary_heads/evidence/main.py
```

## Roadmap

The stated result is closed at author standing.
[[research/minimum_source_descent/ordinary_heads/_index|The surrounding descent sketch]] retains the unpaid original-clock, actual-admission and ordinary-incidence obligations. E_min9 and H1 DOMAIN remain open.
