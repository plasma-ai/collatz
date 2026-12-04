---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/evidence
desc: "Exact complete splice cells, conductor controls, trace and seam weights, joint contents and endpoint collisions."
tags: []
sources: []
created: 2026-10-27T19:49:07Z
updated: 2026-10-27T20:20:44Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/evidence/main.py`.
The default and `--quick` run the same full finite check, normally within a
few seconds. All arithmetic is integral or rational. The local helpers use
`inverse_digits/evidence/util/exact.py` for exact positive cycle enumeration
and `canonical_phase/evidence/assets/inputs.json` for W1016/W2337. Other
inputs are the explicit cells and witnesses in the code and owning page.
The seam checks also read the five coprime and five native fixtures from
`inverse_digits/evidence/assets/inputs.json`. All paths resolve from the
retained helper location; no private scratch input is required.

The entry point recomputes all five splice cells, eight unit parity cells,
all normalized size controls, complete weighted cycle cells, every Taylor
coefficient on those changed-forcing cycles, six dyadic trace levels, both
rational controls and five native control cycles. It independently checks the
reported count table and endpoint collision against the fresh computations.
Disposable JSON outputs go under `output/`; no cached success is a premise.

These are author checks of finite domains and exact identities. The proofs
and limitations are on the owning page. No finite empty unit cell proves a
hypothetical-source implication, and no independent verification tier is
claimed. The minimum-bound enumeration's completeness argument is retained
in the sibling inverse-digit quotient-controls page.

The seam helper recomputes all four full/half cells at $(t,a,d)$ equal to
$(3,5,1),(3,5,59),(4,7,1),(4,7,11)$, including all cyclic cuts and the
30/8 nonconstant-absolute-height root counts. It checks the joint-content
formulas of L2851, both affine recurrences, the exact small-cell and coprime
content tables, the per-step ratio witnesses, rational cancellation versus
vertex inversion, and valuation stripping for each of $D,M,DM$. It also
checks the two rational controls' conductor-unit counts, the regularizer
and its derivative cancellation, an actual fixed word at the standard unit
cycle, and the native controls' primitive totals and repeated zero seams.
The complete half cells of the five named coprime controls are empty by
the same minimum-bound enumeration. The helper writes only disposable
`output/seams.json`; the theorem's proof and the unproved supplier remain
distinct from this finite coverage.
