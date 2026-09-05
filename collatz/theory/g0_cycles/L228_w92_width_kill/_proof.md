---
name: theory/g0_cycles/L228_w92_width_kill/_proof
desc: |
  Proof of L228 (Theorem 5'): the Theorem-21' width test as consumed, the
  certified premise at m2 = 91 and floor X0, the nine-row kill table with
  certified enclosure separations, and the survivor analysis at the corner
  cell.
tags: []
sources: []
created: 2026-07-23T16:55:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g0_cycles/L228_w92_width_kill/_proof

***

## Setting

Notation as in [[theory/g0_cycles/L227_w92_cor5_population/_proof|L227's proof]]: the
shortcut map C, an m-cycle's exponent data (K, A = K + L), delta = log2(3), the
margin Lambda_K = eps(K) ln2 at a pinned pair (K, ceil(K delta)), the verified
floor X0 = 2^71 - 1, and the corner cell (q', p') = (q_43, p_43). By L227, under
C2/C7/C8 every hypothetical 92-cycle at the verified floor sits at one of
exactly nine exponent pairs, listed there with their margins Lambda_K.

## The instrument: Theorem 21' (consumed, not re-proved)

Theorem 21' (claim L183, the repaired Hercher window bound) states: for an
m-cycle with all elements > xbar > 765 at exponent pair (K, ceil(K delta)) and
admissible window length m2,

    Lambda_K < W_rep/3, W_rep/3 = B1/3 + wsum(K, m2), wsum(K, m2) =
    Sum_{l=1}^{m2} 1/(2^{v_l} - 1), v_l = (l/m) K (delta - 1)/(delta^l - 1),
    B1/3 = 1/xbar for m2 = m - 1, B1/3 = (97(m - m2) + 73)/(162 xbar) for m2 <=
    m - 2,

subject to the premise S(m2) log2((162/97) xbar) <= (m2/m) K, where S(x) =
(delta^x - 1)/(delta - 1). Contrapositively: a candidate pair whose margin
Lambda_K is certified to EXCEED W_rep/3 admits no m-cycle above the floor xbar
-- the pair is killed.

## Premise verification (m = 92, xbar = X0, m2 = 91)

The premise's left side is a fixed number once m2 and xbar are fixed; its right
side (91/92) K grows in K. Certified enclosures:

    S(91) log2((162/97) X0) = 1.9515e20 <= 2.0340e20 = (91/92) q',

and q' is the least K in the population (C8 anchors the population at q'), so
the premise holds at all nine candidates; the machine leg nonetheless certifies
each of the nine directly. The test is therefore admissible at m2 = 91 for the
whole table.

## The kill table

At m2 = 91 the branch is m2 = m - 1, so B1/3 = 1/X0 and W_rep/3 = 1/X0 + wsum(K,
91). For each candidate (numbering as in L227's table):

| # | Lambda_K | W_rep/3 = 1/X0 + wsum | verdict (certified margin) |
|---|----------|-----------------------|----------------------------|
| 1 | 8.9008e-23 | 4.5450e-22 | SURVIVES (headroom 5.11x; B1-only 4.758x) |
| 2 | 2.7057e-20 | 4.3314e-22 | KILLED (62.5x) |
| 3 | 1.0213e-20 | 4.2355e-22 | KILLED (24.1x) |
| 4 | 3.7182e-20 | 4.2353e-22 | KILLED (87.8x) |
| 5 | 2.0338e-20 | 4.2352e-22 | KILLED (48.0x) |
| 6 | 3.4934e-21 | 4.2352e-22 | KILLED (8.2x) |
| 7 | 3.0462e-20 | 4.2352e-22 | KILLED (71.9x) |
| 8 | 1.36178e-20 | 4.2352e-22 | KILLED (32.15x) |
| 9 | 2.37421e-20 | 4.2352e-22 | KILLED (56.06x) |

Every verdict is a certified enclosure separation: the enclosure widths (<
1e-127 at the working precision) are negligible against the gaps (> 1e-22), and
every order predicate raises on straddle rather than guessing, so the boundary
count is zero by construction. The margins are the multiplicative factors
Lambda_K / (W_rep/3); they are not bit counts (a fold-time unit slip in one
frozen record printed "bits" -- the factors above are the re-derived quantities
of record).

For rows 2-9 the certified inequality Lambda_K > W_rep/3 contradicts Theorem 21'
for any hypothetical cycle with all elements > X0, which C2 guarantees -- so no
92-cycle realizes those pairs. QED (kill)

## The survivor

At candidate 1 the test cannot kill: Lambda(q') = 8.9008e-23 sits BELOW the
width bound 4.5450e-22 by the certified factor 5.11 -- the width test at floor
X0 is simply not strong enough at the corner cell, and says nothing about
whether a cycle exists there. Two anatomy facts sharpen the picture. First, the
width splits as 1/X0 = 4.2352e-22 (the B1 term) plus wsum(q', 91) = 3.0981e-23,
whose l = 91 term dominates (v_91 = 74.77); the B1-only headroom
(1/X0)/Lambda(q') = 4.758x is the same quantity, by the same formula, as the
ladder stall certificate's printed "4.75x" margin -- an
independent-implementation agreement, not a coincidence. Second, the headroom
shrinks as the floor rises: the floor at which width equals margin is the
closing price, priced exactly in L230.

## The twin gate (admit, never exclude)

The mirrored mechanism must not exclude the realized 3n-1 cycles. Twice over, it
does not. (1) Outside the hypothesis: Theorem 21' requires all elements > xbar >
765; the realized twin cycles' largest odd element is 91 and largest element
under C is 136 (the 17-cycle: 91 -> (3*91 - 1)/2 = 136), so no admissible floor
puts them inside the test's reach. (2) Run anyway as a demonstration at the
twins' honest floors (m2 = m branch, no B1 term), with the twin margin
|Lambda'| = K ln3 - A ln2: the mirrored widths exceed the margins at
every realized cycle --

    {1}      (K, A) = (1, 1):  |Lambda'| = 0.4055 < 1.0000 (2.5x)
    {5, 7}   (K, A) = (2, 3):  |Lambda'| = 0.1178 < 0.3333 (2.8x)
    17-cycle (K, A) = (7, 11): |Lambda'| = 0.0657 < 0.2777 (4.2x)

-- so the mirrored test admits all three (a real cycle must satisfy margin <
width, and does). The kill mechanism fires only where margins tower over widths,
which happens at the eight killed cells and at no realized cycle.
