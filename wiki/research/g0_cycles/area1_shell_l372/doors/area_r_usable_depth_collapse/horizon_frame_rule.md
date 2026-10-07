---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/horizon_frame_rule
title: The finite frame rule proved across the horizon j = 10..13
desc: |
  Candidate theorem H: the four-case frame rule at depth index 8 with
  the one shared threshold triple (683, 8132, 15581) certifies every
  letter-valid interior three-unit configuration at j = 10, 11, 12, 13
  — Lemma E (corner reduction), Lemma R (exact O(1) staircase
  comparison), Lemma V (valuation witness). Discharges bar item 3's
  four remaining horizon levels. Checker:
  evidence/depth_free/horizon_rule_prove.py.
tags: []
sources: []
created: 2026-07-30T09:16:32Z
updated: 2026-10-07T21:24:50Z
---

# The finite frame rule proved across the horizon j = 10..13

***

**Standing: author-recorded, tier 0, audit open.** Candidate proof awaiting
adversarial audit. Composes L618(i),(iii) (tier 0 candidate), L372 / Theorem CG
(tier 0), L375(i) (tier 0), and L337 (tier 0) at their live ledger standing;
promotes no row.

**Vocabulary:** the four-case frame vocabulary (the F_0/F_3/F_2/F_1 cases, the
move convention, the trade) is
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/j8_frame_rule|j8_frame_rule]]'s,
used here with identical conventions — the move at `S_i` sends
`(e_{S_i}, e_{S_i+1})` to `(e_{S_i} + d_i, e_{S_i+1} - d_i)`, matching the
committed instrument (`evidence/depth_free/util/combined_frame.py`).

<!-- BEGIN PRECISE STATEMENT -->

**Candidate theorem H (horizon frame rule, standard cut, interior seams).**
Let `p_i/q_i` be the convergents of `log_2 3`, `D_i = 2^{p_i} - 3^{q_i}`, and
`s_j` the standard word at `(q_j, p_j)` with prefix heights `E_s`. Fix a level
`j` and a depth index `r < j - 1`, write `m = j - r`, `b = p_{r+1} + p_r - 2`,
and `K = K_{r,j}` for L618's depth continuant. Take three distinct interior
seams `1 <= S_1 < S_2 < S_3 <= q_j - 1` and signs `d_i ∈ {+1,-1}`; the move at
`S_i` changes `(e_{S_i}, e_{S_i+1})` to `(e_{S_i} + d_i, e_{S_i+1} - d_i)`;
assume the resulting word `w'` is letter-valid; put
`u_i = E_{S_i} - [d_i = -1]`. The four raw monomials are

    T_0 = (-1)^{r+1} K 2^b,
    T_i = sgn(D_r) d_i |D_r| 2^{u_i} 3^{q_j - 1 - S_i}   (1 <= i <= 3),

each slid at most once by `(e_2,e_3) -> (e_2 + k_i p_j, e_3 - k_i q_j)`, the sum
normalized by the coordinate minima `2^{m_2} 3^{m_3}` to give `C'`. With the
global trade fixed at `k_0 = 0`, select a staircase prefix by thresholds
`(A, B, C)`:

    F_0 : S_1 >= A                              k = (0,0,0,0)
    F_3 : S_1 <  A,  S_3 <= C                   k = (0,1,1,1)
    F_2 : S_1 <  A,  S_3 >  C,  S_2 <= B        k = (0,1,1,0)
    F_1 : S_1 <  A,  S_3 >  C,  S_2 >  B        k = (0,1,0,0)

These four cases are disjoint and total. Then for

    j ∈ {10, 11, 12, 13},   r = 8   (so m = 2, 3, 4, 5),
    (A, B, C) = (683, 8132, 15581)   — one shared triple for all four levels

every letter-valid interior three-unit configuration at level `j`, at both signs
of every seam, satisfies the three UC_mS(j,3) clauses: each of the four
normalized monomial magnitudes (with `K` and `|D_r|` counted as coefficients) is
strictly below `|D_j|/4`; `C' != 0`; and

    2^{m_2} C' ≡ 3^{-m_3} D_r rho(w')   (mod D_j),   m_2 >= 0,  m_3 <= 0,

