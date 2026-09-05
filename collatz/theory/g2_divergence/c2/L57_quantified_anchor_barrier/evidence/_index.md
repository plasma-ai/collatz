---
name: theory/g2_divergence/c2/L57_quantified_anchor_barrier/evidence
desc: |
  Machine evidence for L57: floor-base congruence/minimality checks
  (k <= 12), cycle invariance, the sharpness and union-necessity
  orbit facts, witness-ray clearance (numeric sweep + the all-k
  algebraic ingredients), the dilation companion identity, and the
  small-x censuses by forward-orbit membership. Exact integers;
  ~0.05 s quick, ~0.2 s full.
tags: []
sources: []
created: 2026-07-23T20:37:10Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c2/L57_quantified_anchor_barrier/evidence

[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|..]]

[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/evidence/verify/_index|verify/]]: Second-route check for L57 from the fresh-context adversarial
round: a mass audit of the Theorem 2 counter-model core on
[1, 50000] (pairwise tree disjointness exact, the
completeness-failure inequality at four scales, ~33-38 pct mass
per certified tree), a Lemma 8 ingredient battery on eight fresh
bases incl. the first honest m_1 < b case (base 71), and the
honest class-1 minimum of the base-1 pullback at k = 3 (53 > 26).
Exit 0 = all attacks survived.

***

`main.py` checks the congruence, minimality, orbit, ray-clearance,
and census facts the proof's finite legs stand on. Exact integer
arithmetic; exit 0 = green.
