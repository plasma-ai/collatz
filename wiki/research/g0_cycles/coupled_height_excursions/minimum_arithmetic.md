---
name: research/g0_cycles/coupled_height_excursions/minimum_arithmetic
desc: "An ordinary minimum gives a large A-count lower bound for arbitrary macro order; rational controls and a variable ternary quotient locate the unbounded-count gap."
tags: []
sources: []
created: 2026-10-26T12:05:52Z
updated: 2026-10-26T14:55:50Z
---

# research/g0_cycles/coupled_height_excursions/minimum_arithmetic

***

The [two-return alphabet](two_run_macros.md) admits arbitrary words
even when the recursive-pair grammar does not. Ordinary integrality at a
global minimum supplies a count obstruction without a grammar hypothesis.
This settles words with few A occurrences and arbitrary B-runs. It leaves
unbounded A count, arbitrary source seed intervals, and the original
changed-value selector open.

## An integer minimum

For a closed mixed A/B word write its pre-A boundaries as Y_i and its
B-runs as l_i. The total numbers of A and B are m and n. Put

$$W_i=(6487Y_i-70025)/288,\qquad K=111031013.$$

[[theory/g0_cycles/L2112_seed_macro_minimum_count/_index|L2112 proves that ordinary closure makes W_i positive odd integers]],
with v_3(W_i)=10l_(i-1). A global minimum must follow at least fourteen
B maps, because every AB^l with l<=13 expands with positive offset.
Therefore min W_i>=3^140. The product identity then implies

$$
0<n\log(2^{16}/3^{10})-m\log(3^{12}/2^{17})
<\frac{mK}{3^{152}}.
$$

An elementary logarithm enclosure and an adjacent-Farey certificate give

$$m\ge52993280844451350647418443999010.$$

No convergence floor or effective irrationality measure enters this bound.
It applies to every cyclic order and every B-run length. In particular,
an exhaustive enumeration of bounded B-runs is unnecessary for excluding
small m. The minimum is a property of the actual ordinary closed values,
not of a rational reference trajectory.

## The corrected cut comparison

Let u=17m+16n, v=12m+10n, D=2^u-3^v and Lambda=3^v/2^u<1.
For a cut immediately before A, with L terminal B maps before the cut,
the B-centered numerator is

$$D(6487Y-70025)=288K T.$$

The first and last nonzero summands show v_2(T)=0 and v_3(T)=10L.
Thus complete cancellation of the powers of two and three gives the
necessary ordinary divisibility

$$D\mid K T/3^{10L}.$$

At this cut, the quotient of the right side by D is W/3^(10L).
Cuts inside a B-run have the same numerator after removing its powers of
two and three. Consequently a cut with W<3^(10L) excludes ordinary
closure. This comparison retains the fixed factor 288 that separates
complete cancellation from a raw terminal-run estimate.

There is a useful rational upper bound at a selected cut. Form the
homogeneous prefix products at pre-A boundaries and choose a minimum,
including the final product Lambda. Its incoming block contracts, hence
its B-run has length at least fourteen. Every rotated proper prefix
product pi_j is at least Lambda. It need not be at least one: both
AB^14 and AB^15 contract, so the word with runs (14,15) is a
counterexample to that stronger assertion. At the selected cut,

$$W=\frac{K}{3^{12}(\Lambda^{-1}-1)}\sum_j\pi_j^{-1}
\le\frac{Km}{3^{12}(1-\Lambda)}.$$

For a fixed m this bound decreases as n increases. For m from one
through twelve, its exact value at the least n with Lambda<1 already
puts the minimum Y below 2^71, in every arrangement. L2112 supplies a
stronger exclusion using the intrinsic integer floor, so a published
convergence computation is unnecessary for these first tests.

## A rational source above the integer minimum

The raw-size control of
[[theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/_index|L2108 cancels the terminal B-run factor but leaves the fixed factor 288]].
It does not defeat the fully cancelled comparison: its minimum cut ends
in fourteen Bs and satisfies W/3^140<1/25, as certified by an upper
bound for its fixed point. This observation preserves the stated raw
obstruction while distinguishing the stronger arithmetic test.

A fully cancelled obstruction uses the same two composites
C=AB^13 and E=AB^14, but the following compressed word C^k E^ell:

```text
k   = 201902421051802294661310853261423480250242627916561287396234884
ell = 152369620295044907601362924804749854598173621498548844537652895
```

