---
name: theory/wall/wallb/value_law
desc: |
  The ladder/spine value-law stratum: the margin-Collatz anchor
  law and the three-way decomposition comparison (L253), the
  mu-equality locus of the trailing-one ladder (L243), the
  letter-residue shift invariance and its V-table period (L254),
  the spine-growth skeleton and frontier law (L264), and the
  cycle dichotomy mechanism for INTO-u spine growth (L272).
tags: []
sources: []
created: 2026-07-23T23:05:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/value_law

[[theory/wall/wallb/_index|..]]

[[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243_mu_equality_locus/]]: L243 (mu-equality locus of the trailing-one ladder): LS -- the
census minimum mu_c(r+1, E') is the min of the trailing-ladder
branch (bijective with the (r, E'-s) chains) and the loop-free
branch; LS-REC -- the loop-free branch recurses over INTO-u
censuses at the non-leaf preimages of 1; EQ-CHAR -- minima
preservation iff the ladder weakly undercuts every u-anchored
branch. Counts rise 3,5,6,7,8 (c = -1), fall 3,3,2,1,1 (c = +1);
(5,+1) 2-cycle law rho'' = 25 rho + 7 2^E. Proved; map: M_{q,c}.

[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253_margin_collatz_comparison/]]: L253 (margin-Collatz lemma + three-way comparison): a trailing
anchor self-loop exists iff q + c is a 2-power, letter v_2(q+c);
appends obey rho' = q rho + 2^E with margin fixed point s = c; at
q = 3 only, the margin map is the Collatz step. Admitting sets
{q : q - 1 a 2-power} (c = -1), {2^e - 1 : e >= 2} (c = +1,
composite 15 included). Corner pairing depth 2t = offset-lattice
depth k; the 2-adic and 3-adic reads are ends-complementary.
Proved; map: M_{q,c}, INTO-1 chains.

[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254_letter_residue_shift_invariance/]]: L254 (P1 letter-residue shift invariance): realized INTO-a walk
words are unions of full per-letter residue classes mod
D_r = ord_{q^r}(2) -- engine q^r | 2^{D_r} - 1 with an exactly
tight r-1 downstream budget; D_r = 2 3^{r-1} at q = 3 derives the
V-table period; the EQ comparison modulus is D_{r+1}; strip/tail
decomposition of the equality locus; c = +1 collapse: the
first-fail killer stabilizes at the u = 5 gate, discount 4.
Proved; map: M_{q,c}.

[[theory/wall/wallb/value_law/L264_spine_growth_skeleton/_index|L264_spine_growth_skeleton/]]: L264 (spine-growth skeleton): rung/spine budgets B_u(r) and
ladder-defined B~_u(r); the frontier law E_fail(r) =
min_u[e_u + B~_u(r)] - s at all 14 (sign, r) pairs with strict
undercuts; value-law form forced by the r = 4, c = -1 entry tie
(argmin not unique); monotone floor B_u(r+1) >= B_u(r) + 1; P1
box corollary (B attained in [1, D_r]^r); honest-negative
mechanism probe (dB wobbles in {1, 2, 3, 4}, no period r <= 7).
Proved; map: M_{q,c}.

[[theory/wall/wallb/value_law/L272_cycle_dichotomy_mechanism/_index|L272_cycle_dichotomy_mechanism/]]: L272 (cycle dichotomy mechanism): INTO-u chains are forward
T_c-orbits, so a revisit forces a T_c-cycle through u and
off-cycle u gives simple chains; every frontier rung is
off-cycle (window-free), so the cycle-riding route to dB
periodicity is unavailable. Rung-price identity s = v_2(q + c)
= the anchor loop letter; B_1(r) = s r (c = -1 all r, c = +1
certified r <= 10); anchor-entry lemma; pigeonhole floor; q = 3
cycle inventory (three cycles vs one). Proved; map: M_{q,c}.

***

The value-law stratum reads the wall's census objects — the minima
mu_c(r, E) of the anchored chain tables and their INTO-u relatives —
through exact structural laws: which anchors carry trailing
self-loops (the margin-Collatz law), when the trailing-one ladder
preserves minima (the equality locus), how letter residues shift
without changing verdicts (the V-table period), what law governs the
census failure frontier (the spine-growth skeleton), and what
mechanism the spine's growth increments do and do not admit (the
cycle dichotomy). The stratum's theorems are exact and
machine-checked; its named opens — the equality criterion and the
spine-growth mechanism — are filed as doors on their claims.
