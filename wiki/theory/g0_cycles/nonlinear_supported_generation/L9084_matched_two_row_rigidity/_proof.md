---
name: theory/g0_cycles/nonlinear_supported_generation/L9084_matched_two_row_rigidity/_proof
desc: "Proof and precise limitations of L9084."
tags: []
sources: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9084_matched_two_row_rigidity/_proof

***

Let $G=\gcd(x,z)$, $U=x/G,V=z/G$. Composition gives

$$
2^{a+b}z=m^2x+c(m+2^a),\qquad
\lambda=c(2^{a+b}V-m^2U)=(m+2^a)/G.
$$

Thus $\lambda$ is a positive odd integer, prime to $U,V,m$.
An internally matched target $u\to v\to w$ with the same oriented
ratio product has $w/u=z/x$, since that product is
$2^{a+b}w/(m^2u)$. The multiplier valuation forces two rows and the
2-valuation forces total exponent $B=a+b$. Composition at exponent $e$
then gives uniquely

$$
h=\frac{m+2^e}{m+2^a},\quad
u=\frac{(m+2^e)U}{\lambda},\quad
w=\frac{(m+2^e)V}{\lambda},\quad
v=\frac{mU+2^{B-e}V}{\lambda}.
$$

Necessity of $\lambda\mid m+2^e$ follows from $\gcd(\lambda,U)=1$.
For sufficiency reduce $2^B V\equiv m^2U\pmod\lambda$ and use
$2^e\equiv-m\pmod\lambda$ to obtain
$2^{B-e}V\equiv-mU\pmod\lambda$. Thus $v$ is integral as well.
Every numerator and denominator is odd, every state positive, and the two
unit equations hold exactly. Reduction modulo $m$ shows the states are
$m$-free. Exact exponents follow from odd outputs. None of this ensures
that the new state primes are paid.

A useful parametrized family before imposing internal matching is

$$
u=(2^e r+mU)/\lambda,\quad
v=(mr+2^{B-e}V)/\lambda,
$$

$$
u'=(2^{B-e}s+mU)/\lambda,\quad
v'=(ms+2^eV)/\lambda,\qquad rs=UV.
$$

For positive odd $r,s$ these formulas satisfy both unit equations and
preserve the product whenever all entries are integral. Substitution gives
$v=u'$ exactly when

$$
(r-U)(mr+2^{B-e}V)=0.
$$

Positivity forces $r=U,s=V$, recovering the matched family.

For any conservative internally matched block replacement, the ratio
product forces unchanged row count and exponent sum. Composing the old
and new blocks gives boundary scale $h=C(w')/C(w)$, where
$C(w)=\sum_i m^{k-1-i}2^{a_0+\cdots+a_{i-1}}$.
A common boundary between consecutive blocks is positive; hence matching
forces their scales to agree. Given equal scales, the resulting boundaries
are integral precisely when the reduced denominator divides the actual gcd
of the original boundary states. For an odd forcing, integrality of both
boundaries and the block affine equation implies integrality of every
intermediate state: reduce the whole equation modulo each prefix power of
two, then use the next odd-forcing equation to see each intermediate is odd.
This is a denominator test, not a support test.

For pair blocks suppose

$$
\frac{m+2^e}{m+2^a}=\frac{m+2^f}{m+2^b}=h,\qquad a<b.
$$

Then $e<f$ and $2^f-2^e=h(2^b-2^a)$. Since $v_2(h)=0$, comparison
of 2-valuations gives $e=a$, and hence $h=1$. Therefore a nonidentity
common scale needs every old first exponent equal. In a complete pair
tiling of repetitions of an odd primitive-period word, pair starts visit
every phase. All exponents would have to be equal. A constant-exponent
positive unit-3 cycle is fixed 1: composition or the single affine fixed
point gives $n=1/(2^a-3)$, positive integral only at $a=2$.

This rigidity is restricted to conservative blocks joined in source order.
It does not exclude nonlocal factorizations, changed counts, selecting only
some generated factors, or subsequent normalization of a different family.
