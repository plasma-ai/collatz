---
name: theory/wall/chains/L215_vr2_rotation_kill/_proof
desc: |
  Proof of L215 (VR2 rotation kill): Lemma R by
  lifting-the-exponent at p = 3 (exact valuation of both rotation
  units, order ladder v_3(g_r^m - 1) = r + v_3(m)), injectivity of
  the residue walk on one period, and realization of every AP
  member by the tower; Theorem K by exhibiting the rotating bar
  witness at the offending residue; the VR3/VR4 reductions by
  L212's collapse and L214's transport identity.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T20:45:33Z
---

# theory/wall/chains/L215_vr2_rotation_kill/_proof

[[theory/wall/chains/L215_vr2_rotation_kill/_index|..]]

***

Notation as on the claim page; the peel, tower, and collapse are
[[theory/wall/chains/L212_chain_structure_theorem/_index|L212]] Theorems D, T, V;
Lemma L and the shift are
[[theory/wall/chains/L213_last_letter_shift/_index|L213]]; Lemma M, Lemma A, and
the attainment APs are [[theory/wall/chains/L214_vr1_kill/_index|L214]].

**Lemma R.** (i) By lifting-the-exponent at p = 3 (3 | 4 - 1, the
exponent 3^{r-1} coprime concerns vanish since LTE at odd p needs
only p | a - b and p nmid a, b):
v_3(4^{delta_3(r)} - 1) = v_3(4 - 1) + v_3(3^{r-1}) = 1 + (r - 1)
= r exactly. So g_r = 4^{delta_3(r)} == 1 (mod 3^r) and
!= 1 (mod 3^{r+1}). For m >= 1, LTE applied to a = g_r, b = 1
(3 | g_r - 1, 3 nmid g_r) gives
v_3(g_r^m - 1) = v_3(g_r - 1) + v_3(m) = r + v_3(m). Hence
g_r^m == 1 (mod 3^{r+j}) iff v_3(m) >= j: the order of g_r modulo
3^{r+j} is exactly 3^j.

(ii) *Realization.* For c = +1, E = 2m: 2^E == 1 (mod 3), so
v_0 = (2^E - 1)/3 is a positive integer, odd (2^E - 1 is odd,
so (2^E - 1)/3 is odd; E = 2 gives v_0 = 1), and
its whole charter block is 3 v_0 + 1 = 2^E -> 1 with full
extraction e = E: the word is (E) and rho = 2^0 = 1 = bar_3(1).
Likewise c = -1, E = 2m + 1: 2^E == -1 (mod 3),
v_0 = (2^E + 1)/3, word (E), rho = 1. *Injectivity and coverage.*
Within one family, for m > m':
v_0(m) - v_0(m') = 4^{m'} (4^{m - m'} - 1)/3 (up to the sign
convention the same expression at c = -1 with 2^E in place of
4^m), and by (i) at r = 1, v_3((4^{m - m'} - 1)/3) = v_3(m - m').
So v_0(m) == v_0(m') (mod 3^j) iff m == m' (mod 3^j): the first
3^j members are pairwise distinct mod 3^j -- 3^j values, full
coverage of Z/3^j, each residue exactly once.

(iii) The bar witness of the attainment class is unique with the
all-ones-prefix word ([[theory/wall/chains/L214_vr1_kill/_index|L214]] Lemma A),
and every AP member is realized: tower level 0 is the completion
congruence 2^E == c bar_3(r) (mod 3^r), which the AP solves (at
c = -1 this is the family proved in L214's Lemma A; at c = +1 the
AP E == r + delta_3(r) descends from it under Phi^{-1}, same
proof), and levels i >= 1 are the conditions of the all-ones
suffix words, each itself a bar word of lower r whose level-0
congruence holds on the same AP (the machine leg certifies every
member used by tower plus full replay). Each AP step multiplies 2^E
by g_r, so
v_0bar(t) - v_0bar(s) = 2^{E_0} (g_r^t - g_r^s)/3^r has
v_3 = v_3(t - s) + r - r = v_3(t - s) < j for t != s (mod 3^j):
injective on one period, hence full coverage of Z/3^j in the first
3^j steps. QED.

**Theorem K.** Let g(y) > 0 for some y in Z/3^j and fix a sign c.
By Lemma R(ii) some member of the r = 1 family at sign c has
v_0 == y (mod 3^j); it is realized with rho = 1 = bar_3(1). Then
G(c; j, g) demands 1 >= 1 + g(y) > 1 -- false. So G(c; j, g) fails
at both signs, and a valid floor has g <= 0 pointwise, hence is
implied by rho >= bar_3(r) (the blind bar bound, word arithmetic:
E_{i-1} >= i termwise). For the r-restricted variant, replace the
r = 1 family by Lemma R(iii)'s rotating bar witnesses at that r:
every residue mod 3^j is hit at rho = bar_3(r), so the same one-line
refutation runs. QED.

**VR3 reduction.** A coupled reading g(r, E, v_0 mod 3^j) factors
through (r, E, rho mod 3^{r+j}, c) by Theorem V (from the margin
identity, v_0 == 3^{-r} (2^E - c rho) mod 3^j, and (r, E, c) are
class data). Fix a realized class: the largest constant floor valid
on it is mu_c(r, E), attained by the minimizing chain, and any
residue-reading floor is <= its value at the minimizer's residue, so
the maximal valid VR3 floor is the minimum of rho - bar_3(r) per
(class, residue mod 3^j), whose minimum over residues is the mu
table: at the class grade the maximal valid VR3 family is exactly
the mu table. Its
sign-variance is the C2'b question -- Direction A settled by
[[theory/wall/chains/L213_last_letter_shift/_index|L213]] Theorem S+, Direction B
the terrain of [[theory/wall/chains/L216_direction_b_confinement/_index|L216]] --
plus the per-residue refinement, settled sharply by
[[theory/wall/chains/L214_vr1_kill/_index|L214]] at 2-adic residues (relabeling off the corner, real
failure on it, class-min grade open as posed); at residues mod 3^j
L214 supplies only Corollary M3's affine relabeling. At the class
grade no further kill theorem is needed: there VR3 IS the face-B
object.

**VR4 reduction.** A bracket floor reads v_0's size window together
with residue data. Its value face transports across the sign pairing
by the exact identity v_0' = u_r 2^E - v_0
([[theory/wall/chains/L214_vr1_kill/_index|L214]] Lemma M): windows map to
windows under one affine map depending only on (r, E). Its residue
faces are exactly VR1 (mod 2^k, via Corollary M2) and VR2 (mod 3^j,
via Corollary M3) -- the first reduced to anchors + relabeling +
corner by L214, the second empty above bar by Theorem K here. So
VR4 carries no sign content beyond the same face-B object. QED.
