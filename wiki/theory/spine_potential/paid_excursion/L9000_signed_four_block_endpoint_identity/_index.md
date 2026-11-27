---
name: theory/spine_potential/paid_excursion/L9000_signed_four_block_endpoint_identity
desc: "Exact signed centre switching pays only a summable correction and retains the terminal height."
tags: []
sources: []
id: L9000
statement: |
  On a positive native-three segment x_0,...,x_(4N), N>=1, suppose
  all aligned states x_(4j) exceed 8. For its jth four-step word write
  T_W(x)=(P_j*x+B_j)/16 and c_j=-B_j/(P_j-16).
  Then |c_j|<4 and
  log(lambda_(4N))=log((x_(4N)-c_(N-1))/(x_0-c_0))
  +sum_(j=1)^(N-1)log((x_(4j)-c_(j-1))/(x_(4j)-c_j)).
  Each summand has absolute value at most 16/x_(4j).
  Under L6000 the corresponding switch series on a distinct infinite
  positive orbit is absolutely summable after a finite prefix.
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-28T04:56:08Z
updated: 2026-10-28T04:56:08Z
---

# theory/spine_potential/paid_excursion/L9000_signed_four_block_endpoint_identity

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9000_signed_four_block_endpoint_identity/_proof|_proof]]: Proof of L9000.

***

The identity retains its terminal. Under
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's reciprocal bound]]
only the signed correction is summable; the
[[research/spine_potential/paid_excursion/survivor_charges|upper-bound sketch]] still needs the endpoint divided
by its own clock. This is not a barrier against every nonlocal charge.

## Verification

Author-recorded proof; no independent verification tier is asserted. Read [the complete argument](_proof.md). The [[research/spine_potential/paid_excursion/evidence/_index|shared exact evidence]]
checks the stated finite witnesses and controls; finite checks do not
replace the proof. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py --quick`.
This mode runs all retained witness and repetition checks, while reducing the
separate small-source and symbolic-source scans.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/_index|whole-target sketch]] keeps the
unproved bound for one unchanged positive original separate from this result.
