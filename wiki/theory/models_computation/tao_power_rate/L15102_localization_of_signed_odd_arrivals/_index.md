---
name: theory/models_computation/tao_power_rate/L15102_localization_of_signed_odd_arrivals
desc: |
  A prescribed odd unit forces positive signed mass from
  polynomially bounded starts at a nearby depth. Every growing
  cutoff preserves the limiting norms of order above one.
  No upper bound excluding a fixed surviving start follows.
tags: []
sources: []
id: L15102
statement: |
  For positive odd u use Su=(3u+1)/2^g(u), g(u)=v_2(3u+1),
  H_j(u)=sum_(i<j) g(S^i u), b_j(u)=3^j u/(2^H_j(u) S^j u).
  For real t set D_t(u)=sum_(Sv=u) b_1(v)^(it)/v-1/u,
  B_j(t,y;X)=sum_(u<=X, S^j u=y) b_j(u)^(it) D_t(u),
  including all odd starts and visits. Use the paper's
  strict arrivals estimates at tilt 1/16. For a=20 there
  exist c,C>0 and nondecreasing integer H(x)>=1 of size x^o(1)
  such that for every odd x prime to three and n>H(x)
  some 0<=d<=H(x) has B_(n-d)(0,S^n x;X)>=c/x simultaneously
  for all X>=C x^a including infinity. For fixed x one d
  works for all sufficiently large n. Also a=11 using L13799
  and a=1000000/93689 using L14098, with their finite-place
  rational Subspace Theorem and numerical inputs. With the
  corresponding a, for all sufficiently large integers B
  and any N>=1, cut at X=B^a, keep g(v)<=4 ceil(log_2 B)
  in D_0 and sum the positive parts of B_N(0,y;X) over y>1.
  This sum is nonincreasing in N and a sum <=B^(-2) implies
  S^(N+H(B)) x=1 for all such x<=B.
  Independently of image bounds, for each 1<p<=infinity
  and A>0, the counting l^p norm over positive odd y of
  sup_(Y>=X,|t|<=T_0) |B_j(t,y;infinity)-B_j(t,y;Y)|
  is O_(p,A)((1+T_0)(1+log X)^(-A)) uniformly over j>=0,
  X>=2 and T_0>=0. Thus the limiting norms of L14170
  on y>1 persist at every cutoff growing with depth.
  [map: positive odd returns]
status: proved
tier: 0
depends_on: [L13799, L14098, L14170]
created: 2026-12-25T02:32:53Z
updated: 2026-12-25T02:32:53Z
---

# theory/models_computation/tao_power_rate/L15102_localization_of_signed_odd_arrivals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15102_localization_of_signed_odd_arrivals/_proof|_proof]]: Cut at the first tilted minimum. A positive weighted average
selects one depth which controls the earlier depths.
Count large cut sites by their first drop or their image,
then estimate omitted starts in each strict column.

***

**At every sufficiently late target of a prescribed odd unit,
one nearby return count gives a positive difference with the
same starting cutoff throughout the tail.**

## Statement

Write $T(2v)=v$, $T(2v+1)=3v+2$ and $Su=(3u+1)/2^{g(u)}$
on positive odd $u$, with $g(u)=v_2(3u+1)$. A unit is odd and
prime to three. Set $Lf(y)=\sum_{Su=y}f(u)$, $h(u)=1/u$,
$M_j=L^jh$, $D=Lh-h$. Include all visits. Put
$$
 B_j(y;X)=\sum_{u\le X,\ S^ju=y}D(u),\qquad
 B_j(y;\infty)=M_{j+1}(y)-M_j(y).
$$
Use $a=20$ with the strict arrival estimates below. With the
indicated image estimates one can take $a=11$ or $10^6/93689$.
There are absolute $c,C>0$ and a nondecreasing integer function
$H(x)\ge1$ of size $x^{o(1)}$ for each version. For every unit
$x$ and integer $n>H(x)$ there exists $0\le d\le H(x)$ such that
$$
 B_{n-d}(S^nx;X)\ge c/x\qquad(Cx^a\le X\le\infty).
