---
name: research/g2_divergence/cyc/exact_firing_map_l237/doors/closed_form_direct_equivalence
desc: |
  Recorded audit angle on L237's central lemma: attack the
  equivalence Fire(X, m) <=> X >= X_fire(m) -- hunt an (X, m) where
  the closed form and the direct mechanism disagree, or a hole in
  the two-equivalence proof (the monotone-s reduction and the
  n_req minimality step). Instance-closed on all 50 table rows at
  both sides of every threshold by two independent code paths.
  Dormant.
tags: []
sources: []
status: dormant
created: 2026-07-23T22:50:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/cyc/exact_firing_map_l237/doors/closed_form_direct_equivalence

[[research/g2_divergence/cyc/exact_firing_map_l237/doors/_index|..]]

***

**The angle.** The claim's central joint is the double equivalence of
the closed form (_proof.md sec 2): Fire(X, m) <=> n*(X, m) >= n_req(m)
<=> X >= m s_{n_req(m)-1} / ln 2. An attack has two prongs: (i) find
an (X, m) in the band where the direct mechanism evaluation
(compute n*, compare the rung q_{n*} against 1.4784 delta^m) and the
closed-form threshold test disagree -- any such point refutes the
lemma; or (ii) find a hole in the proof itself, whose two candidate
soft spots are the minimality step (q_{n*} < target when n* < n_req
uses that EVERY index below n_req has q below target, not just
n_req - 1) and the monotone-s reduction (collapsing "s_n <= X ln 2/m
for all n < n_req" to the single binding constraint at n_req - 1,
which needs s strictly increasing -- proved from the CF recursion).

**Status: dormant.** The equivalence is proved in _proof.md section 2
and instance-verified by `evidence/main.py` on every table row at both
sides of the threshold -- Fire(X_fire(m), m) TRUE and
Fire(X_fire(m) - 1, m) FALSE -- with the closed form and the direct
mechanism implemented as independent code paths. Nothing is wrong; the
angle is recorded because any future audit of L237 should start here.
