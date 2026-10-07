---
name: theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_proof
title: Proof (Lemma D2-1, decided by exact certificate)
desc: |
  Proof of L282 by exact decision at all sixteen grid instances: the
  registered basis and response tables from the symbolic window
  engine, the lex Lemma-R branch tree, float LP as finder only, exact
  Motzkin reconstruction over Q(L3) at every dead leaf, independent
  re-verification rebuilding each branch from its path labels, and
  dead-leaf counts pinned to the recorded verdict table.
tags: []
sources: []
created: 2026-07-23T19:03:50Z
updated: 2026-10-07T22:38:40Z
---

# Proof (Lemma D2-1, decided by exact certificate)

***

Fix an instance (K, m) with K in {1,2,3,4,6,8,10,12} and m in {0,2},
on the T map with c = +1, gauge-fixed alpha >= 1. A degree <= 2
candidate q is a quadratic form in the window coordinates; it beats
the linear Farkas bar B = K(L3 - 1) iff its response on every
pre-registered family strictly improves on the bar's response there.

**The registered basis.** Per instance the basis comprises 12
families at K = 1, 14 at K = 2, 16 at K = 3 and 18 at K >= 4: the ten
depth-recession families produced by the symbolic window engine of
[[theory/g0_cycles/L281_degree2_window_engine/_index|L281]], plus the
fully pinned CRASH_X1 class families, two for each crash depth t0 in
{1, 2, 3, K} with t0 <= K; at (1, 2) alone one named CUT generator is
added, re-registered from its full specification. Each family's response
to a candidate q is a polynomial in the family parameter with
coefficients linear in q's entries — the response table.

**Reduction to a branch tree (Lemma R).** For an unpinned family the
bar-beating condition on its response coefficients is a disjunction:
sigma-branches ([c_tS < 0] or [c_tS = 0, c_S <= 0]) and V-branches
([c_tt < 0] or [c_tt = 0, c_t < 0] or [c_tt = 0, c_t = 0, c_0 < B]);
pinned-class families contribute their S-branch only. A candidate
beats the bar iff SOME branch of the product tree over all families
is satisfiable as a linear system in q. DEATH at the instance is
therefore equivalent to: every leaf of the lex branch tree is an
infeasible linear system.

**Certificates.** Each leaf's infeasibility is witnessed by an exact
Motzkin certificate over Q(L3): nonnegative weights on inequality
rows and free weights on equality rows whose q-columns cancel
identically as polynomials in L3, with value V > 0 — or V = 0 with
positive weight on a strict row. Sign decisions about L3-polynomial
values ride certified dyadic enclosures of L3 = log2(3); floats are
used only to propose branch orderings and certificate supports, and
every proposed certificate is reconstructed exactly (Gauss over
Q(L3)) and re-verified twice, the second time by an independent pass
that rebuilds the leaf's rows from its path labels alone.

At every one of the sixteen instances the tree closes with zero
feasible and zero undecided leaves. This is the verdict: ALL SIXTEEN
DEATH.

**Alias reading.** The linear certificate q = a_L attains the bar
exactly: its CLIMB response equals the bar K(L3 - 1) (evidence check
D6; the all-ones-face Farkas value is -K(L3 - 1)).
Death of every strict improvement therefore means the degree-2 layer
aliases the linear bar over the registered basis — the quadratic
program's registered relaxation has the same value as the linear one.

**Scope fence.** The registered families are finitely many necessary
rows of the true degree-2 program: any genuine degree-2 certificate
must beat the bar on each of them. Death against the registered
basis therefore kills every candidate the full program could admit
at each of these sixteen instances. What it does not give is an
impossibility theorem for degree 2 beyond this grid and L281's atom
set, nor that the full program's value equals the bar; revivals must
be measured against the same pre-registered rows to inherit the
verdict's meaning.

**Fidelity pin.** The branch tree's shape is objective given the
basis and the branch semantics, so the per-instance dead-leaf counts
(1654, 6134, 1410, 4998, 2130, 11370, 1962, 4794, 1962, 5178, 1962,
4986, 1962, 5178, 1962, 5178 in grid order) double as a certificate
that the re-implemented basis and semantics match the decision of
record; the evidence asserts these counts as check D5.
