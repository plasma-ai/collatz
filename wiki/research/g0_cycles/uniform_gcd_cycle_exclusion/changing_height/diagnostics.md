---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/diagnostics
desc: "Exact literal decoding, local and global scope tests, adjacent determinants, and rational denominator controls for the reconstruction sketch."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/diagnostics

***

These are scoped calculations supporting the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|reconstruction sketch]], not uniform suppliers.
Run the [research evidence](evidence/_index.md) to reproduce them.

## Literal numerator decoding

Given $c,n,A$, recover the first $n-1$ letters recursively using
$\rho(e)=3^{n-1}+2^{e_0}\rho(e_1,\ldots,e_{n-1})$.
The tail numerator is odd, so $e_0=\nu_2(c-3^{n-1})$ is forced.
Reject nonintegral $c$, a nonpositive remainder, or a nonpositive
exponent. The final numerator must be one. The last exponent is
$A$ minus the sum of the recovered $n-1$ letters, and must be positive.
This recovers the unique word at the declared length and total, if one
exists. It does not require the first $n-1$ letters to sum to $A$.
All 1,715 words with $1\le n\le6$ and $n\le A\le n+6$
are positive controls for the decoder.

For the length-20 and length-46 words of [[theory/g0_cycles/L1079_explicit_dyadic_quotient_folds/_index|L1079]], and
the intermediate length-18 word

```text
(3, 1, 1, 2, 1, 2, 1, 3, 2, 3, 1, 3, 1, 1, 1, 1, 2, 1)
```

test every cut and every block length at most half the source length
whose signed endpoints agree and whose absolute height changes inside.
The complete counts are:

| Half totals | Return blocks | Odd final change | Literal replacements |
| --- | ---: | ---: | ---: |
| (10,16) | 14 | 6 | 0 |
| (9,15) | 14 | 8 | 0 |
| (23,37) | 92 | 34 | 4 |

The four replacements occur at phases 9 and 32, lengths 8 and 9.
The length-eight target is $(2,1,1,1,1,4,2,2)$; length nine appends
one. They do not cover a complete half return. Testing the averaged
intercept at every distinct half cut gives no complete half-word
replacement for any of these three sources. This excludes the
unchanged averaged starts, not changed starts: L1079 provides the
latter for the larger two fixtures. All three sources fail full
integer closure.

Neither the height-three template of L1077 nor the height-one
calibration below occurs at any phase of these three words, in either
orientation. The actual integer pair starting at $(329,41)$ has
height list $(3,3,3,3,1,0,-1)$ over six steps and contains neither
template. It is a local path, not an integer periodic counterexample.

The height-one calibration is

$$
e=(u,v,1,1,b),\quad f=(u+1,v-1,1,1,b),\quad
v^*=(u,1,v-1,4,b-2),
$$

for $u\ge1,v\ge2,b\ge3$. Equal totals and direct expansion give
$(\rho(e)+2\rho(f))/3=\rho(v^*)=81+45\cdot2^u+19\cdot2^{u+v}$.
The evidence checks the 64 choices $1\le u\le4$, $2\le v\le5$,
$3\le b\le6$. This calibration does not extend the small-discrepancy
exclusion of L1068.

Nearest-positive-odd rounding fails even on actual local integer paths:
the pairs $(3,17),(5,13),(1,5)$ have heights $(1,2,1)$ and
averages $37/3,57/5,11/3$. Rounding gives $(13,11,3)$, but the
odd Collatz successors of 13 and 11 are 5 and 17. Global closure
could still support a different correction.

## Adjacent-profile determinant calculation

For integers $h\ge0,a,e\ge1$, put

$$
F=2^a(1+2^h)^2-2^{2e}(1+2^{h+1})^2.
$$

For $h\ge1$, $|F|$ is a power of two exactly when $h=1,a=2e$.
For $h=0$, it is a power of two exactly when $a=2e+1$ or
$a=2e-2$. To see the first assertion, put $Q=1+2^h$.
If $a>2e$, divide by $2^{2e}$: at difference one the odd
factor is $1-2^{2h+1}$, and at differences at least two it is
at least $4Q-1>1$. If $a<2e$, dividing by $2^a$ leaves an
odd negative factor of magnitude greater than one. If $a=2e$,
the remaining magnitude is $2^h(2+3\cdot2^h)$, dyadic exactly
at $h=1$. For $h=0$, use $F=2^{a+2}-9\cdot2^{2e}$
and factor the smaller power of two.

The word $(e,a+h-e,e+1,a-h-e-1)$ realizes the adjacent profile
when all letters are positive. There are 1,569 such realizations
with $h\le8,a\le24$, of which 31 are dyadic, as predicted.
This calculation concerns this two-by-two specialization, not every
Hankel minor or every coefficient denominator.

## Rational denominator controls

For $w=(3,2,1,1,1,1,4,1,1)$, the primitive totals are $(9,15)$,
all reduced denominators are $2617=32^2+32\cdot27+27^2$, and the
minimum is $7975/2617>3$. The matching-slope shorter cells are
$(3,5)$ and $(6,10)$, with conductors 5 and 295, both coprime to
2617. The complete sets of 6 and 126 words respectively contain
no integer target. By [[theory/g0_cycles/L1080_affine_reconstruction_denominator_criterion/_index|the denominator criterion]], neither
cell admits an affine target over $\mathbb Z[1/6]$, at any
coefficient size. This is not a half-only argument and leaves
different-total or integer-conditioned operations open.

Replacing period decrease by maximum decrease also has an exact rational
control. The primitive word $c=(1,2,1,2,2,1,2,2,2)$ has numerators

```text
10339,16817,13267,21209,16561,13075,20921,16345,12913
```

over 2617. Any positive odd rational cycle of denominator dividing
2617 and maximum below $21209/2617$ would correspond to a cycle
in the complete graph on the 10,604 odd integers $0<n<21209$,
under $n\mapsto(3n+2617)/2^{\nu_2(3n+2617)}$.
The evidence resolves every vertex into a cycle or an edge outside
the interval. Its sole cycle is $n=2617$, representing the fixed
point 1; the largest distance to an exit is 144. Thus there is no
smaller nontrivial compatible-denominator target at any period.
This limits a universal rational affine maximum-decrease repair,
not a rule conditional on full positive integer source closure.

The six forcing-59 words in [[theory/g0_cycles/L1075_forcing_59_short_cycle_control/_index|L1075]] already have
forcing-one residual crossings in the discrepancy-at-most-two range.
The first crossing triples (phase, height, raw residual), in their
listed order, are

```text
(3,2,57/59), (3,2,47/59), (3,2,27/59),
(2,1,11/59), (3,1,1/59), (3,1,17/59).
```

Each obeys $0<3R<2^h-1$. With forcing 59 both the residual and
the right side scale by 59, so the actual integer control cycles
survive. This diagnostic adds no large-discrepancy inequality.

## Required sign and multiplier controls

The evidence reconstructs the positive $3x-1$ cycles through 5 and
17, the positive $5x+1$ cycles through 13 and 17, and the negative
$3x+1$ cycles through $-1,-5,-17$. Their primitive totals are
coprime, so repeated presentations do not produce a strict primitive
half-period decrease. The three-multiplier controls have negative
$2^A-3^K$; the negative cycles also fail positivity. The five-multiplier
controls lie outside the multiplier-three coefficient identities.
The complete values and exact exponents are retained in the checker.