so every exponent in the displayed unit chain is nonnegative and no modular
inverse is taken. Hence `0 < |C'| < |D_j|` and, since `D_j` is odd with
`3 ∤ D_j`, `D_j ∤ rho(w')`. The depth is admissible at each level:
`gcd(D_8, D_j) = 1`. The same residue/divisibility conclusion holds for
`3n + c`, `c ∈ {+1,-1}` — changing `c` negates the numerator and every collapsed
term, and no positivity inference is used.

**Exact base boundary and census convention.** This is an interior-only
standard-cut census: triples from `{1,…,q_j-1}`, excluding the wrap seam. It does
not count redundant linear cuts. Beside it, the all-cyclic absolute-seam census
uses the `q_j` cyclic seams, including the wrap, once each on the fixed standard
representative. At `j = 3,4,5,6` the all-cyclic absolute-seam census has
**80 / 1,760 / 85,280 / 187,408** formal signed configurations and the
interior-only standard-cut census has **32 / 1,320 / 79,040 / 176,800**; the
exact direct tables have zero letter-valid hits in both conventions. At `j = 3`
the false formal-exclusion boundary stays explicit: the interior convention has
two formal hits, with quotients 23 and 53; the all-cyclic convention has seven,
with quotients 23, 20, 53, 65, 85, 16, 61. This theorem claims the horizon
levels `j = 10,11,12,13`, never a replacement for those base tables, and never
the base levels `j = 4,5,6` where the known residuals live.

**Statement fences.** Standard convergent cells only: no semiconvergents, no
defect count `R >= 4`, no area-4 conclusion, no mixed `2+1` rung, no descent
certificate. The real **3n−1 twin** at `(K,A) = (7,11)` stays outside the
conclusion because `(7,11)` is not a convergent pair. The statement answers L5
only by consuming integrality and seam position jointly; it answers L118 only by
coupling the closure congruence to the conductor-size window; and, as L167
requires, it is an exclusion and makes **no descent claim**. No inversion modulo
`D_j`, no cut-selection margin, no wrap transport, no moving-quotient bound, no
Bajpai–Bennett input. Under the c-scaling covariance test the exclusion reads
residue/divisibility data and the strict coefficient window, never positivity or
any other scaling-covariant quantity alone. The base term is kept whole as
`K_{r,j}` (inverse-free); coprimality is the conductor clause
`gcd(D_r, D_j) = 1`, selected explicitly and claimed for no other pair — no
universal gcd claim is made (Theorem CG's `(j,m) = (11,7)` resonance stands).

**NOT claimed.** The uniform selector of bar item 4 (every Cond_3-failing
convergent level above the exact base) is not claimed here; the reduction note
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/selector_reduction|selector_reduction]]
converts it to two named size lemmas, and
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/selector_theorem|selector_theorem]]
proves it only as a conditional implication, without depth existence at every
level. No Archimedean bound on `K_{r,j}` beyond the exact finite comparisons at
these four levels is claimed.

<!-- END PRECISE STATEMENT -->

## The proof, in three lemmas

**Lemma E (corner reduction).** In each case, every normalized monomial upper
bound factorizes as `(a constant fixed by the case and the thresholds) x (a
single-coordinate factor)`. Therefore the maximum over the case rectangle is a
product of independent one-coordinate maxima, and each of those is either a
rectangle corner or the argmax of `R_s = 2^{E_s}/3^s` over an interval.

Two facts make the factorization work. First, `m_2` can be replaced by its value
at the rectangle's low corner — `min(b, E_lo - 1)`, the worst sign included —
because `E_S - 1 <= u <= E_S`; this decouples the sign and the `m_2`-setting seam
from the maximized coordinate. Second, an untraded defect's bound has the shape
`const · 2^{E_s} 3^{-s} = const · R_s`, and a `m_2`-setting defect's bound has
the shape `const · 2^{max(0,E_s-b)} 3^{-s}`, which is `3^{-s}` (strictly
decreasing) while `E_s < b` and `2^{-b} R_s` afterwards — so exactly **two**
candidates suffice. The whole endpoint leg is then eleven monomial families:

