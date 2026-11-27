---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/failed_families
desc: "Exact scopes of failed sparse directions, guarded rational zeros and insufficient determinant estimates."
tags: []
sources: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:20:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/failed_families

***

The [paid two-direction construction](_index.md) changes both the
selection and, after descent, the contact grammar. The following
failures have narrower scopes. None is a universal upper bound on
growing signed-phase kernels.

## The guard does not characterize irrationality

Let $\alpha\in\mathbb Z_2$, $Q=2^P$,
$C=\{(A,B):A\alpha+B\equiv0\pmod Q\}$ and
$L=C\cap(3\mathbb Z\times\mathbb Z)$. Its determinant is $D=3Q$.
The guarded subset $G=L\setminus3C$ is precisely $3\nmid B$.
Let $\lambda$ be the shortest nonzero sup norm in $L$ and $\mu$
the shortest guarded norm. If a shortest vector is guarded then
$\mu=\lambda\le\sqrt D$. Otherwise

$$
\frac{D}{2\lambda}\le\mu\le\frac{D}{\lambda}.
$$

For completeness, pigeonhole in $\mathbb Z^2/L$ gives
$\lambda^2\le D$. A shortest vector is primitive in $L$, so extend
it to a lattice basis $(w,v)$. Reflections and coordinate exchange
put $w=(\lambda,b)$ with $0\le b\le\lambda$. Shift $v$ by an
integer multiple of $w$ so $-\lambda<v_1\le0$, orienting its
determinant positively. Then
$v_2=(D+bv_1)/\lambda$ lies between zero and $D/\lambda$;
also $|v_1|\le\lambda\le D/\lambda$. If $w\in3C$, the other
basis vector must be guarded, proving the upper bound. Write $w=3u$.
Minimality implies $u\notin L$, so $3\nmid u_A$; all vectors of
$L$ parallel to $w$ are unguarded. A guarded $v$ is independent, and
$D\le|\det(w,v)|\le2\lambda\|v\|_\infty$ proves the lower bound.

For irrational $\alpha$, $\lambda\to\infty$: otherwise a fixed
nonzero vector occurs at arbitrarily large cutoffs and vanishes at
$\alpha$. The bounds therefore imply $P-\log_2\mu\to\infty$.
The converse is false. For $\alpha=1/3$ the guarded exact zero
$(3,-1)$ has $\mu=3$ for every $P\ge3$, so the same surplus diverges.
For a reduced rational $p/q\in\mathbb Z_2$, $q$ odd, a denominator
divisible by three gives a guarded zero and eventual constant $\mu$.
If $3\nmid q$, every rational zero in $L$ is unguarded and the
cutoff surplus stays bounded. In particular the guard excludes all
integer roots, as needed at the original bank. For $\alpha=-M$ the
zero is $(1,M)$.

This lemma does not invalidate finite guarded bounds or prohibit a
source-specific asymptotic estimate by lattice reduction. It identifies
the missing input as that estimate, rather than an algorithm choice.

## A determinant's local valuations do not bound its real bulk

For nonnegative integer exponents $E_{ij}$ with unique minimum and
maximum permutation sums $S_{\min},S_{\max}$, let
$N=3^{S_{\max}}\det((2/3)^{E_{ij}})$. Then
$N\in\mathbb Z$, $\nu_2(N)=S_{\min}$, $\nu_3(N)=0$, and

$$
\left|\frac N{2^{S_{\min}}}\right|
=3^{S_{\max}-S_{\min}}
\left|\sum_\sigma\operatorname{sgn}(\sigma)
(2/3)^{S_\sigma-S_{\min}}\right|.
$$

A real lower bound by half the displayed power of three needs the
additional absolute off-minimum sum to be below $1/2$.
For consecutive TM/P2 blocks, the $n-1$ adjacent transpositions
alone contribute at least $(n-1)4/9$; for $n\ge3$ this criterion
fails. P2 already has other-term weight $2/3$ at order two.
Negative exponents also invalidate the asserted integrality: the
one-entry exponent $-1$ gives $N=1/2$.

