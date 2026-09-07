---
name: research/g2_divergence/kl/kl_question_routing_l101/doors/level2_perron_certificate
desc: |
  Open quantitative problem: an explicit level-2 phase matrix and
  Perron certificate for the forced live-live-dead pattern, with an
  honest treatment of down-steps and Ax2 size windows. Improving the
  engine's class exponent remains useful. L716 separately resolves
  literal positive-density existence at author-recorded standing under
  its L715 premise, so existence does not wait on this certificate.
tags: []
sources: []
status: open
created: 2026-07-23T21:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/kl/kl_question_routing_l101/doors/level2_perron_certificate

[[research/g2_divergence/kl/kl_question_routing_l101/doors/_index|..]]

***

**Status: open.**

**The object.** A level-2 phase-matrix Perron certificate: a nonnegative
integer matrix M encoding the forced ray transfer structure -- phase
states mod 9 along E-rays, the live-live-dead O-child pattern of the
Ray-Pattern Lemma, and the down-steps (O-children sitting BELOW their
parents in size, which is what invalidates scalar renewal arguments) --
together with an integer vector u > 0 and a rational rho such that
M u >= rho u componentwise. Such a certificate lower-bounds the growth of
the forced pattern by log rho in exact arithmetic.

**What the certificate would add.** The quantitative question is what
growth exponent this explicit fixed-level representation can certify,
with down-steps and size windows handled soundly. Improving the engine's
1/4 floor targets L97 and its successors; identifying sharp exponents
would describe the strength of this certificate method.

The literal R(2) existence question is answered separately by
[[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_index|L716]],
at author-recorded standing under its L715 counting premise, using
the positive density of an existing genuine-copy basin. The certificate
is no longer needed to decide whether any admissible model can have such
a basin. A bound for a restricted representation must not
be read as excluding that already exhibited model without proving that
the representation covers it.

**Status of tools.** The Ray-Pattern Lemma fixes the exact transfer
structure the matrix must encode; scalar renewal computations are
provably the wrong tool for the pattern (down-steps break homogeneity --
see the honesty notes on the claim page). No certificate has been
computed; nothing blocks the computation except doing it in exact
arithmetic with an honest treatment of the size windows (Ax2's
C1-windows enter the matrix through the down-step sizes).
