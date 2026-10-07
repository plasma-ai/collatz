---
name: research/spine_potential/schema_v1_reduction_l26/doors/psi_zero_stall
desc: |
  Refutation approach to L26: stall the descent at potential floor
  Psi = 0 by driving a wedge between the obligation thresholds and
  the gauge spread. Walled by (C5)'s N** term.
tags: []
sources: []
status: walled
created: 2026-07-23T12:20:00Z
updated: 2026-10-07T21:11:42Z
---

# research/spine_potential/schema_v1_reduction_l26/doors/psi_zero_stall

[[research/spine_potential/schema_v1_reduction_l26/doors/_index|..]]

***

**The approach.** The descent argument in
[_proof.md](../../../../../theory/spine_potential/L26_schema_v1_reduction/_proof.md) dies at any odd n >= max_c N_c with
Phi(n) <= gmax: there Psi(n) = 0, the descent transfer yields no strict
decrease, and case (b) of
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24, the abstract
schema the reduction assembles through]], fails. A refutation would exhibit a
certificate shape in which such n exist above the base-case bound --
concretely, a gauge with huge spread gmax/gmin combined with small
obligation thresholds N_c, so that integers between max_c N_c and
gmax/gmin escape both the base cases and the descent.

The wall is (C5)'s definition of the base-case bound,
N** = max(max_c N_c, floor(gmax/gmin) + 1): the second term closes the
wedge exactly. At and above N**, Phi(n) >= n * gmin > gmax forces
Psi(n) >= 1 (the guaranteed-positivity step of the proof), so no stall
point survives. The brick here is not a separate theorem but the claim's
own condition (C5); within the descent argument the guard is what shuts
the door, and a variant whose base cases stop at max_c N_c loses that
step. The variant is not refuted by it, though: the card's review
(Finding 1) shows that (C1) and (C2) alone already admit no certificate,
so any such variant still holds vacuously; the guard is load-bearing for
the proof's route, not for the truth of the implication.

**Machine leg.** `evidence/main.py` (stall-guard leg) checks
Phi(n) > gmax on a band at and above floor(gmax/gmin) + 1 for two
extreme gauge spreads, and -- as the mutation half -- takes the single
class (1 mod 16, window [2]) on a tau = 2 gauge of spread 10^6 and
exhibits odd n = 3 mod 4 above that class's N_c with Psi = 0: once the
guard is dropped the wedge opens in the arithmetic. The exhibit is a
single class, not a certificate (by Finding 1 none exists), and the leg
tests the bound directly rather than the checker's assembly of N**: the
review's Finding 3 records that a planted mutation dropping the +1 in
`check_certificate` passes the harness.
