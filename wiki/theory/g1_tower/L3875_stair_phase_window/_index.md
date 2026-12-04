---
name: theory/g1_tower/L3875_stair_phase_window
desc: A formal determinant supplies a nonzero form in a finite stair phase window, with every phase priced at the original source.
tags: []
sources: []
id: L3875
statement: >
  Let q in {3,5}, t=2/q, F(X)=sum_(s>=0)t^floor(s^2/4) X^s, m>=n>=r>=1, and Q!=0, P in Q[X] satisfy deg Q<=n, deg P<m and ord_0(QF-P)>=m+r. Then W=Q(X)((1+X)Q(tX)+tX^2 P(tX))-P(X)Q(tX) is nonzero and W/X^(m+r) is a polynomial of degree at most n-r+1. For any z>0, among J=n-r+2 adjacent pairs at z,tz,...,t^J z at least one has nonzero determinant. On complete unit-gap stair rows d_i=h+floor(i/2), the connector in the proof converts these forms to one original integer source; hence one form is nonzero there. After retaining denominator, gcd, endpoint and residual prices, the weighted integer evaluation lattice has the sufficient margin Gamma=nu_max-(log2 d)/2-log2(det(B B^T))/(2d), with d, B and nu defined in the proof. No positivity or divergence of Gamma is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:35:00Z
updated: 2026-10-28T21:04:30Z
---

# theory/g1_tower/L3875_stair_phase_window

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3875_stair_phase_window/_proof|_proof]]: Formal determinant nonvanishing, complete stair connectors, and an explicit weighted-volume sufficient bound.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) rederives the
formal nonvanishing, same-source connectors and elementary lattice-volume
inequality. No external arithmetic result or independent review is a premise.
The sufficient bound can be negative and is not a lower bound on optimal price.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/stair_forms|stair construction]]
gives the underlying finite identity and the failure of a single-phase
nonvanishing inference. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/finite_prices|finite price comparisons]]
separate a cheap selected pair from a uniform price for the guaranteed window.

**How to verify.** Read the proof and run the shared
[evidence entry point](../../../research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evidence/main.py).
It checks full original-prefix identities, determinant evaluations, exact
lattice lifts, gcd refunds and integer volume certificates on its declared domain.

## Roadmap

Formal nonvanishing is established. A uniformly cheap nonzero adjacent pair,
or a useful bound for the entire guaranteed window, is open even for the
stair family. [[theory/g1_tower/L3876_two_phase_short_image/_index|L3876]]
gives a two-phase nontriviality repair and a third-minimum sufficient price.
A reduction of arbitrary H1 to the stair remains unknown. The distinct
[[theory/g1_tower/L3877_native_cubic_transport/_index|native cubic route]]
avoids that grammar reduction while retaining its own arithmetic price gap.
