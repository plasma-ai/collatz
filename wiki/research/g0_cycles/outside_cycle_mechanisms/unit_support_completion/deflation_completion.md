---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/deflation_completion
desc: |
  Literal Pell reductions, conditional product closures and augmented incidence kernels isolate the missing positive-source supplier.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-28T01:27:45Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/deflation_completion

***

The target is that every positive shortcut-Collatz periodic point is 1 or 2.
The source is one positive ordinary periodic orbit, with literal odd rows
$3n_i+1=2^{a_i}n_{i+1}$. The support is fixed from this source and $2,3$
before generating anything. Rational words and offset clearings are controls,
not ordinary unit sources. All new elementary results are author-recorded.
All uses of L7856 and L7858 and their dependent completeness or counts
remain conditional; no independent tier or target resolution follows.

## Whole argument and the open supplier

The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/support_graph_repairs|support-graph argument]]
gives the complete counting, descent and inverse-generation sketches.
Within that raw-loop and counting sketch, the open links are:

1. **[GAP 1-I, unknown.]** On pairwise-coprime positive sources, force
   enough accepted rows to exceed the applicable source-conditioned consumer.
   Counting possible signatures does not force their occupation.
2. **[GAP 1-II, unknown.]** On shared-prime sources, justify both a
   source-forced accepted supply and its actual support/rank budget.
3. **[GAP 2, unknown.]** Select a proper simple accepted raw loop with
   maximum no greater than the source maximum. Balance alone does not match
   actual successors.
4. **[GAP 3, unknown.]** Make its compressed defects even integers.
   [[theory/g0_cycles/unit_support/L7867_accepted_loop_descent/_index|L7867 then supplies strict ordinary descent]];
   the denominator-13 and denominator-499 witnesses in
   [[theory/g0_cycles/unit_support/L7881_proper_loop_height_counterexample/_index|L7881]]
   still refute height as a substitute for integrality.
5. **[GAP 4, unknown.]** Generate distinct supported nonfixed predecessors
   repeatedly. [[theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/_index|L7880 gives the intermediate integrality formula]],
   but simultaneous support and repeatability remain missing.
6. **[GAP 5, unknown.]** Force a smaller nontrivial ordinary cycle, with
   a named strict descent measure. This universal descent assertion is
   globally equivalent to the target; no weaker keystone is claimed.

The alternative
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality|fixed-seed mean sketch]]
supplies accepted directional balance using the literal row at 1 and chooses
a maximal-mean source. Its normalization criterion needs neither raw height
control nor descendant support. This changes the missing input to a
source-conditioned full conductor cancellation; it does not discharge that
input or the separate counting supplier.

The source-product mean law permits any multiple $(kt,At)$, not only
another cycle at exactly $(k,A)$. A changed integral word of the same
mean need not be supported or smaller. Conversely a supported auxiliary
row need not contribute to a balanced family or to an ordinary orbit.

## Literal reductions and the quantitative charge

[[theory/g0_cycles/unit_support/L7884_signed_pell_deflation/_index|L7884]]
reduces every nonfundamental eligible row without new primes: an even
index gives a possibly sign-changing square split, and an odd index gives
a smaller same-sign row with the same dyadic exponent. Pure chains have
at most $2k+\sum_i v_2(a_i)\le k+A<3k$ rows for a nontrivial unit-3
cycle. On the coprime branch $s\ge k+2$, whereas the conditional
eligible joint-sign label consumer is $2\cdot3^{s-2}\ge2\cdot3^k>3k$.
This pure operation cannot overflow that consumer. Arbitrary accepted
products after adjoining the reductions are a separate operation.

Pell index is not L7869's endpoint-power exponent. A positive unit-3
source row has even Pell index exactly when its successor state is square:
if the odd successor is square, reduction modulo 3 forces the dyadic
exponent even. Negative unit-3 rows always have odd index, since their
upper entry has 3-valuation one. No theorem forces a square state or a
nonfundamental row in a hypothetical nontrivial positive unit-3 cycle.

## A square-rich accepted group

The ordinary path $65\to49\to37$ has original ratios $196/195,148/147$.
Splitting the first row gives $14/15$, outside their rational valuation
span: $v_5-v_{13}$ vanishes on both originals and is $-1$ on the split.
Thus the augmentation is real, not a redundant source product.

The positive row $85\to1$ and its square splits give

\[
 g=(256/255,16/15,4/3,2/3),\qquad
 g_0g_1^{-3}g_2^2g_3=50/51.
\]

This accepted negative row $3\cdot17-1=2\cdot25$ is absent from
the four-row signed triple closure. The coefficient box $[-3,3]^4$
of weight one gives exactly five eligible rows. An all-coefficient lattice
calculation is stronger: write a product as $2^E3^{-1}5^F17^G$.
For coefficient sum one,

