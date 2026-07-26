---
name: g2_divergence/c2/L57_quantified_anchor_barrier/evidence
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
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/c2/L57_quantified_anchor_barrier/evidence

[[g2_divergence/c2/L57_quantified_anchor_barrier/_index|..]]

[[g2_divergence/c2/L57_quantified_anchor_barrier/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green, ~0.05 s --quick, ~0.2 s full):
floor-base congruence and minimality facts for b_k = 3^k - 1 (k <= 12),
the Z_1/Z_5/Z_17 cycle ground truth with pairwise disjointness, the
sharpness and union-necessity orbit facts at 8 and 26, witness-ray
clearance (numeric sweep plus the ord(3 mod 17) = 16 and 5 | 3^k - 1
ingredients), the dilation companion identity T_+1(2*3^(k-1) - 1) = b_k,
and the small-x tree censuses by forward-orbit membership.

[[g2_divergence/c2/L57_quantified_anchor_barrier/evidence/verify/_index|verify/]]:
Second-route check for L57 from the fresh-context adversarial round: a mass
audit of the Theorem 2 counter-model core on [1, 50000] (pairwise tree
disjointness exact, the completeness-failure inequality at four scales, ~33-38
pct mass per certified tree), a Lemma 8 ingredient battery on eight fresh bases
incl. the first honest m_1 < b case (base 71), and the honest class-1 minimum of
the base-1 pullback at k = 3 (53 > 26). Exit 0 = all attacks survived.

***

`main.py` checks the congruence, minimality, orbit, ray-clearance,
and census facts the proof's finite legs stand on. Exact integer
arithmetic; exit 0 = green.
