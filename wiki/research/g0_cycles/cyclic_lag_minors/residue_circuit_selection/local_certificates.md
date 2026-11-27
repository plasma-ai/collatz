---
name: research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/local_certificates
desc: "Declared phase windows, exact circuit supports, primitive normalization and local CRT classes for five closed test sources."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/local_certificates

***

## Selection from the paid interval

[[theory/g0_cycles/L2988_residue_circuit_affine_selector/_index|L2988 proves the criterion used here]].
Root each source at its actual minimum. The finite experiment fixes a
shortcut phase interval and precisions \((h,t)\), then computes residues
from those literal contexts. Actual affine rows transport the midpoint of
the sixteen-bin interval; this orders the forest without using rational
label values. The candidate family is the zero form and all fundamental
cycles of that forest. Endpoint packing uses the four translated unit grids.
The rational shadow is replayed only after selection.

The three short words have \((A,K)=(485,306)\). The two long words have
\((A,K)=(24727,15601)\). Their exact exponent lists are retained by the
[[research/g0_cycles/cyclic_lag_minors/height_rotation/evidence/_index|source-word evidence owner]].
The names below are the stable keys of that input, not additional
assumptions. All listed upper bounds are strict rational inequalities.

| Source | Declared phases | \(h,t\) | Distinct affine candidates | Raw bound \(B\) |
| --- | --- | --- | ---: | --- |
| Original 306 | [0,24] | 8,6 | 4 | \(B<780399/10^6\) |
| Modified 306 | [-208,59] | 6,8 | 25 | \(B<179924/10^6\) |
| Third 306 | [-168,96] | 10,6 | 7 | \(B<12502/10^6\) |
| Long trial 1 | [-610,20] | 4,8 | 244 | \(B<100874/10^6\) |
| Long trial 3 | [-46,22] | 8,6 | 7 | \(B<187313/10^6\) |

The complete window includes the residues' future and past contexts and
every row needed to express the supported labels at the same minimum.

| Source | \(M=2^h3^t\) | Coefficient \(\ell^1\) norm | Complete window |
| --- | ---: | ---: | --- |
| Original 306 | 186624 | 4 | [-7,28] |
| Modified 306 | 419904 | 14 | [-222,65] |
| Third 306 | 746496 | 6 | [-179,106] |
| Long trial 1 | 104976 | 6 | [-629,24] |
| Long trial 3 | 186624 | 12 | [-56,30] |

## Actual supports and cancellation

Each pair below is (signed shortcut phase, integer coefficient). The
evidence pins these supports and regenerates the exact affine numerators,
denominators, endpoint values, residue balances and nonvanishing tests.

```text
original: (4,1), (11,-1), (19,-1), (20,1)
modified: (-208,1), (-153,-1), (-151,1), (1,-1), (10,-2),
          (14,1), (16,1), (19,2), (23,1), (42,-2), (59,-1)
third:    (-168,-1), (-91,1), (-79,-1), (26,1), (61,1), (96,-1)
long 1:   (-610,-1), (-499,1), (-117,-1), (1,1), (18,-1), (20,1)
long 3:   (-46,1), (-45,1), (-40,-1), (-38,-1), (-37,-1), (-33,-1),
          (6,-1), (10,1), (14,1), (16,-1), (17,1), (22,1)
```

For example, the negative of the displayed long-third form is exactly

\[
\frac{7415674508738353895m-13456351234520326290073}
     {31984074033670914048}.
\]

Its numerator coefficient does not divide its constant, and the interval
also gives it a strict sign. Separate absolute label bounds lose the
cancellation exposed by this signed form. No phase is replaced by an
unrelated label or by a different source. Negative phases use backward
affine rows, with their powers of three in the denominator retained.

On the third 306 source, three noncollinear affine candidates in one grid
square give two independent forms. Their bounds are strictly below
\(12502/10^6\) and \(167541/10^6\). The second form's complete window
is [-157,0]. The same source interval is used for both forms; their exact
coefficient determinant is nonzero. The proof does not assume a separate
integer-root avoidance for this pair.

## What the crude packing estimate does not prove

