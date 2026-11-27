---
name: theory/spine_potential/paid_excursion/L11422_unrestricted_torus_shadow_width/_proof
title: "L11422: Proof"
desc: "Every non-annihilating integer multiplier of the binary native shadow retains torus covering width at least two over p."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11422: Proof

***

The coefficients h_j are absolutely summable and sum to H(1)=0.
There must be a first noninteger coefficient h_t. Otherwise absolute
summability would make this integer sequence eventually zero, so H
would be a polynomial and evaluation of
(p-qz)H=(z-1)G at z=p/q would give G(p/q)=0.

The coefficient recurrence p h_t-q h_(t-1) in Z, with the previous
coefficient integral, shows h_t mod1=a/p for some1<=a<p.
The all-zero word, the singleton at t, and its complement produce
the torus points0,a/p,-a/p. With t_*=min(a/p,1-a/p), their smallest
covering arc has length min(2t_*,1-t_*). For p>=4 both expressions
are at least2/p; for p=3 the three points have covering width2/3.
This proves the lower bound. For G=1 the real shadows lie in
[-1/p,1/p], so equality is attained.

In contrast, G=p-qz gives H=z-1. Its real shadows are-1,0,1 and
have diameter2, but all become0 modulo1. A real l1 lower bound alone
therefore does not prove a torus-width lower bound.

This statement concerns all binary words. It neither describes the
orbit closure of one native source nor supplies an upper bound on it.
It holds for native five and3/2 as well as the three native-three
parameters, so it is an obstruction to unrestricted linear transfer,
not a positive-source exclusion.