$$
For fixed $x$ the same lag $d$ can be used for all sufficiently
large $n$. All versions include the target one.

For an integer $B\ge2$ take $X=B^a$ and in $D$ keep only parents
$v$ with $g(v)\le4\lceil\log_2 B\rceil$. Define $J_B(N)$ as the
sum over $y>1$ of the positive parts of these modified entries
$B_N(y;X)$. This finite rational sum is nonincreasing in $N$.
For all sufficiently large $B$ and any $N\ge1$,
$$
 J_B(N)\le B^{-2}\quad\Longrightarrow\quad
 S^{N+H(B)}x=1\quad\text{for every unit }x\le B .
$$

There is also a norm estimate without the image bounds.
Put $H_j(u)=\sum_{i=0}^{j-1} g(S^iu)$ and
$b_j(u)=3^j u/(2^{H_j(u)}S^ju)$. For real $t$ let
$$
 D_t(u)=\sum_{Sv=u}b_1(v)^{it}/v-1/u,\qquad
 B_j(t,y;X)=\sum_{u\le X,\ S^ju=y}b_j(u)^{it}D_t(u)
$$
using real natural logarithms for the powers. Thus $D_0=D$ and
$B_j(0,y;X)=B_j(y;X)$. For $1<p\le\infty$, $A>0$,
$j\ge0$, $X\ge2$, $T_0\ge0$, uniformly over the last three,
$$
 \left\|\sup_{Y\ge X,\ |t|\le T_0}
 |B_j(t,\cdot\,;\infty)-B_j(t,\cdot\,;Y)|\right\|_{\ell^p}
 \ll_{p,A}(1+T_0)(1+\log X)^{-A}
$$
with counting measure on positive odd targets. Hence on $y>1$
every $X_j\to\infty$ gives the same limiting norms as in L14170,
locally uniformly in $t$.

## What it says

The sign is taken after grouping all starts at each target.
At a fixed cutoff each row is the transport of the preceding
row by one odd return. The finite test can pass at some $N$
for unbounded $B$ exactly when every positive integer reaches
one.

## What it does not give

The constants are ineffective. No estimate forces the test
to pass, and the maximal norm estimate does not include $p=1$.

## What was on file and what is new

L15020 averages differences and separates two types of exceptional
components. L15021 cuts the starts in two reciprocal sums before
subtraction. Here the subtraction is made at each site before
the cutoff, so parents of a retained site can lie beyond it.
The positive lower bound concerns an individual target, at one
depth selected for all larger cutoffs.

**The search behind "new".** The ledger, theory, research and
library were searched on 2026-12-24 for signed incoming weights,
signed reciprocal sums, strict columns, polynomial cutoff,
$Lh-h$ and $M_{n+1}-M_n$. No literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. Working notes supplied the
strict column argument, depth selection and the polynomial
cutoffs 20 and 11. An Astra reader separate from the writer
and the card author checked the localization and proposed the
maximal norm bound. The card author derived both arguments,
the one-row test and the smaller image cutoff. No formal
verification or independent tier record is filed.

**Dependency roles.** The paper's “An interval and a small odd
modulus”, “The offset measure” and “Summable errors on strict
arrivals” in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
supply uniform cancellation, size and variation at tilt $1/16$.
The count at a fixed multiple of the input length comes from
[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|L13799]]
for $a=11$ and from the zero schedule of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
for $a=10^6/93689$. Both use the finite-place rational Subspace
Theorem and the integer estimates on their cards.
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]]
supplies the uncut limiting norms. These inputs are used at
their stated scope without rederiving their proofs.

## How to verify

In [[theory/models_computation/tao_power_rate/L15102_localization_of_signed_odd_arrivals/_proof|the proof]]
check the initial term in the convolution, the use of earlier depths
for paths dropping early, and the difference between a first norm
on one octave and the higher norms after summing all octaves.

## Roadmap

A counterexample supplies a unit missing one, hence a persistent
positive contribution above one. The missing upper bound must
control the starts retained at that fixed cutoff.
