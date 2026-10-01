---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/theta_bracket_halfrow_kill/evidence/FORMULATION
title: "Formulation fixed before execution"
desc: |
  The theta-word and far-event audit as fixed before execution: the
  original Theorem A' + Corollary B lead and the checks util/probe.py
  applies.
tags: []
sources: []
created: 2026-07-31T00:48:17Z
updated: 2026-09-17T15:18:18Z
---

# Formulation fixed before execution

***

Original lead: **Theorem A′ + Corollary B — arc-sharing and the near/far split give `p_depth(q) <= X0+(q+1)+q(q+1)/2+(J0+1)`, hence the theta-bracket kill for every `theta<1/2`.**

Sharpening actually probed (verbatim):

> Audit Lemma AS and Theorem A′ refutation-first. (i) Write a line-by-line proof-obligation table for marked-point collisions, simultaneous events, `i=0` wraps, endpoints, and the `x=n-1` seam; identify whether the displayed constant is valid or only the quadratic degree survives. (ii) Use the repository's Stern–Brocot interval oracle for `mu=log_2 3`, generalized by exact integer-power comparisons, to generate the theta-bracket depth words for `theta=1/4` and `theta=2/5` with every ceil decision certified. For prefix starts `N=60000` and every `q in {8,16,32,64,128,256,512,1024}`, compute exact finite-prefix factor complexity and test the candidate upper bound with the report's explicit `+64` smoke-test constant. (iii) Independently enumerate pair-event integer crossings beyond the exact `X0` using rational interval isolation through `x<=200000`, verifying at most one crossing per pair and searching for a marked-point transition that creates more labels than its event multiplicity. Any exact bound breach or local arc-sharing counterexample falsifies the candidate as probed. Survival is computational plus proof-audit evidence only; Corollary B remains candidate until the inherited envelope/seam is audited.

Arithmetic: exact integers/rational intervals for word decisions and event certification; no Decimal decisions. Bound: `N=60000`, `q<=1024`, event search `x<=200000`.
