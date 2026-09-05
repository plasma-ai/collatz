---
name: research/g2_divergence/b1/residue_cutoff_route_nogo_l54/doors/excursion_control_reformulation
desc: |
  Open door: the surviving upper route after the no-go -- a
  within-window bound PLUS an excursion-control invariant (an upper
  bound on the [1, x]-mass entering the predecessor tree through
  chains exceeding the cutoff schedule; measured ~0.40 of
  membership, flat in x, sign-blind). The invariant must be
  +1-specific and relabeling-aware; the drift language of L10 is
  the natural formulation.
tags: []
sources: []
status: open
created: 2026-07-23T21:50:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/b1/residue_cutoff_route_nogo_l54/doors/excursion_control_reformulation

[[research/g2_divergence/b1/residue_cutoff_route_nogo_l54/doors/_index|..]]

***

The re-aimed route the no-go leaves standing: since within-cutoff
machinery bounds Within_m(x) while the target needs Memb_m(x), a
successful upper route must certify a within-window bound PLUS an
**excursion-control invariant** -- explicitly, an upper bound on
#{n <= x in the predecessor tree of m : the odd chain from n to m
exceeds x}. The mass to tame is measured at ~0.40 of membership
(flat in x over 10^4..10^6, sign-blind; see the claim's channel
(a)).

What is known about the invariant's required shape:

- **It must be +1-specific.** Channel (d) refutes sign-blind
  smallness certificates at measured scales: the 3n - 1 mirror's
  real alien trees carry order-one membership, so any invariant
  provable by sign-blind means is too weak.
- **It must be relabeling-aware.** The S3 escape constant itself is
  class-covariant: order isomorphisms preserve within-cutoff trees
  bijectively per track, so the ~0.40 constant transports verbatim
  into relabeled fake systems
  ([[theory/g2_divergence/b1/L53_relabeling_covariance/_index|L53]] is the
  covariance lemma; the two-track constructions of
  [[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]] realize the
  statistic exactly). A candidate mechanism must consume the
  labels' additive/2-adic structure, not merely counting/order
  structure. Conjugate witnesses cannot move the constant
  (conjugacy rigidity); whether any NON-conjugate fake tunes it is
  an open separation question.
- **The natural language is drift.** An excursion IS a
  positive-drift segment above scale, and the drift identity of
  [[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]]
  (parity words above the floor) prices the odd-step cost of such a
  segment -- the in-corpus formulation a candidate invariant should
  be stated in.
- **A within-window bound alone is known insufficient** -- that is
  the content of the no-go's channel (a); the invariant is the
  missing half, not a refinement.

This door is one of three recorded faces of a plausibly single missing
+1-specific invariant -- excursion control (here),
relabeling-covariance-breaking
([[theory/g2_divergence/b1/L53_relabeling_covariance/_index|L53]]'s fence), and
+1-specificity of basin-density control
([[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]]'s fence). Whether the
three faces are one invariant is open; the same attack surface is recorded from
the lower-bound side on
[[research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash/_index|L81's
density_clash door]].