\[
 G=-h_0,\quad F=-h_0-h_1,\quad E=1+7h_0+3h_1+h_2.
\]

Every integer triple $(E,F,G)$ is obtained by
$h_0=-G$, $h_1=G-F$, $h_2=E-1-7h_0-3h_1$, and
$h_3=1-h_0-h_1-h_2$. This saturates the monomial coset; actual
unit-gap acceptance remains a separate condition.

## Conditional alternating closures

Starting with the literal source ratios, the program conditionally enumerates
all eligible integer neighbors on the fixed support, and solves exact integer
coordinates in the current ratio basis. Every accepted ratio has coefficient
sum one by its m-character. It deflates every accepted nonfundamental row,
adjoins new independent directions, and repeats. A rationally dependent row
requiring a proper integer-lattice enlargement is an explicit failure guard,
not silently discarded. No guard fires in these cases. A terminal set is
closed under arbitrary integer weight-one products and deflation, conditional
on completeness of the fixed-support enumeration.

| Source | Basis ranks | Accepted-row counts | All eligible rows on S |
| --- | --- | --- | ---: |
| T1 | 1,2 | 1,2 | 2 |
| F1 | 2,3 | 2,3 | 3 |
| Positive path 65,49 | 2,3 | 2,3 | 11 |
| Positive row 85 | 1,2,3,4 | 1,2,3,5 | 5 |
| Positive path 13,5 | 2,3,4 | 2,3,4 | 4 |
| Positive path 31,47,71 | 3 | 3 | 5 |
| F13 | 3 | 3 | 11 |
| F17 | 3 | 3 | 7 |

The supports in the same order are

    {2,3}; {2,3,5}; {2,3,5,7,13,37}; {2,3,5,17};
    {2,3,5,13}; {2,3,31,47,71,107};
    {2,3,5,11,13,83}; {2,3,5,17,43}.

The corresponding full-neighbor counts are 4,10,50,16,18,12,36,20.
All completeness statements here remain conditional; literal rows and
equations are unconditional checks. The 85 closure consists of positive
inputs 1,5,85 and negative inputs 1,17. Its seventh-factor product from
the square-rich example below gives a real gain beyond triples but no further all-product
growth. The 65 closure is positive 65 and 49 and negative 5, failing to
saturate its eleven eligible supported rows.

The no-square/all-fundamental case is explicit. The positive ordinary path
31->47->71->107 has exactly its original three rows in the conditional
coset, each of Pell index one; the closure adds nothing. F13 and F17 are
positive periodic controls with the same no-growth property. These refute
generic path or multiplier-independent forcing. None is a nontrivial
positive unit-3 periodic source.

For an emergent square after acceptance, use L7878's conditional complete
M17 coset: negative inputs 17,25,37,55,41,61,91,125,407,1517,3355 and
positive inputs 121,4961. Direct least-unit searches show index one for
every row except 4961, whose index is two. Its split is

    3*4961+1=4*3721  ->  3*41-1=2*61,

already a source row. On the classification premise, the thirteen-row set
is closed under every alternation of arbitrary accepted products and Pell
deflation. This tests more than the seven initial fundamental rows.

The assertions that square augmentation always saturates S, or that repeated
products and deflation always escape a fundamental source coset, are false
on these conditional complete closures. The hypothetical positive unit-3
periodic specialization remains open, with its source-specific forcing
input missing.


## Occupation survives independent augmentation

[[theory/g0_cycles/unit_support/L7885_deflation_incidence_mean/_index|L7885]]
shows that independent first square directions do not change the balanced
mean. Its stronger first-layer result includes odd deflations unless every
source row has an odd nonfundamental index. Its new away-prime kernel is
still $\mathbb Q(\mathbf1,0)$, so raw reductions cannot enter a balanced
family, and accepted products have aggregate new coefficients zero.
In the exceptional all-odd case every state already has two primes, so
$s\ge2k+2$.
[[theory/g0_cycles/unit_support/L7888_pell_index_junctions/_index|L7888 supplies further first-layer independence cases]]:
dependence requires at least two powerful nonsquare states, and at least
two junctions whose squarefree parts are covered by neighboring Pell
indices. All indices being powers of a single fixed prime gives an
independence case. L7890 further excludes every sign change using literal
growth and integer valuations. Its surviving dependence is a positive balance
with at least two unequal proportional junctions; general mixed-index cyclic
compatibility remains open.

