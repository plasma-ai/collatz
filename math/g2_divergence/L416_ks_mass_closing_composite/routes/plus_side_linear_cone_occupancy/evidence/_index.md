---
name: g2_divergence/L416_ks_mass_closing_composite/routes/plus_side_linear_cone_occupancy/evidence
desc: |
  Exact evidence for the plus-side linear-cone route: exhaustive
  box scans certifying the box-scoped maxima (52 at B=2 below 2^14,
  106 at B=3 below 2^17, each attained uniquely), prefixwise checks
  of the Lambda ledger and certified rational checks of the
  displayed linear cone, and the windowed-pigeonhole and syndetic
  checks behind the purchase paragraph, on four real in-strip
  rides. Integer/Fraction arithmetic only.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-07-27T00:00:00Z
---

# g2_divergence/L416_ks_mass_closing_composite/routes/plus_side_linear_cone_occupancy/evidence

[[g2_divergence/L416_ks_mass_closing_composite/routes/plus_side_linear_cone_occupancy/_index|..]]

[[g2_divergence/L416_ks_mass_closing_composite/routes/plus_side_linear_cone_occupancy/evidence/main.py|main.py]]:
deterministic standard-library verifier, exact integer and `Fraction`
arithmetic; expected runtime below five seconds; exit 0 means every stated
check passed.

***

The verifier exhaustively scans the plus map on two explicit boxes:

- centered `STRIP(2)`, every positive odd `x_0 < 2^14`: maximum ride 52,
  attained only at `x_0 = 11691`;
- centered `STRIP(3)`, every positive odd `x_0 < 2^17`: maximum ride 106,
  attained only at `x_0 = 84201`.

No ride in either box reaches the 2000-step scan fence.  The word “maximum”
is box-scoped: these are the boxes in which the route's recorded step counts
appear as exhaustive maxima — no global champion and no finiteness theorem for
plus-side strip rides is asserted, and larger boxes hold longer rides (the
verifier itself certifies a 142-step `STRIP(3)` ride from `x_0 = 4143031`).

For each named witness, at every in-strip prefix the verifier checks

1. the exact numerator ledger
   `2^k x_k = 3^O_k x_0 + c_k`;
2. both exact integer strip inequalities;
3. the stronger `O_k`-form cone before replacing `O_k` by
   `(k +/- B)/log_2(3)`; and
4. the displayed `k`-linear cone through rational inequalities certified by
   `3^53 > 2^84` and `3^306 < 2^485`;

and a mutation control confirms the prefix certifier rejects a tampered
witness state.

For the purchase paragraph, on four real in-strip rides — the two box
witnesses plus `(B, x_0) = (3, 4143031)` (ride 142) and `(2, 1971707)`
(ride 90) — the verifier checks, at every window endpoint `K`: the two-sided
affine cone `L(k) <= x_k <= U(k)` with safe rational bracket directions, the
`O_k` bracket, the window count against `N(K)`, the window's confinement to
`[L(ceil(K/2)), U(K)]`, the pigeonhole density bound `N(K)/(2 U(K))` attained
by some admissible block, the confinement of every occupied block index to the
admissible range, and the monotone climb of the range's floor; then, on the
endpoint formulas, the floor's divergence in `K`, the range width cap
`4B + 2`, the skip-free unit-step climb, and `log2(2 mu/lam) = 4B + 1`.

Honest limit of the windowed checks: real rides are short relative to their
seeds, so the verified density bounds are numerically tiny and the asymptotic
constant `3/(4 4^B)` is not exhibited by any known ride — the checks certify
the inequality chain at concrete `K`, and the floor's divergence is a fact
about the endpoint formula, not about any finite ride.  No infinite in-strip
ride is known; the purchase paragraph's argument is a conditional structure
statement about a hypothetical one.

The per-odd-step check identifies the sign-site: the `+1` is the positive
increment feeding the nondecreasing Lambda stream.
