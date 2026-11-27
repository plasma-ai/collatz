---
name: theory/g0_cycles/L12772_weighted_past_localization_failure/_proof
desc: "Large normalized minimum and low mean do not localize the low-mass pasts near the minimum."
tags: []
sources: []
created: 2026-10-29T17:29:38Z
updated: 2026-10-29T17:29:38Z
---

# theory/g0_cycles/L12772_weighted_past_localization_failure/_proof

***

Use the explicit source $1^{17}2^{24}$ and the complete source
specified in
[[theory/g0_cycles/L12768_large_raw_seed_excursion/_index|L12768, which supplies the long binary word and its primitive positive native realization]].
For each, compute $D$, every rotated numerator, $G$, and the phases
$X_i=N_i/G$. Reconstructing exact valuations and distinct cyclic
phases checks the source domain. For each cut form the preceding16
exponents cyclically and test whether their sum is at most26.
Separately test $X_i\le2\min X_j$. The exact lists and intersection
counts are reconstructed by `util/residue_floors.py` in the
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/_index|shared evidence entry point]].

The two count triples are respectively $(22,4,0)$ and $(7949,10,0)$.
The same computation checks $G=1$ and the normalized minimum intervals.
The mean inequalities follow exactly from $5\cdot65<8\cdot41$ and
$5\cdot24727<8\cdot15601$. Both minimum intervals imply $m>33c$.
Thus the asserted native localization implication has complete
counterexamples, even with the strengthened minimum hypothesis.

The good-past count is global. A minimum following a contracting run
can have a large past mass. Neither a positive global fraction nor
the size of the minimum ensures local occupancy. The sources have
$c>1$, so this result does not refute a localization theorem using
the additional restrictions of one ordinary source.
