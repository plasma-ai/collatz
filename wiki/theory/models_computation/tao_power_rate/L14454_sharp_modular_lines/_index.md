---
name: theory/models_computation/tao_power_rate/L14454_sharp_modular_lines
desc: |
  The maximal line sum in directions (1,a) has a sharp dth
  moment bound for all moduli. A weighted bound at prime powers
  gives the exact constant for independent uniform slope
  coordinates on cosets of the powers of three modulo 2^m.
  General slope weights have no sharpness claim.
tags: []
sources: []
id: L14454
statement: |
  For integers N,d>=2 put R=Z/NZ. For f:R^d->[0,infinity)
  and a in R^(d-1) put H_a=max_b sum_(v in R) f(v,b+av)
  over b in R^(d-1). Use counting measure on points. For
  uniform a in R^(d-1), E_a H_a^d <= C_N^(d-1) sum_x f(x)^d
  with best coefficient, C_N=sum_(h dividing N) phi(h)/h
  and phi Euler's totient. For N=q=p^m, p prime and m>=1,
  take nonempty subsets A_i of R and arbitrary
  probability weights alpha_i on A_i, 1<=i<d. Set K(r,s)=
  gcd(r-s,q) with K(r,r)=q and (K alpha_i)(r)=sum_(s in A_i)
  K(r,s) alpha_i(s). Then sum_(a in product_i A_i) H_a^d
  product_i (alpha_i(a_i)/(K alpha_i)(a_i)) <= sum_x f(x)^d.
  For N=2^m with m>=3, each A_i a prescribed coset of <3>
  in the unit group and a uniform on product_i A_i, the
  best coefficient in E_a H_a^d <= C sum_x f(x)^d is
  C=(2m-1)^(d-1). [map: modular affine lines]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T04:18:56Z
updated: 2026-12-23T04:18:56Z
---

# theory/models_computation/tao_power_rate/L14454_sharp_modular_lines

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14454_sharp_modular_lines/_proof|_proof]]: One polynomial gives a rank bound for all the slopes.
Repeating interpolation nodes at prescribed frequencies
gives the weighted inequality. Products give the general
modulus, and lines through zero give equality.

***

**For slopes uniform in the chart $(1,a)$, the sharp
coefficient for the $d$th moment of the maximal line sum
is $(\mathbb E_v\gcd(v,N))^{d-1}$ with $v$ uniform modulo $N$.**

## Statement

Fix integers $N,d\ge2$ and put $R=\mathbb Z/N\mathbb Z$.
For $f:R^d\to[0,\infty)$ and $a\in R^{d-1}$ put
$$
 H_a(f)=\max_{b\in R^{d-1}}\sum_{v\in R}f(v,b+av).
$$
Write $H_a=H_a(f)$. Sum over points with counting measure.
All expectations below use probability on slopes.

For $a$ uniform on $R^{d-1}$,
$$
 \mathbb E_a H_a^d\le C_N^{d-1}\sum_{x\in R^d}f(x)^d,
 \qquad C_N=\sum_{h\mid N}\frac{\varphi(h)}h.               \tag{1}
$$
Here $\varphi$ is Euler's totient. The coefficient is best
possible for each $N,d$.

For $N=q=p^m$ with $p$ prime and $m\ge1$, take nonempty
$A_i\subseteq R$ and probability weights $\alpha_i$ on
$A_i$ for $1\le i<d$. Write $A=\prod_i A_i$ and
$$
 K(r,s)=\gcd(r-s,q),\qquad
 (K\alpha_i)(r)=\sum_{s\in A_i}K(r,s)\alpha_i(s).
$$
This is independent of representatives and $K(r,r)=q$.
Then
$$
 \sum_{a\in A} H_a^d\prod_{i=1}^{d-1}
        \frac{\alpha_i(a_i)}{(K\alpha_i)(a_i)}
 \le\sum_{x\in R^d} f(x)^d.                                 \tag{2}
$$

For $N=2^m$ with $m\ge3$, prescribe a coset $A_i$ of
$\langle3\rangle$ in the unit group for each $i$. The cosets
may differ. For $a$ uniform on $A=\prod_i A_i$,
$$
 \mathbb E_a H_a^d\le(2m-1)^{d-1}\sum_{x\in R^d}f(x)^d.       \tag{3}
$$
This coefficient too is best possible for each choice of
cosets.

## What it says

For a prime power, $C_{p^m}=1+m(1-1/p)$. At binary precision
$m$, averaging over all slopes therefore uses $1+m/2$ in
place of $2m-1$ in (3). The difference comes from the sizes
of the projections of the allowed slopes at each precision.

For an indicator function the right side of (1) is
$C_N^{d-1}$ times the size of the set. The left side allows
the intercept to be chosen separately for each slope. In
particular, if the set contains a full line of each slope,
its size is at least $N^d/C_N^{d-1}$. Sharpness in (1)
allows general nonnegative point weights.

## What it does not give

