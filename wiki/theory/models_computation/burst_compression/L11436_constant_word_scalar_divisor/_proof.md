---
name: theory/models_computation/burst_compression/L11436_constant_word_scalar_divisor/_proof
title: Proof of L11436
desc: The complete argument, its exact finite inputs where needed, and its scope.
tags: []
sources: []
created: '2026-10-29T11:17:03Z'
updated: '2026-10-29T11:17:03Z'
---

# Proof of L11436

***

For columns $k_1<\cdots<k_n$, factoring row and column monomials
reduces the determinant of $Y^{\binom{i-k_j}{2}}$ to a Vandermonde
determinant on powers of $Y$. After a monomial, its factors are
$1-Y^{k_b-k_a}$ for $a<b$, up to sign.

At a primitive $d$th root, the multiplicity is the number of pairs of
chosen column indices congruent modulo $d$. Write $n=ad+b$, $0\le b<d$.
Among $n$ indices distributed over $d$ residue classes, this number is
at least

$$d\binom a2+ab,$$

since $\sum_t\binom{n_t}{2}$ is minimized when the residue counts
differ by at most one. Consecutive indices attain this minimum for every
$d$. Their Vandermonde product, after its monomial, is

$$G_n(Y)=\prod_{j=1}^{n-1}(1-Y^j)^{n-j}.$$

Cyclotomic factorization now proves the asserted common divisibility.
The quotient is integral, and monomial factors are coprime to $G_n$.
Consecutive columns give equality after a monomial. Its degree is
$D_n=\sum_{j=1}^{n-1}j(n-j)=n(n^2-1)/6$.

For a raw pivot lift with determinant quotient $D(Y)/Y^v$ and declared
complete degree $L$, write that quotient as $G_n(Y)H(Y)$. Its scalar is

$$9^L(D/Y^v)(8/9)=N_n\,9^{L-D_n}H(8/9),\qquad
N_n=\prod_{j=1}^{n-1}(9^j-8^j)^{n-j}.$$

The second factor is an integer. Thus every raw scalar, and every gcd
or integer linear combination of raw scalars, is divisible by the same
odd $N_n$. Choosing more raw pivots cannot remove it.

Moreover

$$\log_2 N_n=(\log_2 9)D_n+
\sum_{j=1}^{n-1}(n-j)\log_2(1-(8/9)^j)
=(\log_2 9)D_n+O(n).$$

The last estimate follows from convergence of
$\sum_{j\ge1}|\log_2(1-(8/9)^j)|$. This cubic logarithm eventually
exceeds $\log_2 R_n=(n^2+1)\log_2 9+16n^2$. The evidence checks the
strict inequality $N_{48}>R_{48}$ exactly. A nonzero integral input has
height at least one, so this defeats a uniformly paid raw scalar
construction even when every pivot is available. It does not defeat
the adaptive polynomial-image supplier.

For the repair divide $G_n$ as an actual polynomial common factor of all
pivot and replacement minors, then lower the degree by $D_n$. The
complete scalar is divided by exactly $N_n$. This is an integral
polynomial operation satisfying L11433, not primitive normalization of
an evaluated image. On the retained zero-word windows $n=12,24,36$,
$M=18n$, $c=n/2+1$, the three raw scalar gcds are exactly $N_n$.
The same retained Bezout coefficients therefore give divided gcd one.
The corrected degrees are $243,1458,3915$, proving equality with
$\Lambda$. The retained specialized vector is unchanged; its specified
coordinate is odd and its height is respectively less than
$2^{288},2^{1085},2^{2397}$, hence paid. At order 36 the raw image
$N_{36}r$ exceeds $R_{36}$ while the divided image $r$ is paid.

The general quotient cost is not silently bounded by one. Here every
divided minor is a finite integral polynomial explicitly determined by
its Vandermonde quotient; the full evaluation is proved by the displayed
factorization. No small coefficient-height claim is made for these
quotients. General words require their own certified common factors.
No cyclotomic-only classification of those factors is assumed.
