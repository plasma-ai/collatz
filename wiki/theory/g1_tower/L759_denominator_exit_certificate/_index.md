---
name: theory/g1_tower/L759_denominator_exit_certificate
desc: |
  An integral monomial Bezout certificate bounds cancellation
  outside 2 and 3 in a rational approximant's denominator.
  Denominator growth then gives literal non-equality for every
  fixed rational original seed.
tags: []
sources: []
id: L759
statement: |
  For a nonzero integer n, let n_[6] be the positive part of |n|
  left after removing all factors 2 and 3. Let d>=1, a>=1,
  D=3^d, x=2^a, q=x/D, and N=D-2^d.
  Let P,Q in Z[z], Q(q)!=0, and h=deg Q.
  Suppose U,V in Z[z], s>=0 and m!=0 satisfy
  UP+VQ=m z^s. Put J=D^h Q(q), a nonzero integer,
  and xi=-(N/D)P(q)/Q(q).
  The part of the reduced denominator of xi coprime to 6 is
  at least J_[6]/(m_[6] gcd(J_[6],N)), and therefore
  at least J_[6]/(m_[6] N).
  Consequently, along any sequence of such data for which this
  lower bound tends to infinity, xi eventually differs from
  every assigned rational number y whose reduced denominator
  divides one fixed integer b. There is no sign restriction on y.
status: proved
tier: 0
lean: Collatz.L759.claim
depends_on: []
created: 2026-10-20T20:19:31Z
updated: 2026-10-20T20:19:31Z
---

# theory/g1_tower/L759_denominator_exit_certificate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L759_denominator_exit_certificate/_proof|_proof]]: Evaluate an integral certificate at a point that is a unit away
from 2 and 3. Only its constant arithmetic factor can cancel
the corresponding part of the row denominator.

***

**Area frame.** This is an arithmetic alternative in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated
residual selection]].

## Significance

Literal moved seeds of a fixed rational original Collatz seed
have denominators dividing one fixed odd integer. The certificate
can exclude equality without a second evaluated row or a real
sign assumption. It changes neither the degree nor the height
of the row being used.

A field-level inverse alone gives no useful bound for m_[6].
Nor does the certificate alone prove denominator growth:
the displayed lower bound must be shown to diverge on the
chosen windows. Those two quantitative obligations remain
part of any application.

## How to verify

Read [_proof.md](_proof.md), including the distinction between
an ordinary resultant and a monomial certificate.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/evidence/_index|exact
evidence]] checks an actual binary-prefix row whose large odd
resultant comes entirely from a common root at zero modulo
one prime. It also checks the denominator of a proper wrong-sign
control that passes the preceding-run congruence.

## Current standing

Proved, tier 0: an author-recorded argument by Plasma AI.
The existence of a useful certificate and the growth condition
are explicit hypotheses. No uniform selection theorem or
independent verification is asserted. The declaration named in
the `lean:` field, `Collatz.L759.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded (tier 0).

## Roadmap

- [ ] Control the monomial certificate and evaluated denominator
      for every remaining collapsed binary pair, or find another
      literal exit on the cases where these bounds fail.
