---
name: theory/wall/chains/L214_vr1_kill/evidence
desc: |
  Machine evidence for L214: LTE instances of Lemma M with exact
  Phi-partner replay on all 422 primary chains, the Corollary M2
  congruence, in-cap anchor uniqueness and sign-negation of bar
  attainers, the K1.3 per-residue minima identities, and the
  uncapped K2 tower family with its exact 3^4 2^{2t} gap.
tags: []
sources: []
created: 2026-07-23T20:39:16Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/chains/L214_vr1_kill/evidence

[[theory/wall/chains/L214_vr1_kill/_index|..]]

[[theory/wall/chains/L214_vr1_kill/evidence/main.py|main.py]]: ...

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green)
checks, in order: Lemma M's units u_r = (2^{3^{r-1}} + 1)/3^r for
r <= 8 (integrality, 3 nmid u_r, v_3 exactly r) with the Phi-partner
start-value identity replayed on all 422 primary chains (r <= 4,
E <= 20, both signs); Corollary M2's congruence v_0' == -v_0 mod 2^k
for k <= min(E, 6); Lemma A in-cap -- every bar attainer unique in its
class at the fixed anchor residue, the two signs' anchors exact
negatives, counts 14 (+1) / 16 (-1); the -1 bar-attainer family
replayed at all 12 in-range members with the margin identity; Theorem
K1.3 on all 205 in-cap (pair, k, residue) cells -- unblocked partner
minima equal negated source minima exactly, blocked partners at
rho >= 2^E; and the K2 tower family at t = 1..10 with no enumeration
cap -- both words realized, W_t blocked, gap exactly 3^4 2^{2t} and
match depth exactly 2t.
