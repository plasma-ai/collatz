---
name: theory/g2_divergence/L4584_four_row_actual_beat_bound
title: "A complete four-row actual-clock beat bound"
desc: "Four exact vector correlations cover every clock sector and interval offset for two adjacent near-return pairs."
tags: []
sources: []
id: L4584
statement: |
  Let d>1 and k be integers with 0<delta=3^k/2^d-1<=1/20000,
  rho=log_3(2), and S={0,1,d,d+1}. Define c_6 and the actual-sector
  indicator g_theta as in L4583. Put U=6 ceil(1/(81delta)).
  For every actual clock sector and every real length-U interval,
  the mean of g_theta is at most beta4=26949679/98415000<1/3.
  If delta<=1/100000 the stronger bound 90621053/656100000 holds.
  For H>=40U the phase measure of
  XOR_(s in S)c_6(H*3^frac(theta-s rho))=0 is below 2/5.
status: proved
tier: 0
depends_on: [L4583, L4582]
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T16:48:20Z
---

# A complete four-row actual-clock beat bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4584_four_row_actual_beat_bound/_proof|_proof]]: Four exact vector correlations cover every clock sector and interval offset for two adjacent near-return pairs.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) has the exact stated scope.

**Dependency roles.** [[theory/g2_divergence/L4583_paid_two_cluster_clock_bound/_index|L4583 supplies the paid slow-beat comparison]];
[[theory/g2_divergence/L4582_finite_fourier_phase_occupancy_criterion/_index|L4582 converts the all-offset bound to phase occupancy]].
The four exact correlation maxima are recomputed, including all possible
maximizing endpoints. No independently chosen affine offsets are substituted.

**Remaining scope.** This four-row family does not cover arbitrary support
and does not supply a fixed-source certificate.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/evidence/main.py
```

The finite checks and their arithmetic model are described in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/_index|the evidence and scope account]].
They do not establish any missing all-support or fixed-source hypothesis.

## Roadmap

The displayed statement is proved at author standing; nothing in it is open. Arbitrary-support coverage and the fixed-source certificate remain open in the linked account.
