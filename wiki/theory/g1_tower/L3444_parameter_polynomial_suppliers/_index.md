---
name: theory/g1_tower/L3444_parameter_polynomial_suppliers
desc: Released cancellation in the rational parameter gives short forms, while an explicit bounded-digit control preserves the integer-root exception.
tags: []
sources: []
id: L3444
statement: |
  Put h=256/6561 and F(X)=sum_(k>=0)6^k(9X^(k^2+2k)+8X^(k^2+3k+1)).
  For the reset tape d_j=4j+5+(j mod 2), g_j=1, its original bank satisfies
  F(h)=-2187rho. For every D>=1 let L=floor(9D/5)+1, n=D+1,
  C_L=17*6^floor(sqrt(L)), B=(2nC_L+1)^4 and K=nC_L B.
  There exist integral P,Q of degree at most D with Q nonzero,
  QF-P=O(X^L), coefficient supremum norms at most K, and
  (P(h),Q(h)) nonzero. Their integer evaluations a=6561^D P(h),
  b=9*6561^D Q(h) satisfy v2(a+243b rho)>=8L and
  |a|+243|b|<2^12 K*6561^D. Thus the guaranteed precision minus
  logarithmic height tends to infinity. Primitive division cannot reduce
  this margin. No nonvanishing at rho is asserted.
  Positive bounded coefficients and formal nonrationality do not remove
  the exception: u_0=-2187, c_j=u_j mod 256 in {0,...,255},
  u_(j+1)=6561(u_j-c_j)/256 define a nonrational integral series C(X)
  with C(h)=-2187 in Q_2 and positive real value at h.
  For this series, all parameter pairs of the same degrees and cancellation
  order with coefficient norms at most 2^D satisfy P(h)+2187Q(h)=0
  whenever D>20. This is an analytic control, not a Collatz tape.
status: proved
tier: 0
lean: Collatz.L3444.claim
depends_on: [L3435]
created: 2026-10-26T23:45:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3444_parameter_polynomial_suppliers

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3444_parameter_polynomial_suppliers/_proof|_proof]]: An explicit coefficient count, common-factor contraction and bounded-digit counterexample separate size from root escape.

[[theory/g1_tower/L3444_parameter_polynomial_suppliers/evidence/_index|evidence/]]: Exact coefficient kernels, unimodular transformations, original-bank errors and root controls for parameter-polynomial suppliers.

***

The [[theory/g1_tower/L3444_parameter_polynomial_suppliers/_proof|proof]]
uses an explicit pigeonhole count on coefficients. Common rational-zero
factors can be removed without increasing height; that operation does not
remove a root at the actual bank. The full evaluated integer content is
retained throughout.

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/coefficient_suppliers|coefficient-supplier sketch]]
records two sufficient missing inputs: a cofinal positive evaluation ratio,
or two independent evaluations within the short coefficient body. It also
records the finite tests and the separate shallow-burst cost in transferring
the construction to arbitrary H1 tapes. Neither calibrated nonvanishing
nor L527 is claimed here.

The nonvanishing that the statement does not assert holds for this
tape, because its bank is irrational.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/two_phase|A research page derives that from Theorem 1.1 of Rochev (2011), taken as a premise from outside, for every reset tape whose depths are eventually `a + D t` and `b + D t` in turn]];
this tape is the case `(a, b, D) = (5, 10, 8)`.
[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539 (tier 0) proves it with no outside premise]],
and its clause (d) is the consequence here: `P(h) - Q(h) F(h)` is not
zero for every pair with `(P(h), Q(h))` not `(0, 0)`.

The [[theory/g1_tower/L3435_bordered_bit_bank_pairs/_index|binary reset clocks]]
identify the series with one original bank. Integrality of that same bank
is used only at the final integer norm step; finite positive realizers do
not replace it. The bounded-digit control shows why that step must retain
the root exception, even for a formally nonrational positive series.

The [[theory/g1_tower/L3444_parameter_polynomial_suppliers/evidence/_index|exact author evidence]]
reconstructs the parameter kernels, witnesses and controls. Run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3444_parameter_polynomial_suppliers/evidence/main.py
```

This is an author-recorded result at tier 0, without independent review.
The declaration named in the `lean:` field, `Collatz.L3444.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). Its statement uses the bank
definition of [[theory/g1_tower/L3435_bordered_bit_bank_pairs/_index|L3435]].
No `Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the card stays author-recorded (tier 0).

The [[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_index|cofinal full-space
rank theorem]] does not supply rank inside this short coefficient body.
[[theory/g1_tower/L3447_weighted_parameter_norm/_index|The weighted norm criterion]]
states the remaining size input with all prefix costs retained, and
[[theory/g1_tower/L3448_shallow_burst_bank_exclusion/_index|the explicit burst
construction]] supplies positive-bank nonvanishing on a different structured
H1 tape. Neither statement discharges the calibrated short-body obligation.

## Roadmap

The stated short parameter-polynomial existence and bounded-digit root-exception control are closed at author standing (tier 0), with `Collatz.L3444.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Discharge the calibrated short-body evaluation obligation and shallow-burst transfer to arbitrary H1 tapes in [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/coefficient_suppliers|the coefficient-supplier sketch]].
