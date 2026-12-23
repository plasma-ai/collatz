---
name: theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/evidence
desc: |
  Replay the three-point and rate comparisons and the depth-sixteen
  centered correlation bound with integer arithmetic.
tags: []
sources: []
created: 2026-12-23T07:32:12Z
updated: 2026-12-23T07:32:12Z
---

# theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/evidence

[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_index|..]]

[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/evidence/main.py|main.py]]: Check the scalar bounds, compare all lags at depth seven
and reconstruct the centered moment at depth sixteen.

***

Run from the repository root with Python in the repository
environment and a C++17 compiler named `c++` supporting unsigned
128-bit integers.

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/evidence/main.py
~~~

Allow a few minutes, 1 GiB free memory and 256 MiB temporary space.
The driver builds [the integer calculation](util/row.cpp) in a fresh
temporary directory. It uses one thread and writes one table per
modulus. Append `--quick` to check the scalar bounds and the small
instance only. The full run also tests the depth-sixteen inequality
in the [proof](../_proof.md). Neither run tests the asymptotic counts,
the Subspace Theorem input or the passage to arbitrary depth.

In a full replay the program printed `ALL CHECKS PASS (9 checks)`.
The depth-sixteen deficit was $2947907304$, the row mass was
$73042271030916448094045$, and the moment upper numerator at
160 bits was $981461163062018665507561520275510$. Computing both
rows and the scalar bounds took about 67 seconds including compilation.

## Three-point inequality

For $k=1,2$ put $x\in[0,1]$ in $k$ positions and 1 in the other
positions. Take $r=71/59$, $c=77/400$ and write
$$
 g=(3-k+kx^r)/3,\qquad A=g^{2/r},\qquad
 B=((3-k+kx)^2+2c(1-x)^2)/9 .
$$
The target is $A\ge B$. Both are convex. On $[a,b]$ the driver
compares the tangent to $A$ at $a$ with $B$ at both endpoints.
Concavity of the difference between this line and $B$ gives the
whole interval. It rounds each power in $A(a)$ and
$A'(a)=(2k/3)g(a)^{47/71}a^{12/59}$ down to a multiple of
$2^{-48}$ by integer powers. A failed test bisects the interval
and fails the check if the subdivision limit is reached.

For $t=999/1000$ and $x\in[t,1]$ use $g\ge x^2$, $g\le1$ and
$2r-2<1$ to get
$$
 A''(x)\ge 2k^2(2-r)t/9 + 2k(r-1)t^2/3
 > (2k^2+4c)/9=B''(x).
$$
The values and derivatives agree at 1. The driver covers $[0,t]$
by the tangent test.

## Lower mass

With $u=(z-1)/(z+1)$ for $z=2,3$, the first 24 terms of
$2\sum_{i\ge0}u^{2i+1}/(2i+1)$ give a lower bound on $\ln z$.
The remaining terms sum to at most $2u^{49}/(49(1-u^2))$.
The resulting bounds prove
$$
 10^{-15}\cdot630929753571457<\lambda,\qquad
 10^{-15}\cdot369070246428542<1-\lambda .
$$
The scalar tests also check the binary bias and both pairs of
matching margins.

Starting with mass $10^{23}$ at zero, use the first lower weight
on each input $i$. Add the result at $(1+3i)2^{-1}$ modulo $3^d$.
At the next 63 gaps halve the residue and multiply the weight by
the second lower weight. Round each weight multiplication down.
The calculation stops early only at weight zero. The first-gap
formula thus gives pointwise lower masses. Each product before
division is at most $10^{38}<2^{128}$ and every row sum is at
most $10^{23}$. At the last depth keep only the row $a_i$ at
$2+3i$ and count the mass over all residues. The required deficit
and retained mass are
$$
 \Delta=2947907304,\qquad B_2=73042271030916448094045.
$$

## Cyclic correlations

Write $n=3^{d-1}=3D$. For each of three pairwise coprime moduli
$p$ in the driver, the transform uses a root $w$ with
$w^n=1$ and $\gcd(w^{n/3}-1,p)=1$. Thus $w$ has order $n$
modulo every prime divisor of $p$. For each $0<j<n$, $w^j-1$ is
a unit, so the geometric sum vanishes. This proves inversion with
the reciprocal root and the factor $n^{-1}$, without a primality
assumption. Here $p\equiv1\bmod n$ gives $n^{-1}=-(p-1)/n\bmod p$.

After reversal of the ternary index digits, each stage joins three
transforms of length $m$. At index $j$ within a child transform,
multiply the three values by $1,w^{jn/(3m)},w^{2jn/(3m)}$.
Take their three-point transform with $\rho=w^{n/3}$, using
$\rho^2=-1-\rho$. All sums before reduction lie in $[0,3p)$
and products of the reduced inputs are below $p^2$. For the
unreduced factor, $(b+p-c)\rho<2p^2<2^{125}$. The check
requires $p<2^{62}$ and uses 128 bits for multiplication.

Multiply frequency $k$ by frequency $-k$ and invert. This gives
$b_h=\sum_i a_i a_{i+h}$ modulo $p$. Check symmetry at every lag
and compare five lags with direct sums in each ring. Reconstruct
by the Chinese remainder theorem. The product of the moduli
exceeds $10^{46}\ge B_2^2$, so every answer is unique. The
driver checks $\sum_h b_h=B_2^2$. At depth seven it independently
forms the row with inverse powers of two and checks every lag
by direct summation, using symmetry for the reflected triples.

## Moment and error

For $(u,v,w)=(b_h,b_{h+D},b_{h+2D})$ set
$$
 Z=((u-v)^2+(v-w)^2+(w-u)^2)/(2B_2^4).
$$
Compute an upper bound for $Z^{189/128}$ in units of $2^{-160}$.
Round $Z$ upwards and take seven successive square roots with
upward rounding. Multiply the initial bound and roots numbered
$2,3,4,5,7$, then round up once. Their exponents sum to $189/128$.
At depth seven the driver checks each rounded result directly by
integer powers. It counts $h=0$ once and $1\le h\le(D-1)/2$ twice
because reflection permutes the three correlations. The full test
requires
$$
 \sum_{h<D} Z_h^{189/128}\le S/2^{120},
 \qquad S=892633727803199852235 .
$$
This compares an upper bound with $S$ and does not require equality
of the rounded sums. Finally it checks
$$
 D^{125}(S/2^{120})^{64}<(1905/10000)^{189},\qquad
 4D\Delta/B_2<10^{-6},
$$
$$
 D^8<(100922/100000)^{13419},\qquad
 (190501/10^6)(100922/100000)<192258/10^6<77/400.
$$
The [proof](../_proof.md) gives the normalization, the error from
omitted mass and the change of norm.
