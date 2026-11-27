---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/finite_tests
title: "Exact finite histories and controls"
desc: "Rerunnable finite witnesses for signed returns, deep letters, full prefixes, integral completions and odd-saturated images; no fixed-seed asymptotic inference."
tags: []
sources: []
created: 2026-10-26T07:15:24Z
updated: 2026-10-26T07:15:24Z
---

# Exact finite histories and controls

***

The [evidence entry point](evidence/_index.md) reconstructs the following
finite statements. Every arithmetic identity, lattice membership, literal
history and complete gcd check uses exact integers or fractions. Logarithmic
surplus values below are rounded numerical descriptions of those exact
pairs, not independent proof premises. Infinite statements rest on the
linked written proofs.

## Three distinct return types at the original seed

The depth words 223,232,322 have `(O,L)=(7,10)` and deposits
2348,2060,1736. Their signed relation is `9e_a-17e_b+8e_c=0`.
An ordinary positive integer fixture starts at z_0=133594960476 and
follows the depth word `23|23223233`. The three windows start at block
indices 4,5,3, hence shortcut times 14,17,10. Complete pullback and
primitive division give

```text
(a,b)=(-31401,-51524),    g=81,
M=27,    |a|+|b|=82925,
a z_0+b=-4195015353958400,    v_2(a z_0+b)=29.
```

The guaranteed surplus is about 10.660. All three starts belong to this
same exact finite history. This is an occurrence witness, not cofinal supply.

For `Z_a=7(3^(3a+2)-1)/22`, three large indices in `assets/lifts.json`
are tested by exact modular residue histories only. The modular precision
is explicit; the program does not construct their enormous full values.
A separate complete original-root test uses a=8876 and
`R_a=(28*16^a-8)/11`. Its known initial depth string is a copies of 3,
then 2, reaching Z_a. The signed triple starts at block indices
`[a,a+1,a-1]`. The original R_a has 35506 bits; the latest-start time
is 35507. The final primitive form has guaranteed M=35517,
height bit length 42208 and exact evaluation valuation 35520. Its
surplus is about -6690.429. This explicitly charges the original prefix
that a local calculation can conceal. The retained integer fixture and
its literal depth replay are checked, not a cached search result.

## Deep interiors and primitive division