For a pure quadratic exponent $sk^2/2$ the extreme spread is
$sn(n^2-1)/6$. For the diagonal P2 block centered at $n$ it is
$n(n^2-1)/4$ for odd $n$ and $n(n^2-2)/4$ for even $n$.
These spreads do not control real cancellation or the full gcd of
an evaluated vector. A cofactor's large residual odd part is not by
itself a primitive-height lower bound.

## Explicit families that fail, and what repairs them

[[theory/g1_tower/L3226_sparse_convex_cramer_values/_index|L3226 proves exact sparse valuations and the fixed-degree negative quadratic bound]].
The finite grid uses anchors $12,20,40$, numerator degrees
$8,16,24,32,40$, contact counts $2\le c\le\min(10,N-1)$, and
support $\{0,\ldots,c-1,j\}$ for $c\le j\le N$.
All 2,565 original surpluses are negative, all prefix gcds are one,
and all original roots are negative. The maximizing sampled column
has $j=c$; no all-degree optimality claim follows.

For P2 write $F(z)=T(u_0)+\kappa T(u_1)$ with
$T(Y)=\sum_{k\ge0}q^{k(k-1)/2}Y^k$,
$q=(2/3)^6$, $u_0=(2/3)^4z^2$, $u_1=(2/3)^3u_0$ and
$\kappa=(2/3)z$. The two-point type-II construction uses

$$
C(T)=\prod_{i=0}^1\prod_{s=h_i+1}^{h_i+n_i}(1-u_iq^sT),
\qquad b_k=C_kq^{-k(k+1)/2}.
$$

At orders $L=4,8,\ldots,28$, all splits $n_0+n_1=L$ and
$h_i=L+m_i$, take shifts $(0,0),(s,s),(s,0),(0,s)$ for
$s=L/4,L/2,L$. These 1,190 forms all have negative original surplus.
The mixed type-I test has even $m$, $r=2n-m$, $n=2,4,\ldots,14$,
numerator cut $p\in\{n,\max(m,r),2n\}$, $2n$ contacts and
alignment $B_1(1)=\kappa B_0(1)$. All 168 directions also lose.
At the seven balanced orders the two constructions give exactly the
same primitive direction. This is finite agreement, not a uniqueness
theorem for all simultaneous approximation methods.

The one-dimensional automatic systems use six TM components at
degrees one, two and three, and twelve components at degrees one
and two. All five retained directions lose after primitive original
height. Removing one contact exposes a second image direction.
Optimizing its complete coefficient norm gives the positive table
in the main sketch. Thus extending these negative samples to all
directions of the same automatic representation is false.

Single-orbit calibration with
$q=2^{a+c}/3^a$, $(a,c)=(1,0),(1,1),(2,0),(2,1),(4,0),(4,1)$,
and degrees $4,8,12,16,18$ is retained as a 30-case comparison.
The case $(1,1)$ has $q>1$ in the real place and is outside the
contracting-tail hypothesis. These calibrations do not settle either
the P2 two-point or TM signed-component height problem.

## A sparse real condition alone is insufficient

Put $\lambda_j=(3/2)^{16j^2}/2^{2j}$ and $\epsilon_j=3^{-j}$.
There exists $\kappa\in[1,2]$ with
$\|\kappa\lambda_j\|\le\epsilon_j$ for every $j\ge1$.
Choose the nearest integer to $\lambda_1(3/2)$ and take its
closed $\epsilon_1/\lambda_1$ interval. At each next stage choose
the nearest integer to the previous midpoint times $\lambda_{j+1}$.
The ratio
$\lambda_{j+1}/\lambda_j=(3/2)^{16(2j+1)}/4$
exceeds $3^j$, so the next interval lies inside the previous one.
Nested compact intervals give the claimed positive real number;
the first six stages are checked exactly.

This does not construct a Collatz source constant. It refutes a
sparse real-only obstruction lacking the exact word coupling.
Likewise irrationality of every formal H1 source asks for more than
excluding actual positive-integer H1 orbits. No converse or strictness
theorem between those formulations is asserted.

The post-mortem is constructive: isolated columns do not test the
whole image. The tested replacement is to optimize the complete
two-direction lift and its norm, then exploit the resulting block
contact grammar. Its remaining failure point is a uniform cofinal
height estimate, not rank, finite content or root omission.
