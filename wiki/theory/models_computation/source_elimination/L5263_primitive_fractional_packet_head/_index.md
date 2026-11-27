---
name: theory/models_computation/source_elimination/L5263_primitive_fractional_packet_head
desc: "A fixed 56-letter fractional head pays the original rank on an explicit ternary progression and has quotient cochain cost thirteen."
tags: []
sources: []
id: L5263
statement: >-
  Let T,pi,Q,rho and L have the positive-core meanings defined in the proof. Set D=3^33=5559060566555523, N=31225341618187427 and W=OOOOOEOOEEOOEOOOOOEOOOOEOEOOEOOEOEEOOOOOEEOOOOEEEEEOOOEE. For every l>=1, B=3l+1 and positive odd C with 2^(B+52)*C=N mod D, define n=2^B*C-5 and p=(2^(B+52)*C-N)/D. Then n and p are positive odd integers, 3|n, the actual words OOEO from n and W from p meet at clocks 4 and 56, W has 36 odd letters, and rho(pi(p))<=p+1<8(n+1)/9. For l>=2 none of the original values at clocks 0 through 4 pays its original rank, Q(pi(n))=Q^12(pi(p)), and the corresponding signed cochain has norm at most 13. Every l has infinitely many compatible positive odd C; at l=3 the family contains C=1175, n=1203195, p=974751 and meeting 2030393. For this original, exhaustive resolved smaller-canonical-source orbits reach no literal original state at clocks 0,1,2,3; exactly the canonical starts 900511,974751,1200681 reach the clock-4 target, with respective first-hit clock/odd-count pairs (86,55),(56,36),(88,56). The minimum is asserted only among canonical representatives reaching that literal target. No universal guard selection is asserted.
status: proved
tier: 0
depends_on: [L5150, L5250, L5261]
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:13:59Z
---

# theory/models_computation/source_elimination/L5263_primitive_fractional_packet_head

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5263_primitive_fractional_packet_head/_proof|_proof]]: A fixed 56-letter fractional head pays the original rank on an explicit ternary progression and has quotient cochain cost thirteen.

***

The [proof](_proof.md) is author-recorded, tier 0. The head uses 33
more odd steps than the original before their primitive early merger.
Its exact fractional shadow distinguishes this certificate from both
integer-shadow tails and artificial terminal-cycle padding.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the positive fibers and canonical rank]].
[[theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions/_index|L5261 supplies final integrality implying every inverse guard]].
[[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250 supplies the signed cochain identity and cost]].

## Roadmap

The guarded word identity and original-rank payment are proved, as is the
stated finite census by exhaustive resolution. The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/primitive_selection|primitive selector argument]]
keeps the missing theorem selecting a paying guard for every fixed source.
Neither a density of successful parameters nor the finite census fills it.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/primitive/main.py

The evidence recomputes all 401065 canonical starts in the finite census,
checks the exact three heads, and replays 102 parameter cases plus the
fixed witness. It also checks the symbolic shadow, rank inequality and
native guard failures. A finite census is not an all-source assertion.
