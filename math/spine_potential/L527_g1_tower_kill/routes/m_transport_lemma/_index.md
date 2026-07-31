---
name: spine_potential/L527_g1_tower_kill/routes/m_transport_lemma
desc: |
  Isolates the single non-circular residue in the measure-to-pointwise
  gap: at frozen m, deep g-events lie on one progression mod 2^{k-2}
  (elementary LTE), with the one-step closed form
  d' = v2(oddpart(3^d m - 1) + 1). Machine-refuted neighbors recorded
  exactly (raw-depth repulsion, per-window positivity, per-event spend
  floors — all false). The finite excess cap E <= 1 is refuted by the
  exact witness M=125687199 (depth pair (27,29), E=2); depth statistics
  concentrate in the u=3 phase class, so the surviving pose is
  anti-concentration within that class at higher moduli.
tags: []
sources: []
status: open
created: 2026-07-31T17:35:00Z
updated: 2026-07-31T17:35:00Z
---

# spine_potential/L527_g1_tower_kill/routes/m_transport_lemma

[[spine_potential/L527_g1_tower_kill/routes/_index|..]]

***

**Status: open route (tier 0 throughout, author-recorded). Owner: the
L527 front; g1's clearance calculus is the schedule supplier.**

## The mechanism

The measure-to-pointwise gap (link 5 of
[[spine_potential/L527_g1_tower_kill/routes/fixed_point_return_composition/_index|fixed_point_return_composition]])
prices deep 2-adic returns to −1 along the realized schedule. This
route isolates its single non-circular residue. HELD HALF (elementary
LTE): at frozen odd m, the deep g-events of the continuation lie on ONE
arithmetic progression mod 2^{k−2}. ONE-STEP CLOSED FORM: the next
anchor depth is exactly

d' = v2(oddpart(3^d m − 1) + 1),

verified on 25,951 consecutive-anchor pairs (sign mutation fires on
18,512). The remaining content — the actual lemma candidate — is that
the anchor-hop inhomogeneity 2^g − 1 cannot re-zero the LTE phase at
budget-relative depths cofinally along the tracked continuation.

## Machine-refuted neighbors (recorded so nobody re-walks them)

- Raw-depth repulsion is FALSE: minimum deep-deep gaps grow only
  linearly in k (witness M = 871).
- Per-window positivity is FALSE: 173 zero-fresh-bit luck windows in
  20,108 (rate 0.0086).
- Per-event spend floors are FALSE: seed 27's excess window costs zero
  fresh bits. All surviving conversions must be AMORTIZED.
- The finite excess cap "E ≤ 1" is FALSE: exact witness M = 125687199
  (bitlen 27) reaches x = T^9(M) = 536870911 = 2^29 − 1, so
  v2(x+1) = 29 and excess E = 2; independently replayed (orbit reaches
  1 after 295 shortcut steps; replay maximum E = 2). The complete
  census below 2^24 (8,388,607 odd seeds) has maximum E = 1, and
  62,843,598 further odd seeds precede the witness — the cap was a
  finite-census artifact. Any transport statement must price ≥ 2 bits
  of excess and cannot cite the old cap.
- Cross-class uniformity of next-depth statistics is FALSE, in the
  strongest way: on the battery, u := ((3^d m − 1)/2^g) mod 4 = 1
  forces d' = 1 (78/78 post-deep pairs) and u = 3 carries every
  d' ≥ 2 event (7/7) — a direct residue consequence of the closed
  form. Depth is maximally concentrated in one normalized phase class.

## The posed sub-problem

Anti-concentration WITHIN the u = 3 class at higher moduli: stratify
3^d m mod 2^{g+j} for j > 2 along tracked continuations and pose the
lemma that no realized schedule keeps its phase in the deep cosets
cofinally at budget-relative depth. Three coordinate presentations are
on the record for the attack: SHAPE L (amortized residue-IFS escape,
credit engine the staircase carry s_2(k)), SHAPE R (M-transport), and
(RES) the E≥2-resilient finiteness form with its circularity audit.

## Polarity fact (standing pre-kill, two-line proof)

The word map is a measure isomorphism (Z_2, Haar) → iid bits, so
sup_t v2(x_t+1) = ∞ Haar-a.e.: raw accumulation at −1 is
measure-GENERIC, and the kill must prove integers measure-EXCEPTIONAL.
Every generic-side conversion body (equidistribution, effective
Borel–Cantelli, unique ergodicity) is pre-killed as the exclusion step;
only fixed-object/finiteness conclusions are admissible.

## Lens

Sign-site (machine-demonstrated): deleting the +2^t term retargets the
identical machinery at the 0 fixed point, where the event is free — the
+1 selects WHICH fixed point costs; the inhomogeneity 2^g − 1 is
identically zero at c = 0. Ghost: cylinder-computed quantities do not
parse (L34, tier 1). Twin: the 2^g + 1 mirror is open with no cycle
content.

## What would sharpen it

(i) The higher-modulus stratification above (first cheap probe: exact
class counts at j = 3..6 on the existing pair battery); (ii) a one-step
lemma attempt from the closed form — the tracked continuation cannot
supply oddpart(3^d m − 1) ≡ −1 mod 2^large for free twice; (iii) the
E ≥ 2 witness family: is 125687199 the least, and does the witness
density match the two-completion price O(0.1)/band above 2^24?
