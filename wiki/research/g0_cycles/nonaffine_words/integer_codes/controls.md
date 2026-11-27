---
name: research/g0_cycles/nonaffine_words/integer_codes/controls
desc: "Exact scope of exponent relabeling, finite residue filters, and the distinction between global and source-only commutation."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/nonaffine_words/integer_codes/controls

***

## Logical interfaces

A commutant on a K-cycle produces a target whose primitive period divides
K; it need not permute cycles or avoid collapse. The constant map to 1 is
an ordinary odd commutant. A finite binary machine may have infinite fibres,
as that constant map does. An initial state alone is not inverse data.

A finite machine describes a continuous map of 2-adic bit strings, not
necessarily positive integer output. Bitwise complement sends n to -n-1.
The zero-tail and sign proof in
[[theory/g0_cycles/L2809_delayed_integer_cycle_compiler/_index|L2809's finite-row compiler]]
supplies the missing global positivity guard. There is no proved lower
bound requiring a useful source-conditioned family to have size comparable
to its determinant; a counting heuristic is not such a theorem.

The accelerated odd map U used here differs from shortcut T. U-commutation
on a primitive K-cycle imposes odd-period divisibility. Shortcut-local codes
instead impose shortcut-period divisibility and may increase odd period.

## Exponent relabeling

Consider g(e)=e for e=1,2 and g(e)=e+2 for e>=3. This is injective, keeps
the primitive word length, and has an inverse on its image. On positive
forcing cycles the literal rational target is positive and, if some high
exponent occurs, has strictly smaller maximum by the series comparison in
[[theory/g0_cycles/L2808_global_odd_commutant_rigidity/_index|L2808]].
It does not automatically have an integer fixed point.

On transient ordinary integers the proposed itinerary map gives f(1)=1,
f(5)=21, and f(3)=41/3. Thus it fails global integer preservation. On the
retained closed controls the exact results are:

| Native source | Relabeled target conductor | Sign or exception |
| --- | --- | --- |
| 3x-1 through 5 | 1 | The original positive cycle is fixed. |
| 3x-1 through 17 | 6005 | Negative. |
| 5x+1 through 13 | 129 | Positive. |
| 5x+1 through 17 | 641 | Positive. |
| 3x+1 through -1 or -5 | 1 | The negative cycles are fixed. |
| 3x+1 through -17 | 6005 | Positive. |
| 3x+5 through 19 | 101 | Positive. |
| 3x+13 through 211 | 781 | Positive. |
| 3x+125 through 1 | 509 | Positive. |
| Prime source (1^12,2,3,7) | 254086549 | Same new conductor in native and normalized coordinates. |

Full cancellation for a hypothetical closed ordinary source is unknown;
the transient counterexample does not refute that conditional question.
Nor does the rule cover an all-{1,2} source. However,
[[theory/g0_cycles/L2810_prime_monotone_image_obstruction/_index|L2810 excludes every native integral monotone relabeling on the prime control]],
even with unrestricted source-dependent increments. It is a rational-control
failure, not a universal ordinary obstruction.

## Finite past residues

For a periodic unit-forcing rational word the denominator 2^A-3^K is a
3-adic unit. Membership in Z_3 therefore gives no ordinary integrality.
As a precise first test, compare the *sets* of all phase residues modulo
3^j, not ordered histories. Enumerate all primitive positive rational
necklaces with odd length at most 5 and exponent total at most 10. There
are 159. For the prime source, matching counts at j=1,2,3 are 120,3,0;
all matches are noninteger. At j=2 the word (1,2,3), with first phase
23/37, is an explicit match.

Using instead the unit-normalized forcing-5 cycle through 187 (period 17),
forcing-13 cycle through 131 (period 15), or forcing-125 cycle through 899
(period 74), the counts are respectively (120,12,0), (120,14,0), and
(120,0,0). These are finite-window failures of the stated phase-set
predicate, not results about all past-history constructions.

There is also a uniform local counterexample: for every j>=1 put
e=2+2*3^(j-1). The positive rational fixed point 1/(2^e-3) is noninteger
and congruent to 1 modulo 3^j. Indeed 2^e=4 modulo 3^j. Thus this finite
residue data cannot by itself distinguish it from ordinary fixed point 1.

[[theory/g0_cycles/L2811_basin_mixed_residue_density/_index|L2811 shows that the basin of 1 meets every mixed 2-power/3-power residue class]].
Hence membership in any one such class cannot certify basin avoidance.
No implication is asserted about arbitrary moduli, unbounded source-dependent
rules, or a certificate using full nontrivial source closure. The fact that
finite residues do not settle target cancellation does not make source
determinant dependence a necessary form of every possible proof.

## Source-only commutation controls

The literal finite maps (19,31,49)->(37,29,23) for 3x+5 and
(13,33,83)->(43,27,17) for 5x+1 are nonexpansive at every pair of source
phases and lower the maximum. Neither is pointwise contracting at matching
indices. These finite tables do not imply global commutation on inverse
trees. The prime source requires delay: over the height-bounded p-cancelling
targets, minimum delays across rotations are

| Forcing-13 target period and maximum | Minimum delay |
| --- | --- |
| 5,557 | 10 |
| 5,653 | 9 |
| 5,665 | 10 |
| 5,761 | 10 |
| 5,797 | 9 |
| 5,905 | 9 |
| 5,1121 | 8 |
| 15,1853 | 7 |

These minima omit the identity-control prescriptions. In particular the
maximum-653 target needs delay 10 when those prescriptions are added.
The full [[research/g0_cycles/nonaffine_words/integer_codes/evidence/_index|replay]]
checks every row and retains each scope distinction.
