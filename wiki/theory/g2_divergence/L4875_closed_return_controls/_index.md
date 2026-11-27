---
name: theory/g2_divergence/L4875_closed_return_controls
title: "Complete unit returns need original-source control"
desc: "A paid ordinary closed excursion separates complete depth envelopes; a different finite-state family has arbitrary lag-zero return delays and uniformly short output runs."
tags: []
sources: []
id: L4875
statement: |
  For shortcut 3x+1, put D_z(t)=sup_(u>=0)[3v2(T^(t+u)(z)+1)-2u].
  The odd ordinary source
  n=19890039471474850251003110276095 and h=(n-1)/2 have
  D_n(16)=6 and D_h(15)=173 for the complete future envelopes.
  Their pair X_t=T^(t+1)n,Y_t=T^t h,a_t=s_n(t+1)-s_h(t)
  starts and ends a 90-step excursion at a=0,X=Y-1, from t=15
  to t=105. Both words have weight 60, every displayed input value
  from clock zero through 106 is at least n, and the excursion input
  odd runs have length at most four while the output has a run of 59.
  Separately there is an explicit family of formal exact carry-state
  excursions from (a,b)=(0,-1) to itself, indexed by k>=0, with
  length 25+3k and weight 10+2k on both tracks. For k>=1 its
  maximum raw lag-zero visit gap is 3k+11. Arbitrary concatenations
  use 25 carry states and have output odd runs of length at most three.
  Each individual finite excursion admits positive ordinary half-source
  realizations with the displayed original floor after the stated guard;
  no one ordinary infinite realization is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:15:00Z
updated: 2026-10-27T21:29:11Z
---

# Complete unit returns need original-source control

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4875_closed_return_controls/_proof|_proof]]: Exact paired words, ordinary cylinder lifts, whole-prefix prices and complete future checks.

[[theory/g2_divergence/L4875_closed_return_controls/evidence/_index|evidence/]]: Deterministic exact words and original residues, a certified periodic pair tail, and finite checks of the delay family's fixed transitions.

***

**Standing.** Author-recorded exact controls. The first source converges;
the second infinite construction is a formal carry path. Neither is a
counterexample to L528 or an ordinary-source occurrence theorem.

**Role.** The first control refutes D_h<=D_n+8 based solely on a paid
unit state, a complete return and the displayed original floor. The
second refutes treating a poor lag-zero return clock as necessary
evidence of poor output depth. A different label or finite state set can
repair that clock. The [[theory/g2_divergence/L4870_recurrent_lag_renewal_transport/_index|conditional renewal consumer]]
remains valid at its stated timing hypothesis.

## Roadmap

The stated controls are closed at author standing. They leave open the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|actual-source carry or timing supplier]],
which must use more than closure of one excursion or one chosen lag label.

## How to verify

Read the [exact words and construction](_proof.md). From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4875_closed_return_controls/evidence/main.py
```

The [evidence scope](evidence/_index.md) explains the complete-tail
certificate and the finite tests of the all-k formulas.