The precise repair uses dependent new directions. The two actual negative
M5 ratios on M17 support change the mean together, while either one alone
does not. L7885 gives the exact kernel defect criterion and literal test.
They are absent from M17's conditional product/deflation closure, so this
test establishes possibility, not source-forced supply. With positive
new seeds, a nonnegative prime-balanced relation still does not give an
ordinary normalized cycle; the conductor conditions remain.

## Coupled exchange tests

Two copies allow coupled changes that a single-copy test cannot detect. Put X=2^A and Y=m^k. Let v,z have the same length and total as w and
write delta_v=C(v)-C(w), delta_z=C(z)-C(w). Then

    C(vz)-C(ww)=Y delta_v+X delta_z,
    D_2=X^2-Y^2.

For an integral source, integrality is exactly
D_2 | c(Y delta_v+X delta_z). Thus two individually rejected changes can in
principle cancel; the single-transfer test is not a universal barrier.

The first test takes the original word and every word obtainable by one
legal transfer of any number of exponent units, independently in both blocks:

| Source | Variants | Ordered block pairs | Integral pairs |
| --- | ---: | ---: | ---: |
| M5 | 2 | 4 | 2 |
| M17 | 25 | 625 | 1 |
| F1 | 4 | 16 | 2 |
| F13 | 9 | 81 | 5 |
| F17 | 9 | 81 | 5 |

There is no new supported cycle in these finite domains. The non-source
cycles are the repeated F13/F17 exchanges already described, each leaking
primes. Both altered blocks are already integral in these cases, so the test
finds no example of cooperative cancellation of two rejected base words.

Separate complete composition censuses at (2k,2A) give only repetitions of
the source cycles (or the two F13/F17 classes). Exact domain sizes are 10
for M5, 203490 for M17, 84 for F1, and 1287 for the common F13/F17 domain.
These are finite second-copy conclusions, not all-multiplicity exclusions.


The exact congruences and their integral-source hypothesis are proved in
[[theory/g0_cycles/unit_support/L7887_integral_word_exchange/_index|L7887]].
[[theory/g0_cycles/unit_support/L7886_phase_block_rigidity/_index|L7886]]
rules out nonconstant concatenations of source-period rotations at every
length under $n_{\max}-n_{\min}<2\max(2^A,m^k)$. It does not exclude
general altered blocks or establish that span bound for every unknown source.
An even Pell cue does not enforce block-exchange divisibility: on the
repeated F1 source it gives residues $14,70,-28$ modulo $399$.
The sign of $2^A-m^k$ still distinguishes the positive and negative
unit domains; algebraic formulas without an explicit offset do not justify
declaring all sign-sensitive uses exhausted.

## Convergence is not supplied by least maximum

A least-maximum nontrivial cycle does not prove convergence of smaller
transient starts. On the multiplier-five control, $5\to13$ starts below
the minimum of F13 and enters that very cycle. This input is multiplier
divisible, hence excluded from the m-free ancestor list; the restricted
list must not be generalized to all odd starts. The positive unit-3
convergence premise remains unproved even if inputs are required m-free.
The least integer in a cycle's basin would exclude smaller ancestors of
that integer, but need not be a cycle state or m-free. Transferring source
support formulas to that different object is an additional open step.

## Exact continuation

The no-square/all-fundamental case asks whether positive unit-3 periodic
arithmetic forces an accepted nonfundamental product whose reduction leaves
the current integer coset. The control closures show why path positivity,
periodicity for another multiplier, or an extra direction alone cannot
supply it. No theorem excludes a fixed point of this operation on an
unknown positive unit-3 source.

The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/augmentation_constraints|exact augmentation constraints]]
give both whole-state characters and integer balance. The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/mixed_pell_balance|mixed-Pell analysis]]
excludes the formal sign-changing pattern and retains the same-sign
proportional equations, ordinary index-77 lift, exact finite exclusions and
primitive-prime overlap. Actual factors, successor equations, cyclic
coefficient return and full scalar characters must hold simultaneously.
Shared-prime sources and later generations remain separate scopes.

A literal degree-zero but positive dyadic-charge repair is the fixed row
(3,4). It adds no prime and supplies nonnegative higher-mean occupation.
The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality|coupled-conductor continuation]]
asks for integral normalization of reordered source and fixed rows, after the
plain-padding height barrier, word-count obstruction and scale correction.
The full sum/difference residue selector remains unproved. The two M5 rows
on M17 support remain a separate calibration, not a universal requirement
for two new rows or an accepted source-forcing theorem.

The [shared evidence](../../../../theory/g0_cycles/unit_support/L7884_signed_pell_deflation/evidence/_index.md)
rebuilds the declared finite domains and closure tests from retained exact
inputs. Its conditional all-height leg is explicitly separated from the
elementary identities. No external S-unit bound or unreviewed external
theorem is consumed by the new elementary arguments.
