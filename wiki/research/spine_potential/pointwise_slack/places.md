---
name: research/spine_potential/pointwise_slack/places
desc: |
  Equal-clock source fibres and real tails retain an unresolved fixed-ordinary-source arithmetic step.
tags: []
sources: []
created: 2026-10-28T11:39:39Z
updated: 2026-10-28T11:39:39Z
---

# research/spine_potential/pointwise_slack/places

***

## What place separation proves

Use the [[research/spine_potential/pointwise_slack/_index|positive integer
path model]], with D_i=K_i. The
[[theory/g1_tower/pointwise_slack/L8854_equal_clock_place_separation/_index|exact
source-fibre theorem]] proves that the accepted 2-adic source set has
Haar measure zero and Hausdorff dimension .951. On one fixed clock
word the dimension conclusion requires both K_i tending to infinity
and K_n=o(B_n). The real tail lies below 4/5 for every positive
integer source, and the envelope holds with c=1.

These are source-space statements, not a pointwise exclusion. The
remaining target in this slice is to exclude each positive ordinary
source from that exceptional set. The theorem does not classify all
possible arguments using a fixed source or a source-dependent constant.

## Exact CRT reconstruction and source addresses

For a finite clock/toll word put Y_0=0 and
Y_(j+1)=3^D_j Y_j+2^B_j C_j. Its canonical odd source residue is

```text
R_n=(2^N-Y_n)3^(-E_n) modulo 2^(N+1),
0<R_n<2^(N+1).
```

The terminal numerator is 2^N modulo 2^(N+1), so the terminal
bank is odd. Its divisibility by 2^B_j implies that
3^E_j M+Y_j is divisible by 2^B_j: all later toll terms have that
factor, and the remaining ternary coefficient is odd. Thus every
bank is integral. In each edge, the odd toll and odd ternary
coefficient then force the preceding bank to be odd. The incoming
toll also makes each later bank prime to three. If 3 divides R_n,
adding 2^(N+1) once makes the source a unit without changing any
prefix residue. Positivity gives positive ordinary banks.
Thus every formal finite word with positive unit tolls has an
ordinary realization. This does not identify sources across horizons.

For compatible prefixes, reduction of the next terminal congruence
to the previous modulus gives

```text
R_(n+1)=R_n+2^(B_n+1)s_n, 0<=s_n<2^K_n.
```

Canonical residues are nondecreasing. They are bounded exactly when
they eventually stabilize, exactly when their 2-adic limit is a
positive ordinary integer. For M<2^L they equal M once B_n+1>=L.
If that limiting source is divisible by three, shifting one edge
gives a positive unit source. Showing that the addresses cannot
eventually all vanish for genuine growing equal clocks would itself
solve the slice exclusion; the telescoping identity supplies no
price for a run of zero addresses.

The checker reconstructs R_n=1 at every one of the 256 retained
source-one prefixes. It also reconstructs 30 nonzero addresses at
the increasing-clock unit-toll and ceiling-toll controls. These
finite facts do not decide boundedness along an infinite word.
In particular CRT parametrization alone does not force log M>=N-O(1).

## A changing source is not a uniform constant

Each finite 2-adic prefix may have some ordinary realization M_n.
It does not follow that all prefixes have the same M, or one bound
B_(M,c,phi). If the sources vary, that arbitrary constant may vary
without any growth control. A proof can use M<=H once as a global
hypothesis; the preceding realizability argument does not erase it.
There is no theorem here requiring an ordinary-source argument to
inspect terminating digits explicitly at infinitely many scales.

Nor is Lambda=O(1) a general statement about finite CRT sources.
For K_j=100+j and the largest allowed unit toll C_j,
sum log C_j=.951N+O(1): each toll is within six of its real ceiling,
and the logarithmic rounding errors are summable. One of
R_n+2^(N+1) and R_n+2*2^(N+1) is prime to three. It gives

```text
2^(N+1)<M_n<3*2^(N+1),
Lambda_n=N-log M_n-sum log C_j=-.951N+O(1).
```

