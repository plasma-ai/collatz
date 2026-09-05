---
name: research/g2_divergence/kl/kl_question_routing_l101/doors/routing_problem_rk
desc: |
  Open door: the routing problem R(K) itself -- the word-balance and
  density core at any finite K >= 2, and the exponent-1 question
  R(infinity). Known fence: shape axiom-forced, labels free only per
  Lemma F's off-cycle trits, rays live-live-dead, K = 1 easier.
  Either resolution at any K >= 2 is a boundary lemma for the
  witness program.
tags: []
sources: []
status: open
created: 2026-07-23T21:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/kl/kl_question_routing_l101/doors/routing_problem_rk

[[research/g2_divergence/kl/kl_question_routing_l101/doors/_index|..]]

***

**Status: open.**

**The problem.** R(K), stated exactly in
[_proof.md](../../../../../../theory/g2_divergence/kl/L101_kl_question_routing/_proof.md) Part 2: a class-A member with BX(eps, K),
disjoint cycles P1, P2, an off-cycle non-periodic unit-label entry point
into P1 (R-a), and Anc(P2) of positive upper s-density (R-b). By the
reduction proposition it is EQUIVALENT to the literal basin form of
Q(KL) at level K; R(infinity) is the frozen wording.

**What is already fenced.** The shape of Anc(P2) is axiom-forced (BX1
everywhere, BX3 exactly at enabled labels -- no thinning); labels carry
exactly one free trit per off-cycle odd backward step (Lemma F), none at
K = infinity; every unit-label E-ray runs its O-children live-live-dead
with only the phase free (Ray-Pattern Lemma); and the all-live theta = 1
profile is unreachable at K >= 2, so any candidate forest is strictly
sparser ray-by-ray than the exponent-1 idealization.

**The open core.** Two coupled obligations remain unpriced. (1) WORD-BALANCE:
the planted forest's itinerary population must stay within C2 N^(1/2) of
coin-flip (Ax3) jointly with the complement -- the L49 relabeled-copy mechanism
handles this for a GENUINE-copy forest at complement density 4/5, but a genuine
copy's density is the open convergence-density question, so it buys nothing for
(R-b). (2) DENSITY: a NON-genuine label/size design -- labels chosen inside
Lemma F's free trits, sizes chosen inside Ax2's C1-windows -- whose forced
forest provably has positive density. Whether the live-live-dead pattern leaves
enough mass at any finite K is exactly the feasibility question the
[[research/g2_divergence/kl/kl_question_routing_l101/doors/level2_perron_certificate/_index|level2_perron_certificate]]
door would answer at K = 2.

**R(infinity).** The alpha-rigid case has no free trits: the question
becomes whether some unit alpha in Z_3 gives the alpha-forced forest
exponent-1 growth with positive proportionality -- beyond the classical
certified-exponent program in both directions (see _proof.md Part 5; the
size/shape gap there is why this door makes no heuristic claim). The
finite-K family is the tractable frontier.
