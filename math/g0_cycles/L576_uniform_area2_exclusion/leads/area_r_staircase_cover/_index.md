---
name: g0_cycles/L576_uniform_area2_exclusion/leads/area_r_staircase_cover
desc: |
  The staircase cover is r-free: for r moved seams the r+1 decreasing
  0/1 shift vectors close the family with L576's own constants and
  witnesses; all r-dependence collapses into one linear condition
  Cond_r(j), which at r = 2 reproduces Cond2 exactly. r = 3 is closed
  at Cond_3 levels (exhaustive cover over 4,682,360 seam triples at
  j = 7; direct scan of all 37,458,880 configurations, zero hits) --
  NOT the four-term S-unit frontier. The named gap is the depth-m
  collapse W_mS (m >= 3) where Cond_r fails.
tags: []
sources: []
status: open
created: 2026-07-29T21:45:00Z
updated: 2026-07-29T22:33:42Z
---

# g0_cycles/L576_uniform_area2_exclusion/leads/area_r_staircase_cover

[[g0_cycles/L576_uniform_area2_exclusion/leads/_index|..]]

[[g0_cycles/L576_uniform_area2_exclusion/leads/area_r_staircase_cover/evidence/_index|evidence/]]: Exact-integer checks for the area-r staircase cover lead. main.py runs the
balanced-word fact, Cond_r at r = 2..5, the exhaustive r = 3 cover at j = 7,
the r = 3 certificate/witness/collapse/unit-chain checks at j = 7 and 9, and
the exhaustive r = 3 hit search at j = 4,5,6. r3_direct_j7.py is the
definition-first exhaustive rho-divisibility scan of all 37,458,880
three-defect configurations at j = 7 (no cover, no certificate).
r4_wall_test.py is the falsification attempt at r = 4,5.

***

**Standing: candidate derivation awaiting adversarial audit; author-recorded,
tier 0, no id minted.** Imports: L372 (tier 1) for (S), (V), θ, the Wronskian
(4) and the balanced-necklace facts; L576's Lemmas C1/N/AC for the collapse and
normalization; nothing else. Not a proof of any shell theorem, of L526, or of
the conjecture.

## The three structural facts

1. **The size side does not see r.** With r defects at seams s_1 < … < s_r the
   collapsed integer has r+1 monomials — the Wronskian monomial plus one per
   seam, forming a staircase (2-exponents V_m non-decreasing, 3-exponents
   q−s_m strictly decreasing). Under Lemma N's shift u^{(k)} = (0, 1^k, 0^{r−k})
   each frame's worst excess over its common base is one of
   `1 + (4/15)ℓ`, `1 + (11/60)ℓ`, `1`, and every remaining excess is dominated
   by the same (R) as at r = 2, because each bound consumes only
   `V_m − V_{k+1} ≤ (s_m − s_{k+1})α + 3.2` and one θ — never the seam count.
   So the binding requirement is still (K1) `40^15 · 2^4 < 49^15`: **raising r
   needs no new Diophantine input.**

2. **The witness side does not see r either.** Frames k ≥ 1 have exactly one
   f-zero, so W3 fires unconditionally. Frame k = 0 uses W2 when the V-tie count
   is odd and W4 when it is 2 — and V-ties are **at most 2-fold at every r**
   (a 3-fold tie would need d₂ = +1 and d₂ = −1). The generalized W4 needs
   `#{m ≥ 3 : V_m = V₁+1}` even, and that count is **always 0**: it would force
   two consecutive letters equal to 1, which a balanced necklace cannot have
   (the 1s have frequency (2q_j − p_j)/q_j → 2 − α = 0.4150 < 1/2).

3. **All the r-dependence is one linear level condition.**

       Cond_r(j)  [a_j >= 2] :  q_j - r q_{j-1} >= (r+1) log3 q_{j+1} + (r+1) log3 49

   exact integer form `3^{q_j - r q_{j-1}} >= 49^{r+1} q_{j+1}^{r+1}`. Every
   configuration fires a frame under Cond_r: if all inner gaps
   g_k = s_{k+1} − s_k are below q′ + Q + C then the spread s_r − s_1 is below
   (r−1)(q′+Q+C) ≤ q − q′ − Q − C, so the k = r frame fires; the V₁ ≥ p′−1
   branch and the large-gap branches close the rest.

## The r = 2 consistency check that makes this credible