For a translated grid, let \(B_l\) and \(B_H\) count the unit intervals
between the smallest and largest endpoint coordinates. More than
\(B_lB_H\) distinct affine candidates would force a collision. The
minimum rectangle counts over the four grids are

\[
25,\quad38806317,\quad4,\quad561728013370920,\quad24168.
\]

Only the third source meets this sufficient count. The other four still
have successful actual selections. The failed estimate is the rectangular
range bound; it does not refute a theorem using the correlated locations
or affine directions of the actual points. A nonempty cell alone is also
insufficient: a native \(3x-1\) source through seventeen has the circuit
\(x_1-x_3-x_6+x_7\) at \((h,t)=(2,1)\), full window [0,9], whose
primitive guard is

\[
m-17\equiv0\pmod{512}.
\]

At its actual ordinary minimum the strict bound is zero because the form
vanishes. Ignoring nonvanishing would incorrectly exclude this cycle.

## Primitive content and its necessary modulus loss

For \(F=(am+b)/d\), cancelling \(g=\gcd(a,b)\) leaves
\(G=(am+b)/g\) with divisor \(N=dM/\gcd(g,dM)\), exactly as in L2988.
The original 306 form has \(g=\gcd(g,dM)=81\). Its modulus falls from
195689447424 to 2415919104, and its normalized height bound is unchanged.
The local integer lift 2249553343 gives
\(G=2894300077621248\), divisible by the latter modulus but with remainder
53150220288 modulo the former. It is a counterexample to retaining the
old modulus after removing content; no closed ordinary source is asserted
at this lift.

The best long-first certificate gains a factor thirteen, giving a bound
below \(7760/10^6\). In contrast, the best normalized single fundamental
cycles in the modified 306 and long-third finite families have bounds
above \(1555528/10^6\) and \(4440673/10^6\). Thus primitive content
alone does not replace the tested cycle combinations.

## Full local precision

For a full window [L,R], let \(s\) count its odd rows before zero. The
integer root class prescribed by these rows has modulus \(Q=2^R3^s\), not merely the displayed
graph modulus \(M\). Its affine quotient is \(F(r+Qk)/M=uk+v\).

| Source | Root precision \((R,s)\) | Bit length of \(Q\) | Bit length of \(|u|\) |
| --- | --- | ---: | ---: |
| Original 306 | 28,2 | 32 | 21 |
| Modified 306 | 65,129 | 270 | 262 |
| Third 306 | 106,109 | 279 | 259 |
| Long trial 1 | 24,388 | 639 | 620 |
| Long trial 3 | 30,33 | 83 | 63 |

For all five, the allowable lift-index interval has lower ceiling zero
and upper floor minus one, so it is empty. The evidence retains the
exact \(r,Q,u,v\) and replays labels and prescribed row parities at
\(k=-1,0,1\). It also checks the independent third-source pair and all
primitive variants. Small edge coefficients do not make these full
context precisions free. An allowed ordinary lift in the interval would
survive every correct local form, as L2988 proves. What remains unknown
is a uniform theorem selecting a context whose class misses the
independently justified height of the same closed source.

## Unrestricted lattice repair

An exact Hermite calculation on the full graph cycle lattice, with its
expanded integer edge coefficients retained, succeeds on the modified
306 and long-third sources at \(h=2,t=1,M=12\). With common denominator
\(2^A\), the image basis is \((2,\beta),(0,12\cdot2^A)\). Its
selected combination is

\[
F(m)=(m-r)/2^{A-1},\qquad m\equiv r\pmod{3\cdot2^{A+1}}.
\]

The two certificates have respectively eight and nine supported phases,
largest coefficient bit lengths 1934 and 98764, and phase spans [0,484]
and [0,24726]. Their bounds are below \(118807/10^6\) and
\(445349/10^6\). The least positive class representatives have 488 and
24729 bits. Every image identity, balance and literal clearing is checked.

This recovers full-period root precision at the paid cost of the period,
denominator and huge coefficients. It supplies no new uniform height law.
[[theory/g0_cycles/L2964_paid_affine_column_basis/_index|The paid affine-basis ceiling]] remains relevant: an ordinary root
in the same class and interval satisfies these correct identities.
