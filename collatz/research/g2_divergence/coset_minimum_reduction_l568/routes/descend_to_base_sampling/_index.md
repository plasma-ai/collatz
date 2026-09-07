---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/descend_to_base_sampling
desc: |
  Open route on the missing windowed bound: the transport descent
  preserves normalized minima while translating window anchors by
  explicit dlogs of the step constants, so every anchored windowed
  minimum at every rung samples ONE base rung's coset value profile
  along a twist-dlog walk. Repulsion becomes finite per-block
  avoidance of the base's low-value offsets, headed by the pole at
  the dlog of the previous conductor. Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-29T12:10:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/routes/descend_to_base_sampling

[[research/g2_divergence/coset_minimum_reduction_l568/routes/_index|..]]

***

**Status: open.**

**The mechanism.** The rung-to-rung descent S = (y·D_{k−1} − σ·2^t)/e_k maps
a window event at rung k (offset t, value y) to a coset element one rung
down with normalized value mu = M/D preserved up to 2^t/D_k fuzz, at an
offset translated by delta_k = dlog(3^{K_{k−1}}·e'^{−1}) on the rung-(k−1)
torus. Iterated: every anchored windowed minimum above a base rung is an
exactly priced sample of the base's coset value profile at the composed
offset t + Σ delta_j. Worked exact instance: the (27,17) minus-window
minimizer 33363 at offset 4 satisfies 33363·7153 + 2^4 = 47·5077565 with
47 = |2^7 − 3^4| sitting in the (19,12) hover coset at offset 1690 of
period 1705 — anchored windows do NOT descend to anchored windows; the
values telescope while the windows walk. The pole has a formula: the hover
coset at (19,12) contains 1 at offset 370 = dlog_2(13) = dlog_2(D_prev)
(present iff D_prev ∈ ⟨2⟩) — the trivial cycle's shadow in this family sits
at the dlog of the previous conductor, and every telescoped floor must
state how the descended anchors avoid it.

**The reduction this gives.** Windowed repulsion at all rungs, on the
sampled window class, is equivalent to: the twist-dlog walk avoids the base
conductor's finitely many low-value offsets (computed at (19,12): planted
heads 1@370, 3@1082, 9@89, 13@740, 25@261, 27@801, first unplanted 35@963).
During e'-stable stretches of the ladder (three consecutive spine steps
share e' = −7153; stability is CF-block structure) the walk is an
arithmetic progression, so per-block avoidance is finitely many congruence
checks — decidable in exact arithmetic below the factoring wall. The
genuinely new mathematics is the cross-block uniformity statement: a
Diophantine rigidity claim about dlogs of S-unit ladder constants against a
computed finite bad set. The observed 13-recurrence remains data, not law
(it dies at the (149,94) rung); the walk binds to the general transport
form only.

**Posed sub-problem.** (i) The descended-anchor ledger: tabulate delta_k
exactly at all eight certified consecutive rung pairs (repeat the worked
descent; no factoring needed below the wall). (ii) The consumer-window
corollary (whether the CARRY-DEEP demand is fixed-window per depth bound V,
making the program per-V finite, or growing-anchor, in which case the walk
sweeps the torus and only an almost-all statement survives — the route then
dies honestly into the almost-all/all gap and says where). (iii) The
incidence check: descended anchors against the base's bad offsets for the
recorded window demands — incidence at any certified rung kills the fixed-V
form immediately and localizes the failure. A separable falsifiable
sub-test: during an e'-stable block, windowed minima at successive rungs
should be base-profile values at three AP points — checkable against an
independent recomputation of the recorded windowed table, discharging that
table's owed verification in the same run.

**Sign-site.** The pole at dlog(D_prev) heads the avoidance target list;
the walk's steps are dlogs of the +1's ladder errors e' = 2^a − 3^c; the σ
sign datum carries the twin (the twin geometry is the negated coset; the
first two nontrivial certified rungs are NOT sign-blind — −1 ∉ ⟨2⟩ at 7153
and at 5077565 — so twin rows are independent data there). Ghost/creature:
the walk and bad set are conductor arithmetic that exists for neither; the
kill is spent through the funnel consumers' edge.
