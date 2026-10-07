---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/three_tau_floors
desc: |
  Open lead, two floors on the 3^tau minima: (a) a rate-free
  fixed-window divergence of the minima, a two-line mint whose
  compatible-lift monotonicity is exact at small conductors with
  the stem degenerate family pinned; (b) an effective off-stem
  floor via the p-adic two-log (Bugeaud-Laurent shape), analytic
  constant untested. Pays the kernel program, never the S-unit
  gate -- the conductor fence is L557(c).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T18:25:00Z
updated: 2026-10-07T21:07:31Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/three_tau_floors

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

***

**Status: open.** Tier 0 throughout. Corrected 2026-10-07: floor (a)'s
check is marked author-recorded, and the fence no longer says that
nothing transports to the S-unit conductor family.

**Floor (a) — rate-free fixed-window divergence.** The minima of the
`3^tau` family diverge along fixed windows with no rate hypothesis — a
two-line mint. Exact check, author-recorded with no evidence script
retained in this entry: compatible-lift monotonicity holds with zero
failures at conductor exponents `n < 12`, indices `k <= 69`, over all
fixed windows of at most 6 points; the stem is the degenerate family with
`M_n(P_n − 1) = 4` exact; the forced-stabilization mutation fired 532
times. The monotonicity and the stem value recompute exactly; the
mutation count has no retained check.

**Floor (b) — effective off-stem floor.** Off the stem, a p-adic two-log
bound (the shape of
[[../library/bugeaud_laurent_1996_padic_distance_powers/_index|Bugeaud–Laurent
(1996)]] Theorem 3) gives a floor of order
`exp(n / C (log offset)^2)`; the analytic constant is UNTESTED — the
instantiation of `C` is the open half, and no strength is claimed for it
here.

**The fence, carried on the entry's face.** These floors pay the kernel
program — never the S-unit gate: among positive powers of 3 the only
S-unit conductor is 3 (L557(c), tier 0), so no conductor `3^n` with
`n >= 2` is itself in the S-unit conductor family. The
[[research/g2_divergence/deep_funnel_identification_l567/doors/identity_weld/_index|identity_weld
door's author-recorded divisibility transport]] hands a floor at
`3^{2k_1}` only to the sparse `K = 0` sub-family `D = 2^A − 1`, and to
no ladder conductor with `K >= 1`.

**Lens.** In floor (b) the linear form's "−1" IS the carry identity's +1
(the L561(e) duality, tier 0) — the sign enters through the carry term
of the two-log form. Adoption and ranking are the owning program's.