The directions here have first coordinate one. The claim
does not average over all projective directions or assert
optimality for arbitrary weights in (2). It supplies no law
of slopes for a given Collatz orbit.

## What was on file and what is new

The article's lemma “Projection of a pair of words” in
`paper/parts/p03_long_parity_words/joint_digits.tex` counts
slopes at which two pairs of words give the same intercept.
It uses that count in a conditional entropy bound. Here the
object being averaged is the $d$th power of a maximum over
intercepts, in arbitrary dimension. The
[[theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_proof|repeated nodes in the proof of L14152]]
give a triangular evaluation matrix for a determinant in the
lower bound for Mahler measure. Here the node frequencies
specify the slope weights and the orders of the differences
give the gcd factors in (2).

The [[theory/models_computation/tao_power_rate/L14391_stationary_affine_families/_index|stationary classification in L14391]]
mentions a maximal estimate from a fair-bit argument. Its
proof uses a different argument and never calls that estimate.
Here (3) treats its dyadic slope cosets. The first coordinate
of the direction is fixed to one, and the other coordinates
are drawn independently from those cosets.

Two special cases have close precedents. If $N=p$ is prime
and a set contains a full line of every slope in the chart,
(1) applied to its indicator gives size at least
$p^d/(2-1/p)^{d-1}$. This is the prime-field case of
[Bukh and Chao, Theorem 10](https://arxiv.org/abs/2108.00074v2),
after interchanging the first and last coordinates.

For $d=2$ the upper bound in (1) follows already from the
intersection estimate of
[Hickman and Wright, Lemma 4.5](https://arxiv.org/abs/1801.03176v2).
Choose one maximizing line for each slope. Two such lines of
slopes $a,b$ share at most $\gcd(a-b,N)$ points by the linear
congruence for the first coordinate. If $T$ has these line
indicators as rows, the symmetric nonnegative matrix $TT^*$
has row sums at most $NC_N$. Its largest eigenvalue is at
most that bound. Divide $\|Tf\|_2^2\le NC_N\|f\|_2^2$ by $N$.

[Dhar, Theorems 1.6 and 1.9](https://arxiv.org/abs/2209.11443v1)
averages over projective directions for functions taking
values in $\mathbb N$, with bounds depending on the weights.
At $q=p^m$,
[Lou, Lemma 4.3](https://arxiv.org/abs/2609.22485v2) uses
the same chart in a tube estimate over the $p$-adic integers.
For functions constant on residue classes modulo $q$ his
tube average is $H_a/q$ after maximizing. With probability
norms on points and slopes the norm bound there grows as
$O_{p,d}((m+1)^2)$. In this normalization (1) gives the exact
norm $[1+m(1-1/p)]^{(d-1)/d}$.

For the method, compare the triangular polynomial basis in
[Arsovski, version 1, Lemma 5](https://arxiv.org/abs/2108.03750v1)
and the passage from line multiplicities to polynomial
conditions in [Dhar, Lemma 2.21](https://arxiv.org/abs/2209.11443v1).
Here a single matrix keeps the individual cutoff at every
slope. Periodic lists with repeated nodes give the product
weights in (2). These comparisons supply context only.

**The search behind "new".** On 2026-12-23 the ledger,
theory, research, library and article were searched for
Kakeya, modular lines, maximal line sums, slope cosets,
Hasse derivatives, repeated nodes, $H_a^d$, $\gcd(a-b,q)$
and the totient divisor sum. The literature search covered
modular and finite field Kakeya bounds. The comparisons
make no claim of priority.

## Standing

Proved, tier 0. The
[[research/models_computation/tao_power_rate/sharp_modular_lines|report on the working proofs]]
describes the general modulus argument, the periodic list
argument and the dyadic specialization. The original texts
do not specify their writers' models. A GPT-6 writer gave
the version with one rank bound for all slopes together.
Opus 5.5 and Fable 5.2 readers independent of the writers
and the card author examined the original arguments. Fresh
readers of both models checked the joint rank version. A
separate GPT-6 reader checked all three statements against
the derivation here and read the cited comparisons. These
readings carry no verification tier.

The GPT-6 card author read all four texts on the line bounds
in full and derived the common rank bound, the triangular
matrix for the varying cutoffs, the weighted limit, the
coprime product step and both equality examples. The
translation of the cutoffs in the first argument and a
spectral radius consequence in the weighted argument were
read but are unused and were not derived here.

**Dependency roles.** The [proof](_proof.md) derives all
three estimates directly. The article, L14152 and L14391
supply comparisons only.

## How to verify

In the [proof](_proof.md), check that the same polynomial
survives reduction and annihilates every slope's rows at
its own cutoff. For the lower bound, check the derivative
order at each repeated node and the frequency of each
slope in the scaled sum. In (1) and (3) compare the line
through zero with the maximum at each input and count the
points supporting the proposed weights.

## Roadmap

No further input is needed for (1) through (3).