At r = 2, Cond_r reads `q − 2q′ ≥ 3Q + 3log₃49 = 3Q + 10.63`, which is exactly
what L576's own `Cond2 = 3Q + 11` delivers, and the four frames are exactly
T2 / X2 / H2a / H2b. The generalization reproduces the incumbent machinery at
every point rather than replacing it.

## Verified surface (exact integers, re-runnable)

| check | result |
|---|---|
| no doubled 1 in any standard word, j = 2..13 (cyclically either) | holds; frequency 0.4150 |
| Cond_r exactly, r = 2..5, j ≤ 14 | r=2: {7,8,9,10,11,14}; r=3: {7,9,14}; r=4: {7,9,14}; r=5: {9,14} |
| r = 3 cover, exhaustive over interior seam triples at j = 7, both d₁ branches | 4,682,360 triples, **0 uncovered** |
| r = 3 certificate + witness + collapse identity + unit chain, j = 7 and j = 9 | 208 configs each, all legs pass; witnesses W3 183/184, W2 21/20, W4 4 |
| r = 3 direct exhaustive ρ-divisibility scan at j = 7 | 37,458,880 configurations, **0 hits** |
| r = 3 exhaustive hit search at j = 4,5,6 (Cond₃ false) | 1,760 / 85,280 / 187,408 configs, 0 hits, 0 letter-valid hits |
| falsification attempt at r = 4, 5 (j = 7, 9), sampled + structured | 1,763,888 configs, 0 hits |

## Candidate consequence at r = 3

**Candidate (awaiting adversarial audit):** at every convergent level j
satisfying Cond₃(j), no word obtained from a rotation of s_j by three signed
unit height defects at three distinct cyclic seams has D_j | ρ(w′). This is the
three-distinct-unit-seam component of metric area 3 only — the mixed
(magnitude 2 + unit) and single-seam magnitude-3 components are separate legs,
the latter being L587's ground.

The corpus's live scope note is "area 3 is open" (L576 `_proof.md` §8). This
lead moves that to: **closed at the high-partial-quotient convergent levels;
the rest reduces to one named identity.**

## Barrier fences, answered

- **Theorem S (L372 clause (iii)) — the area-4 sign wall.** The fence says the
  3n−1 twin is realized at area 4 (area 3 minimized over rotations), so a
  sign-uniform push past area 4 is false as stated. The predicate here IS
  sign-uniform, so the fence is answered **by cell**: the twin's realization
  sits at (q,p) = (7,11), which is not a convergent cell — verified directly
  (D = 2¹¹ − 3⁷ = −139, ρ = 2363 = 17·139, so the twin hit is real and the
  statement above cannot reach it). The statement is fenced to convergent cells.
  **No area-4 claim is made**: Cond₄ holds at j = 7,9,14 and this derivation
  formally applies there, but the door's fence sits at exactly that radius with
  an unpinned area convention, so r ≥ 4 is a question for the door.
- **Bajpai–Bennett obituary.** Untouched: the moving quotient C = tD is never
  bounded or factored: the argument constructs a congruent nonzero
  representative in (−|D|, |D|). This is why r ≥ 3 is not a four-term S-unit
  problem.
- **L5 / L118 / L167 / Theorem M.** As at r = 2: integrality and positional seam
  data are consumed jointly, every exclusion couples the closure congruence to
  the global conductor window, no decrease certificate occurs, and the statement
  stays inside the top m-band shell.

## Corrects a live lead

`spine_potential/L526_no_nontrivial_t_cycles/leads/straddle_class_frontier`
already records the two facts that r moved seams give r+1 collapse monomials and
that r is the difficulty ladder. But it classifies r ≥ 3 as "the four-term
S-unit frontier". That classification is wrong: the staircase cover reaches it
with unchanged constants. The straddle lead should be amended and the r ≥ 3 door
re-priced against Cond_r and W_mS rather than against S-unit theory.

## The one named obligation

> **W_mS (m ≥ 3).** An identity
> ρ_j D_{j−m} − ρ_{j−m} D_j = ±3^a 2^b · T, with T an explicit S-unit sum whose
> gcd with D_j is 1 at the levels where the shallower collapses fail.

Cond_r is false whenever a_j < r, which is most levels; those need a deeper unit
collapse exactly as a_j = 1 needed W2S at r = 2. This is the whole remaining gap
between this lead and an area-r shell theorem, and it is claim-sized.
