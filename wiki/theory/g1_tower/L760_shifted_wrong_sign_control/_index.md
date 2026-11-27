---
name: theory/g1_tower/L760_shifted_wrong_sign_control
desc: |
  A proper dyadic row can have the wrong real sign while its
  approximant satisfies the preceding-run 3-adic congruence.
  Its nontrivial reduced denominator supplies a separate exit.
tags: []
sources: []
id: L760
statement: |
  Put d=1990028, a=3154117, D=3^d, x=2^a, q=x/D,
  g=a-d, N=D-2^d,
  P=1-8z+6z^2+14z^3+16z^4, and
  Q=1-10z+24z^2-16z^3+16z^4-16z^5.
  Then a=floor(d log_2 3)-2, 1/8<q<1/4, and
  QH-P is divisible by z^9 for
  H=1+2z+2z^2+2z^3+4z^4+8z^5+16z^6+32z^7+32z^8.
  The polynomials are coprime, P(q)<0<Q(q), and
  xi=-(N/D)P(q)/Q(q) is positive, is a unit at 3,
  and satisfies 2^g xi+1=0 modulo 3^d in Z_(3).
  Its reduced denominator is greater than one.
  Thus wrong sign need not be accompanied by failure of the
  preceding-run 3-adic congruence. This finite control is not
  an integer realizer or a counterexample at the required
  logarithmic-window contact scale.
status: proved
tier: 0
lean: Collatz.L760.claim
depends_on: []
created: 2026-10-20T20:19:31Z
updated: 2026-11-11T19:42:53Z
---

# theory/g1_tower/L760_shifted_wrong_sign_control

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L760_shifted_wrong_sign_control/_proof|_proof]]: Shifting a known proper rational model preserves its wrong
sign while making its leading coefficients satisfy the
preceding-run congruence exactly.

[[theory/g1_tower/L760_shifted_wrong_sign_control/evidence/_index|evidence/]]: Evidence lane for L760, which holds only its verification records:
verify/ holds the independent whole-statement fidelity audit record of
the kernel proof `Collatz.L760.claim`.

***

**Area frame.** This is a failure control for
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated
residual selection]].

## Significance

The real-sign test and the single preceding-run congruence
do not cover every proper dyadic row. This example passes
that congruence while retaining the wrong sign. Its
nonintegrality is a different arithmetic certificate.

The contact length is nine, far below the required window
length at the displayed depth. No uniform selector is
refuted, and no literal Collatz realizer is supplied.

## How to verify

Read [_proof.md](_proof.md) and run the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/evidence/_index|exact
evidence]]. The large powers are recomputed as integers.
No decimal approximation or cached sign result is used.

## Current standing

Proved, tier 0: an author-recorded finite control by Plasma AI.
The general algebra is on the proof page; its one explicit
large-depth sign and size input is checked by the retained
executable evidence. The declaration named in the `lean:` field,
`Collatz.L760.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins are retained. An independent
whole-statement fidelity audit of that declaration as of
2026-11-04T22:23:03Z is filed under `evidence/verify/statement_fidelity/`
(report refutation-failed; grade PASS, tier 2 asserted). The grade's
tier-2 assertion is not taken here: the clean gate of 2026-11-04
checked that tree before it landed, and promotion waits for a
non-author clean gate (`lean/scripts/gate.sh --clean`) of the tree as
landed. The card stays author-recorded (tier 0).

## Roadmap

- [ ] Keep both this control and the target-scale hypotheses
      in any proposed arithmetic-or-sign selector.