For `a=22D,b=2D2,c=D22`, test D=60 at
`m=1,2,4,8,12,16,32`, with initial depth word 32 (seven shortcut steps), using the finite word
`a^m b^m c^m`. The checker reconstructs positive finite realizers,
verifies the signed relation, and checks that
`(P^m-Q^m)/(P-Q)` divides the complete raw pair. The raw rate is
negative but [[theory/g2_divergence/L4151_three_return_primitive_gain/_index|L4151's primitive lower bound]]
has positive linear rate.

The shallow-anchor test instead prefixes each letter by
`(2,4,7,12,21,36,60,101)` and uses D=169 and m=1,2,4,8.
Its common `(O,L)=(416,427)`. Each block start has
`3d-2s<=6` relative to the depth-two macro anchor, even though the
interior depth reaches 169. This verifies a non-P5 deep family and
the same primitive divisor. Shallow pd labels hold for the specified
infinite formal concatenations; a finite realization alone does not
determine pd status against its unspecified actual future.

## Integral window completion

For each m=7,11,13,20,30,50, four deterministic random binary tapes use
`random.Random(415200+100m+s)`, s=0,1,2,3. The starts are
`0,...,2m` and `T=2m+12`. All 24 specified samples have monic lifts,
maximum coefficient at most three and positive evaluation for every z>=4.
The evidence verifies these properties and each exact integral lift.

The 32 structured samples use m=6,13,24,40 and eight generators:
Thue--Morse, Rudin--Shapiro, Fibonacci, the sqrt(2) mechanical word,
powers-of-two indicators, a Legendre period, a seeded random period and a
binary de Bruijn word. Every finite recipe is in `util/window_lattices.py`.
All these samples also have monic lifts of maximum coefficient at most
three and positive evaluation for z>=4. Some generators depend on m;
this table does not test one fixed infinite integer orbit.

The checks separately reconstruct L4154's index-two failure, the rank-31
rational-span failure, the period-40 nonunit multiplier, and the period
7,15,31 correlation identities described in [the supply analysis](supply.md).
They retain failures as failures rather than discarding them from a success
fraction. Small coefficients in these samples are not a uniform theorem.

## Slowly increasing depths with complete prefixes

This finite recipe tests increasing return spans. For j>=0 put
`D_j=8+floor(sqrt(j))` and `r_j=D_j+1`. A stage has depth list

```text
W_j=(D_j,D_j+1,D_j+2,D_j+3, [2 repeated r_j], [0 repeated e_j]).
```

Swap the two middle deep blocks when the binary digit sum of j is odd.
Choose e_j as the largest positive integer congruent to 2 modulo 6 for
which `3^(6D_j+8)/2^(7D_j+13+e_j)>=4/3`; the exact checker verifies
maximality. At j=s^2, a plateau lasts 2s+1 stages. Its two letters have
equal multipliers and deposit difference `2^(2D+2)3^(4D+6)`.
Set `m=floor((2s-1)/3)`, n=2m,T=n+2, and use T+m stages.

The program composes every stage before j, forms the integral relation
kernel and its original-root image, applies L1015's odd saturation,
verifies an integral odd-multiple lift and removes complete scalar content.
It reconstructs a least positive finite realizer and replays all its depth
blocks. Each primitive saturated pair has |a|>1, excluding integer roots.

| Stage j | D | m | Earlier shortcut time | Saturated-image surplus pair | Three prescribed-bank surpluses |
| --- | --- | --- | --- | --- | --- |
| 36 | 14 | 3 | 4235 | 2888.471, 2888.579 | -135.097, -140.692, -133.195 |
| 100 | 18 | 6 | 14345 | 8983.730, 8982.346 | -361.393, -369.335, -360.850 |
| 256 | 24 | 10 | 46576 | 27055.580, 27053.461 | -847.528, -858.982, -849.025 |

After even content, the precision pairs are (5808,5807), (18005,18005)
and (54160,54160); the odd lift multipliers have 4628,15031,47850 bits.
The three prescribed banks are the all-ones form, the first deep-period
form, and the shallow form after the four deep blocks. Their exact gcds
are 1,3,9 in each case, and their evaluation valuations are checked.

Ordinary reduction of the full prefix congruence lattice at the same
precisions already gives surplus pairs (2904.423,2903.244),
(9002.705,9001.294), (27080.317,27079.285). The image test therefore
does not supply more than ordinary prefix rational reconstruction here.
Within each row all comparisons use one finite positive realizing seed;
the seeds differ across rows. No cofinal integer realization is claimed.

## Controls and nonvanishing

For a qx+c odd branch use `z=(q-2)x+c`; then odd steps are qz/2 and
even steps are (z+c)/2. The algebraic signed identity is replayed on
positive 3x-1 histories and exact 5x+1 histories, retaining z=1 modulo 3
for the latter. For 5x+1 the triple deposits are 17012,14612,7112 and
the corresponding weights are 25,-33,8. The code also verifies literal
cycles at shifted seeds 4 and 16 for 3x-1, at 4 for 5x+1, and at 2
for 3x+1. Their periodic forms evaluate to zero, as they must.

The full-digit positive control z_0=4 has short primitive pair (1,-4),
with zero evaluation despite large precision. Odd saturation and direct
prefix reduction both find this same zero line. A second nonzero form has
surplus about 1.766; the integer bound proves that no nonzero form on
this fixed control seed can exceed surplus two. This explicitly separates
zero polynomials, nonzero polynomials vanishing at the seed, and forms
whose nonzero evaluations have useful finite surplus.
