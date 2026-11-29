---
name: theory/g2_divergence/L4882_actual_return_center_correction
title: "Actual return centers and their boundary correction"
desc: "An exact equal-lag center formula, conditional common-center rigidity, and an ordinary quiet-window counterexample to suppressing changing centers."
tags: []
sources: []
id: L4882
statement: |
  For one ordinary half-source pair of shortcut 3x+1, let c=q(X+1)-p(Y+1)
  with p=3^max(a,0), q=3^max(-a,0). Between two actual cuts with the
  same lag a=A, the input/output words u,v have equal length L>=1 and
  weight s. Define Cplus(w)=sum_(j:w_j=0)2^j 3^(ones after j),
  E=q Cplus(u)-p Cplus(v), lambda=3^s/2^L and theta=E/(2^L-3^s).
  Then c_next=lambda c+(1-lambda)theta and theta has odd denominator.
  If consecutive cofinal chosen returns share one rational center theta,
  every return carry equals theta, which is an integer. A nonzero
  D c-N for theta=N/D in lowest terms permits at most v2(D c-N)
  total clocks in such consecutive returns.
  Equal input words and equal endpoint lag do not force equal centers,
  even at actual complete quiet cuts with a displayed original floor.
  For n=89699160430410405692244999537038304068810181899900037155124969315064776392963046055,
  h=(n-1)/2, output clocks 250,262,274 have a=1 and carries
  -727117344,-14379030,-284352. Both input blocks are 010000000111,
  but the return centers are -2016/4015 and -4362/4015. Their joined
  center differs from the first by -9609216/16770655, of ternary valuation
  one. The complete D_n at input clocks 251,263,275 equals one, and
  every input state through clock 275 is at least n.
status: proved
tier: 0
lean: Collatz.L4882.claim
depends_on: []
created: 2026-10-28T01:00:00Z
updated: 2026-11-24T18:27:42Z
---

# Actual return centers and their boundary correction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4882_actual_return_center_correction/_proof|_proof]]: Equal-weight affine subtraction, dyadic rigidity for a fixed center, and complete ordinary replay witnesses.

[[theory/g2_divergence/L4882_actual_return_center_correction/evidence/_index|evidence/]]: Actual signed centers and complete quiet-window evidence, its exact domain and finite limitations.

***

**Standing.** Author-recorded, tier 0. The algebra is conditional on
actual words. The ordinary counterexample refutes the common-center
shortcut, not the existence of another useful pair of windows. The
declaration named in the `lean:` field, `Collatz.L4882.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded (tier 0).

The [proof](_proof.md) gives the exact guards and both ordinary witnesses.
[[theory/g2_divergence/L4880_completed_signed_quiet_returns/_index|The signed quiet-return consumer]] retains the changing
centers instead of discarding their boundary contribution.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|The whole-prefix subtraction problem]]
has the same requirement to retain original multipliers and boundary carries.

## Roadmap

The finite formulas and counterexamples are proved. A common-center
theorem is not an occurrence theorem. In the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|ordinary-source continuation]], a sourcewise bound on the
changing centers remains open; the common-center rigidity does not
supply it or cover escaping lags.

## How to verify

Read the [proof](_proof.md) and run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4882_actual_return_center_correction/evidence/main.py`.
The program directly replays both ordinary sources and their entire
displayed floors, the large source's complete orbit, and all 4096
local residue guards for the A input. No cached search result is used.