| case | `m_2` | `m_3` | families |
|---|---|---|---|
| F_0 | `min(b,u_1)` | `0` | `base`, `defect` |
| F_3 | `b` | `-1-S_3` | `base`, `defect` |
| F_2 | `min(b,u_3)` | `-1-S_2` | `base`, `defect12`, `defect3` |
| F_1 | `min(b,u_2)` | `-1-S_1` | `base`, `defect1`, `defect2`, `defect3` |

(The `m_2/m_3` table itself needs no computation: `u_1 <= u_2 <= u_3` because the
letters of `s_j` are 1 or 2; a traded defect has 2-exponent `>= p_j - 1 > b`, so
it never attains `m_2`; an untraded defect has 3-exponent `>= 0`, so `m_3` is set
by the last traded defect, or is `0` in F_0.)

**Lemma R (O(1) staircase comparison).** For `1 <= t < s <= q_j - 1`,

    R_s > R_t   <==>   (E_s - E_t) q_j > (s - t) p_j,

and equality is impossible. *Proof.* `R_s > R_t` iff `E_s - E_t > (s-t) alpha`
with `alpha = log_2 3`. Since `|alpha - p_j/q_j| < 1/(q_j q_{j+1})` and
`0 < s - t < q_{j+1}`, the perturbation is smaller than the `1/q_j` granularity
of `(E_s-E_t) - (s-t)p_j/q_j`, so the integer test and the real comparison agree.
Equality `(E_s-E_t)q_j = (s-t)p_j` would force `q_j | (s-t)` since
`gcd(p_j,q_j) = 1`, impossible for `0 < s-t < q_j`. ∎

Consequently the argmax scans are small-integer work: the endpoint leg costs
`O(q_j)` small-integer comparisons plus a constant number of exact big-integer
comparisons. This is what makes `q_13 = 190,537` tractable where a
two-dimensional sweep (`~2.6·10^9` rows in F_2 alone) is not.

**Lemma V (valuation witness).** In F_1/F_2/F_3 the last traded defect has
normalized 3-exponent `0` and coefficient `|D_r|` with `3 ∤ D_r`, while every
other term has strictly positive normalized 3-exponent (`1+S_h` for the base,
`S_h - S_i > 0` for earlier traded defects, `q_j + S_h - S_i > 0` for later
untraded ones). So `v_3(C') = 0` and `C' != 0`, **with no computation at any
level**. In F_0, `v_3(base) = v_3(K_{r,j})` and `v_3(defect i) = q_j - 1 - S_i`
strictly decreasing in `i`, so the 3-adic minimum is unique except on the single
slice `S_3 = q_j - 1 - v_3(K_{r,j})`, where

    v_3(K_{r,j}) = 0    for odd  m = j - r,
                 = q_r  for even m,

from `3 | A_n`, `3 ∤ B_n`, and L618's recurrence `K_n = A_n K_{n-1} + B_n K_{n-2}`
with `K_{r,r+1} = 1`. On that slice: if the minimal 2-valuation is attained an
odd number of times, dividing by `2^v` leaves an odd sum, so `C' != 0`. If it is
attained an even number of times then `u_1 = b` — because `u_3 > b` excludes
`u_3`, `b = u_2 < u_1` contradicts `u_1 <= u_2`, and `u_1 = u_2` forces
`S_2 = S_1 + 1`, `e_{S_2} = 1`, `(d_1,d_2) = (+1,-1)`, whose two moves drive
`e_{S_2}` to `-1`, contradicting letter-validity. The `u = b` height solutions
are finitely many (at most two: `E_s = b` with `d = +1`, `E_s = b+1` with
`d = -1`), and for each the block `X_0 + X_1 + X_2` has 2-valuation
`min(v_2(X_0+X_1), u_2 - b)` except at the finitely many `u_2 - b =
v_2(X_0+X_1)` solutions, which are computed exactly; the block valuation stays
strictly below `v_2(X_3) = u_3 - b`, so `v_2(C')` is finite and `C' != 0`. ∎

## The exact finite data

