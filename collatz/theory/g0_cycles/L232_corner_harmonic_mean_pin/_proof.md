---
name: theory/g0_cycles/L232_corner_harmonic_mean_pin/_proof
desc: |
  Proof of L232 (composite C3): the ledger identity Lambda(q') =
  Sum ln(1 + 1/(3 x_i)) squeezed by ln(1+t) < t and ln(1+t) > t - t^2/2
  pins Sum 1/x_i in (3L, 3L(1 + 2^-73)) at the corner over the C2 floor
  (0.51/(3(X0+1)) = 7.200e-23 <= 2^-73); harmonic mean 7.700928e41,
  maximal element > 2^139.14; with L229's window, >= 65 bits of
  internal spread.
tags: []
sources: []
created: 2026-07-23T17:45:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g0_cycles/L232_corner_harmonic_mean_pin/_proof

***

## Setting

The shortcut map C(n) = n/2 (n even), (3n + 1)/2 (n odd). A
hypothetical cycle at the corner cell (K, A) = (q', p') =
(205632218873398596256, 325919355854421968365) has K odd elements
x_1, ..., x_K (the elements at which the odd branch fires) among its
A elements, and margin

    Lambda(q') = p' ln 2 - q' ln 3,

certified strictly positive with enclosure
[8.900755224e-23, 8.900755225e-23] (see `evidence/`). Write
L = Lambda(q') and t_i = 1/(3 x_i). The C2 floor pin (the verified
floor, computational provenance) supplies all elements > X0 =
2^71 - 1; nothing else is consumed by the pin clause.

## The ledger identity

Multiplying the step ratios C(y)/y around the cycle gives 1: each odd
step contributes (3x + 1)/(2x) and each even step 1/2, so
2^A = prod_i (3 x_i + 1)/x_i = 3^K prod_i (1 + t_i). Taking
logarithms,

    Lambda(q') = A ln 2 - K ln 3 = Sum_{i=1}^{K} ln(1 + t_i).

(This is the F1 form of the block ledger; the same identity underlies
Lemma 1 in the proof of
[[theory/g0_cycles/L227_w92_cor5_population/_proof|L227]], restated here to
keep the pin's dependency set empty of other claims.)

## The two-sided squeeze

**Upper (Sum 1/x_i > 3L).** ln(1 + t) < t for t > 0, so
L < Sum t_i = (1/3) Sum 1/x_i.

**Lower (Sum 1/x_i < 3L (1 + 2^-73)).** ln(1 + t) > t - t^2/2 for
t > 0, so L > Sum t_i (1 - t_max/2) with t_max = max_i t_i <=
1/(3(X0 + 1)) by the floor. Hence

    Sum t_i < L / (1 - t_max/2) <= L (1 + 0.51 t_max),

the last step because 1/(1 - u) <= 1 + 1.02 u for 0 <= u <= 1/51 and
here u = t_max/2 is astronomically smaller. Certified as an exact
rational comparison (see `evidence/`):

    0.51 / (3 (X0 + 1)) = 7.200e-23 <= 2^-73 = 1.059e-22,

so Sum 1/x_i = 3 Sum t_i < 3L (1 + 2^-73).

## The pin and the threshold

The harmonic mean of the odd elements is H = K / (Sum 1/x_i). The
squeeze gives

    q' / (3L (1 + 2^-73)) < H < q' / (3L),

a pin of relative width 2^-73 — far tighter than the seven printed
digits q'/(3L) = 7.700928e41 = 2^139.14. The certified floor is

    H > H_min = q' / (3L (1 + 2^-73)) > 7.70092775e41 > 2^139.14,

the threshold comparison a certified enclosure separation. As a
strict lower bound H_min prints rounded DOWN (the discipline of
L229's window lower end): the certified enclosure places H_min in
(7.70092775e41, 7.70092776e41), 10-digit half-up value
7.700927756e41. Since the
harmonic mean never exceeds the maximum, the cycle's maximal element
is >= H > 2^139.14. QED (pin clause)

## The spread clause

[[theory/g0_cycles/L229_w92_window/_index|L229]] (adding its window
conditionality: the printed ceiling, the certified ladder stall, and
the Theorem 21' width machinery, via that claim) places the minimal
element below the window's upper end 1.723356e22 < 2^73.87 (that end
equals, up to the print's rounding, X* + 1 for the closing price X*
recorded on L230, the w92 closing price claim). Certified:

    H_min > 2^65 * 1.723356e22,

so max/min > H_min / 1.723356e22 > 2^65: any hypothetical 92-cycle at
the corner spans at least 65 bits internally. QED (spread clause)

## Twin reproduction (the identity finds, never excludes)

The mirrored machinery on the 3n-1 twin (C'(n) = n/2, (3n-1)/2; ledger
identity prod(1 - 1/(3 x_i)) = 2^A/3^K, margin Lambda' = A ln 2 -
K ln 3 < 0) must admit the twin's realized cycles, and does — on exact
rationals throughout (see `evidence/`):

- **Ledger identities, zero width.** Lemma 1 (the 3n+1 identity
  above) holds exactly on the trivial cycle {1} ((K, A) = (1, 2):
  prod(1 + 1/3) = 4/3 = 2^2/3^1); Lemma 1' (the mirrored identity)
  holds exactly on all three realized twin cycles — {1} ((1, 1):
  2/3 = 2^1/3^1), {5, 7} ((2, 3): (14/15)(20/21) = 8/9 = 2^3/3^2),
  and the 17-cycle ((7, 11): 2^11/3^7).
- **The 17-cycle's harmonic mean reproduces.** Odd elements
  {17, 25, 37, 55, 41, 61, 91}: Sum 1/x_i = 7708366599/39367553225 =
  0.195805... exactly, harmonic mean 7/(Sum 1/x_i) =
  275572872575/7708366599 ≈ 35.75 (35.749839...).
- **The mirrored enclosure admits.** Sum 1/x_i = 0.195805... <=
  3 |Lambda'| = 0.197001, certified — the twin cycle sits inside the
  mirrored bound, excluded by nothing.

The pin is a size statement scaled by the margin: at the twin's
realized cells the margin is order one and the harmonic mean is order
one; at the corner cell the margin is 2^-73.25 and the harmonic mean
is forced to 2^139.14. The mechanism consumes the size of Lambda at
the cell, exactly as the twin duty requires.

## Standing remarks

The pin clause is unconditional given the cell and the floor because
Lambda(q') is an exactly computed number at the fixed cell — no
ceiling, ladder, or width input enters, and no other claim is
consumed: in particular the both-signs duty
([[theory/g0_cycles/L231_corner_both_signs_duty/_index|L231]]) is consumed
nowhere here; the two corner composites are independent consequences
of the pinned cell, and a dependency edge between them would be
false. Like the duty, the pin is a statement-sharpening, not a count
reduction: it removes no otherwise-realizable word, but any closing
argument must now respect a forced internal spread of 65 bits.
