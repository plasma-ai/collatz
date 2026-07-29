---
name: wall/chains/L214_vr1_kill/evidence
desc: |
  Machine evidence for L214: LTE instances of Lemma M with exact
  Phi-partner replay on all 422 primary chains, the Corollary M2
  congruence, in-cap anchor uniqueness and sign-negation of bar
  attainers, the K1.3 per-residue minima identities, and the
  uncapped K2 tower family with its exact 3^4 2^{2t} gap.
tags: []
sources: []
created: 2026-07-23T20:39:16Z
updated: 2026-07-23T20:39:16Z
---

# wall/chains/L214_vr1_kill/evidence

[[wall/chains/L214_vr1_kill/_index|..]]

[[wall/chains/L214_vr1_kill/evidence/main.py|main.py]]:
Exact-integer verifier (no floats, exit 0 = green, ~0.5 s full /
~0.2 s --quick): Lemma M's LTE units and the Phi-partner identity on
all 422 primary chains, the M2 congruence, Lemma A's unique bar
attainers at sign-negated anchor residues (14/16), the -1
bar-attainer family replayed at all 12 in-range members, Theorem
K1.3's per-residue minima identities on all 205 in-cap cells, the
uncapped K2 tower family at t = 1..10 (gap exactly 3^4 2^{2t}, match
depth 2t), the K1.4 fringe counts, and in full mode the extended
319310-word blocked hunt locating exactly the three certified K2
undercuts plus the Lemma Q offset census.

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
