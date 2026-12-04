---
name: theory/models_computation/L9928_window_block_prefix_bounds
title: "Three conditional bounds on native block prefixes"
desc: "Global quadratic-window core payment would bound the lengths of three native block languages by explicit quadratic source-height bounds."
tags: []
sources: []
id: "L9928"
statement: "If the F_2 of L9927 pays every odd-unit core edge, then a literal prefix of B complete blocks from an odd positive ternary unit m has B<=floor(2h(m)^2/7)+2 for {1101110,1110110}, B<=floor(2h(m)^2/3)+8 for {110,101}, and B<=floor(2h(m)^2/11)+37 for {11110111000,11110110100}. More generally, the proof gives a finite-prefix refutation criterion: for window length N and the respective (ell,s)=(7,3),(3,9),(11,38), a compatible prefix of at least floor(N/ell)+s blocks contains an unpaid core edge for any function on odd units whose source value is V_N(m) and whose value at the last block boundary is at least phi of that boundary. These are conditional bounds, not independent exclusion or floor theorems."
status: "proved"
tier: 0
depends_on: ["L9927"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# Three conditional bounds on native block prefixes

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9928_window_block_prefix_bounds/_proof|_proof]]: Global quadratic-window core payment would bound the lengths of three native block languages by explicit quadratic source-height bounds.

***

**Statement.** If the F_2 of L9927 pays every odd-unit core edge, then a literal prefix of B complete blocks from an odd positive ternary unit m has B<=floor(2h(m)^2/7)+2 for {1101110,1110110}, B<=floor(2h(m)^2/3)+8 for {110,101}, and B<=floor(2h(m)^2/11)+37 for {11110111000,11110110100}. More generally, the proof gives a finite-prefix refutation criterion: for window length N and the respective (ell,s)=(7,3),(3,9),(11,38), a compatible prefix of at least floor(N/ell)+s blocks contains an unpaid core edge for any function on odd units whose source value is V_N(m) and whose value at the last block boundary is at least phi of that boundary. These are conditional bounds, not independent exclusion or floor theorems.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite checks have not received independent examination or Lean verification.
The stated scopes do not assert a solution of the Collatz conjecture.

**Dependency roles.** [[theory/models_computation/L9927_quadratic_window_core_reserve/_index|L9927 supplies the actual finite-window value, its height-square lower bound and conditional weighted-payment criterion]].

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/finite_windows/evidence/main.py
```

The evidence uses exact integers and rational arithmetic and retains its
checks under `python -O`. Finite first tests are not an all-input certificate.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/finite_windows/_index|research sketch preserves the distinct all-input construction gap]].
