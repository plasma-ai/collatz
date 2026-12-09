---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/defect_word_supply_classification/evidence
desc: |
  Deterministic obstruction-confirming probe for the dead lead:
  independent rebuild of the A,K <= 12 census with the vacuity
  measurement and null control at the 27 witness conductors, the
  exact rung-domain occupancy at the small rungs, and discrete-log
  surjectivity certifications at the five large rungs including the
  fully factored (149,94). Exit 0 iff every leg's internal
  consistency checks pass; coverage and occupancy are printed,
  never gated.
tags: []
sources: []
created: 2026-07-29T20:40:00Z
updated: 2026-12-09T06:13:26Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/defect_word_supply_classification/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/defect_word_supply_classification/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/defect_word_supply_classification/evidence/main.py|main.py]]: ...

***

## The four legs

1. `util/vacuity_control.py` — the independent census rebuild (written from
   the stated rules, not from the authoring driver): 144 ordered cells,
   136 retained conductors, 1,126 nonprincipal ⟨2⟩-coset minima under
   `8mI < D`, 317 box-unplanted at 27 conductors, first witness `m = 35`
   at `D = 18659`, `I = 18`; then the vacuity measurement and null control
   — pooled depth-≤3 supply occupies ALL ⟨2,3⟩-cosets at 27/27 witness
   conductors, small targets covered 888/888, **non-target minima covered
   1097/1097 at the identical rate**, witnesses 317/317.
2. `util/rung_domain_probe.py` — L568's recursive domain, exact O(D)
   ⟨2⟩-coset partition at the rungs with `D < 10^7`: pooled supply
   surjective at depth 0, 0, 1, 1 — no discriminating power at the
   testable rungs either.
3. `util/certified_surjectivity.py` — discrete-log certification
   (Pohlig–Hellman + BSGS, every dlog pow-verified, quotient labels via
   the diagonalized relation lattice, rotation labels by the exact mod-D
   transport) at (19,12), (27,17), (46,29), (65,41), (84,53): surjective
   at depth 1, 1, 2, 2, 1; `I` reconfirmed = 4, 4, 48, 112, 32
   independently of the φ/ord route.
4. `util/certified_surjectivity_149_94.py` — the deepest rung, from the
   full factorization `2^149 − 3^94 = 7^3·30809·1765553·1009273943·
   353617911534038093791` (verified in-run; not squarefree): `I = 1920`,
   occupancy curve 4 → 536 → 1920/1920 — surjective at depth 2.

## Invocation

```sh
uv run --no-sync python wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/defect_word_supply_classification/evidence/main.py
```

Stdlib only, deterministic, single-threaded; measured runtime on the
repository host is a few minutes (the O(D) partition at `D = 5,077,565`
and the discrete-log legs dominate). Exit 0 iff all four legs exit 0.

## What this cannot establish

A passing run confirms the obstruction — the coverage predicate's vacuity
on the tested terrain. It proves no statement about untested predicates
(e.g. depth-stratified comparisons), no windowed minimum bound in either
direction, and no tier above author-recorded.
