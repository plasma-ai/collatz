---
name: research/g2_divergence/kl/kl_question_routing_l101/doors/level2_perron_certificate
desc: |
  Open door: the level-2 phase-matrix Perron certificate (integer
  vector u, rational rho, M u >= rho u componentwise) for the forced
  live-live-dead pattern. Its Perron root is simultaneously the
  honest class exponent for the pattern and the feasibility boundary
  for R(2)'s density demand. The routing half lands here; the engine
  half (lifting the class exponent above 1/4) targets the engine
  claim L97.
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

**Why it is doubly motivated.** (a) ROUTING (this claim): the Perron
root of the true pattern is the feasibility boundary for R(2)'s density
demand (R-b) -- root >= the density threshold means the forced forest
CAN carry positive density and R(2) becomes a genuine design problem;
root < threshold walls R(2) at level 2. (b) ENGINE: the same certificate
would lift the certified class exponent above the engine's 1/4 from the
same axiom subset. The engine half belongs to the engine claim (L97) and
its successors, not here; this door records only the routing half.

**Status of tools.** The Ray-Pattern Lemma fixes the exact transfer
structure the matrix must encode; scalar renewal computations are
provably the wrong tool for the pattern (down-steps break homogeneity --
see the honesty notes on the claim page). No certificate has been
computed; nothing blocks the computation except doing it in exact
arithmetic with an honest treatment of the size windows (Ax2's
C1-windows enter the matrix through the down-step sizes).