Depth `r = 8` at every level, so `b = p_9 + p_8 - 2 = 25,779` is level-invariant.

| j | q_j | p_j | m | log2\|D_j\| | log2 K_{8,j} | gcd(D_8,D_j) | tightest family | \|D_j\|/(4M) |
|---:|---:|---:|---:|---:|---:|:---:|---|---:|
| 10 | 31,867 | 50,508 | 2 | 50,490 | 25,782 | 1 | F_0.base | 975.05 |
| 11 | 79,335 | 125,743 | 3 | 125,724 | 101,018 | 1 | F_0.base | 196.74 |
| 12 | 111,202 | 176,251 | 4 | 176,232 | 151,526 | 1 | F_0.base | 138.06 |
| 13 | 190,537 | 301,994 | 5 | 301,970 | 277,270 | 1 | F_0.base | 1.443 |

The `|D_j|/(4M)` column is the slack of the tightest family at the SHARED
threshold triple. `A = 683` is the *minimal* admissible `A` at `j = 13`, so
`F_0.base` is necessarily within `O(1)` of critical there: the 1.443 measures the
choice of a minimal threshold, **not** saturation of the depth. The honest
headroom measure is the feasible-window width `C - A ≈ 14,900`, which holds at
every horizon level (see the bar-item-4 reduction note: `r = 8` remains
admissible at least through `j = 30`).

Per-level minimal `A`, maximal `C`, and the feasible `B` interval, derived from
all eleven families (not just the base):

| j | A | C | B interval |
|---:|---:|---:|---|
| 10 | 678 | 15,587 | [1,354, 14,909] |
| 11 | 679 | 15,585 | [1,357, 14,906] |
| 12 | 679 | 15,585 | [1,358, 14,906] |
| 13 | 683 | 15,581 | [1,366, 14,898] |

so the shared triple `(683, 8132, 15581)` lies in every level's feasible box.

The F_0 tie slice, closed at every level (all quantities exact):

| j | m | v_3(K_{8,j}) | tie slice S_3 | `u=b` shapes | v_2(X_0+X_1) | worst block v_2 | v_2(X_3) |
|---:|---:|---:|---:|---|---:|---:|---:|
| 10 | 2 | 665 | 31,201 | (16265,−1) | 1,054 | 2,108 | 23,672 |
| 11 | 3 | 0 | 79,334 | (16265,−1) | 1,054 | 2,108 | 99,961 |
| 12 | 4 | 665 | 110,536 | (16265,−1) | 1,054 | 2,108 | 149,415 |
| 13 | 5 | 0 | 190,536 | (16265,−1) | 1,054 | 2,108 | 276,212 |

The `u = b` shape is the same at all four levels because standard words are
prefixes of one another (`s_j = s_{j-1}^{a_j} s_{j-2}`), so `E_s` is
level-independent below `q_{j-1}`; and the block valuations `1054 = p_8` and
`2108 = 2p_8` are level-independent because, modulo `2^{p_8}`, `-K_{8,j}` and
`d_1 D_8 3^{q_j-1-16265}` cancel exactly one `p_8`-block deep.

## Controls run beside the proof

`L618(i)` verified exactly at all four pairs `(8,10), (8,11), (8,12), (8,13)`
(new: charted at these pairs, not previously checked). Roughly 150 letter-valid
configurations per level — case corners, threshold boundaries, the tie slice, and
random rows — certified end-to-end with a full `rho(w')` rebuild and both
congruence links; the local letter-validity rule cross-checked against full-word
rebuilds. Self-test: at `j = 8, r = 6, (A,B,C) = (64,229,293)` the corner
reduction reproduces the j = 8 dossier's four worst endpoints exactly
(`K·2^466`, `K·2^203·3^64`, `K·2^102·3^230`, `K·3^294`), and Lemma R agrees with
exact rational comparison on a two-dimensional sample.

## Runnable check

Run, from the door's `evidence/depth_free/` directory:

```sh
python3 horizon_rule_prove.py
# EXIT=0, "ALL SECTIONS PASSED"; self-test only: --selftest-only
```

The report is written to `output/horizon_rule_prove_output.json`. Expected
runtime is about one minute.