This refutes a two-sided O(1) claim, not a one-sided upper bound.
At sixty edges, N=7770, the canonical unit-toll realization has
Lambda about 1.991314; the ceiling-toll realization has about
-7390.221951, and alternating tolls about -3708.318520. Every bank,
floor and c=1 envelope is checked. Sharp-drop clocks j^3,j are also
replayed. No changing-source family refutes the one-source supplier.

## Why the first moment cannot be substituted at the ordinary point

The genuine edge

```text
M=1, D=K=105,
C=584426301465286624210133004445,
m'=3087323941908040709
```

has indicator one, while V(105)/2^105 is about .009420619. The
equation, units and floor are exact. This refutes an indicator bound
by its Haar average; it does not refute a suitable source-dependent
inequality.

There is also a structural control. Replace 3^K by A_K=2^K-1,
retaining the same toll set and odd-child requirement. The fibre
bijection uses multiplication by an odd product and still gives
exactly V(K) children, so the same first moment and source-space
dimension calculation apply. Yet every fixed positive unit b has

```text
2^K b=(2^K-1)b+b
```

for all sufficiently large K, with toll b, constant bank b, and c=0.
Thus such a null exceptional set can contain every ordinary source
of interest. This changes the multiplier and is not a counterexample
to the positive-three target. It tests the claimed sufficiency of
counting, positivity, toll size and a real upper envelope alone.

A finite source-interval count does not remove the gap. If a word
has Q_n accepted residues modulo 2^(N+1), counting below H has an
error up to Q_n. For fixed H that error need not vanish with n.
Controlling it at the specific residue of M is the unpaid arithmetic.

## Two-place and local-price repairs

On D=K, set S_n=Y_n/3^N. Its real limit is eta-M, whereas its
2-adic limit is -M. The exact product at the three displayed places is

```text
M+S_n=2^N m_n/3^N,
|M+S_n|_infinity |M+S_n|_2 |M+S_n|_3=m_n.
```

The ternary factor is 3^N, because m_n is prime to three, and the
dyadic valuation is exactly N, because it is odd. The other prime
norms supply 1/m_n. This is an identity, not a small nonzero integer
contradiction. An exact ceiling-toll test at K=60,...,69 retains this
denominator. Algebraicity or bounded height of eta is unproved;
finite-horizon rational eta_n has changing height.

Finite short-range counting tests on the three retained long paths
search D from 2 to min(2^16,floor(2^(gamma K))) at every actual bank.
They give the following counts at gamma=.03,.05,.10 respectively:

| Path | Counts |
| --- | --- |
| Source 1, 256 edges | 26, 73, 410 |
| Source 7, 120 edges | 22, 97, 3174 |
| Source 11, 80 edges | 14, 115, 6740 |

These are finite counts, not an invoked equidistribution theorem.
A count of allowed exponents is not an exclusion of every path
through the allowed banks. No discrepancy bound at one ordinary
source is derived from them.

The conditional per-edge radical majorant also retains a bank cost.
After dividing a=3^D m, b=C and a+b=2^K m' by their common gcd,
the hypothetical abc inequality with exponent 1+eps implies the
weaker bound

```text
K+log m' <= (1+eps)(log 6+log m+log m'+log C)+O_eps(1).
```

The normalization only strengthens this displayed majorant. Its
right side still contains log m. At eps=.01 and with the additive
constant set to zero, the retained paths have respectively 2,1,1
violating edges, checked by integer powers. This is not a test or
disproof of abc with its unknown constant. Summing this majorant
does not cancel the historical banks.

A theorem counting exceptional subspaces, without controlling their
heights or its dependence on dimension, does not itself provide the
length-independent source price. No unverified preprint result is
used as a premise here.

## Remaining input and controls

The positive-three multiplier must supply additional arithmetic for
one ordinary source, beyond the source-space count. The
[[research/spine_potential/pointwise_slack/prices|selective record-tree
interface]] and the [[research/spine_potential/pointwise_slack/duals|retained
cyclic quotient]] remain proposed ways to use that source. Their
failure to supply a bound is not a prohibition on every repair.
Native minus changes the positive-tail argument; native five has
its own multiplier and real envelope. Generalized finite paths
need not be words of a single Collatz orbit.