Write their affine maps as gamma Y+c_C and delta Y+c_E, and put
b=c_E/(1-delta)>0. The same positive logarithm series used in L2112
certifies

$$
0<\ell(-\log\delta)-k\log\gamma
<\frac{b}{2T_*},\qquad
\ell(-\log\delta)>\log2,
$$

where T_*=(288·3^140+70025)/6487. Therefore the rational fixed point
Y_* of E^ell after C^k satisfies Y_*>T_*. Every macro boundary is
at least Y_*: the C part increases, the E part decreases back to Y_*,
and each intervening B-run decreases from its preceding A peak.
Every pre-A W therefore exceeds 3^140, while all B-runs have length
thirteen or fourteen. Every fully cancelled cut comparison fails.

The literal paired paths have integral U. Since ell is odd, their
number of macros is odd and the two physical halves exchange. The
primitive-word argument in L2108 applies: an even repetition would make
the displayed half shift fix the unequal pair; an odd repetition would
repeat the two distinct run types, whose four cyclic changes over the
two halves admit no odd repetition multiplicity above one. This gives
a positive primitive rational source. It is not an ordinary source;
[[theory/g0_cycles/L2109_recursive_pair_nonintegrality/_index|L2109 conditionally excludes ordinary closure of this recursive family]].

The exact compressed input and its inequalities are checked by
[L2112's evidence](../../../theory/g0_cycles/L2112_seed_macro_minimum_count/evidence/_index.md).
The control proves that the minimum inequality and all cut-size tests
do not, on their own, handle unbounded m. It does not refute an
integer-specific supplier or the union with recursive regrouping.

## Factoring at every boundary

The fixed division W/3^140 is integral at a global minimum, but need
not be integral elsewhere: a preceding run of thirteen gives ternary
valuation 130. The division cannot be propagated as a new ordinary
cycle coordinate. The exact repair is the variable quotient

$$V_i=W_i/3^{10l_{i-1}}.$$

For an ordinary closed source every V_i is a positive odd integer
coprime to three. Equation (1) of L2112 then becomes

$$2^{17+16l_i}V_{i+1}=3^{12+10l_{i-1}}V_i+K. \tag{6}$$

The adjacent run lengths occur on opposite sides. This exact cyclic
system retains ordinary closure, but it has forcing K and a varying
power of three per step. It is not a literal 3x+1 target. A proof of
nonexistence for this system would handle the arbitrary-order A/B
family, and such a proof is not supplied by its local valuations.
The minimum of V still follows at least fourteen Bs. Indeed, if W_j
is a minimum of W, its preceding run has length at least fourteen;
every index i with a preceding run at most thirteen has
V_i>=W_j/3^130>V_j. But V is a ternary unit, so this observation
does not yield a second factor 3^140 in its ordinary minimum.

The first tests check (6) on ordinary finite lifts and on the
(12,14,16) rational control. On the latter, both W and V retain the
nontrivial ordinary denominator, although all local 2/3-valuations
hold. A separate ordinary finite-path test keeps the quotient small:

```text
word: A B^L A A
L = 55699987380296241
V at the middle pre-A boundary = 211
```

The preceding centered value is
(2^(17+16L)·211-K)/3^12, the middle one is 3^(10L)·211, and the
following one is (3^(12+10L)·211+K)/2^17. The exact modular
certificates in L2112's evidence give ordinary positive Y at every
macro boundary, including the two future A steps, without expanding
the enormous B-run. The preceding value is a ternary unit, and its
variable quotient and the following variable quotient both exceed
211. Thus a local minimum of the quotient can be small on a genuine
ordinary finite path. No cyclic closure is claimed. The missing input
for iteration is a global rule for the coupled exponents in (6), not
another use of the local valuations.

Neither the quotient nor inverse congruences have discharged that
global arithmetic. Extending complete-block
regrouping with a controlled cross-difference is a separate route;
no arbitrary-source coverage follows from the count theorem.

The [context-spacing argument](context_spacing.md) adds a restriction at
unbounded count: conditional on qualified L328, every primitive ordinary
Q expansion has relative W spread greater than 1+N^9, where N is its
least macro period. Thus the remaining positive ordinary solutions have
large excursions. For an ordinary Y closure the same relative bound holds
in Y. Neither bound supplies an upper bound on those excursions.
