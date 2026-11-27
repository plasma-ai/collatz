---
name: theory/g0_cycles/L2059_actual_root_rotation_divisor/_proof
desc: "Proof of L2059: Cancellation at the actual arithmetic root bounds return divisors and excludes contracting common-prefix blocks."
tags: []
sources: []
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T13:00:00Z
---

# theory/g0_cycles/L2059_actual_root_rotation_divisor/_proof

***

## Common prefix and actual root

Equal normal prefixes have the same actual numerator $R$, regardless
of the final reversal exponent. The sum recurrence gives
$S_0=(B+1)RP/D$. In $(X-1)Q-(X^k-2^h)$, the coefficients are
successive differences of $2^{s_j}$, including the final difference
$2^h-2^{s_{k-1}}$. They are nonnegative, sum to $2^h-1$, and the
first difference vanishes because $b_0=0$. Therefore $d\le k-2$
and $C>0$. Substitution at the actual root $N/q$ gives

$$ (N-q)P=q^{k-d}C-D. \tag{1}$$

As $D$ is odd, $q$ is invertible modulo $D$. Consequently
$\gcd(D,P)\mid C$ and
$\gcd(D,(N-q)P)=\gcd(D,C)$. The integrality condition
$D/\gcd(D,P)\mid(B+1)R$ implies the asserted relaxed condition.
The possible excess in $\gcd(D,C)$ is controlled by $N-q$; equality
of the two gcds is not claimed.

If $q>N$, positivity of the coefficients gives

$$C\le q^{k-2}(2^h-1),\qquad D>q^k(2^h-1).$$

Thus $D/\gcd(D,P)\ge D/C>q^2$. L2057 gives

$$ (B+1)R<2^{m-n+1}N<2^{2m-n+1}\le q^2,$$

a contradiction. This covers arbitrary nonconstant block totals and
arbitrary common normal prefixes, at arbitrary count. Constant totals
give $F=0$ and are outside this proof; reduction to a repeated one-block
pattern uses L2050 and inherits its published logarithm-bound qualification.

For $b=0^jv$ with a fixed nonzero core $v$, the initial equal
coefficients cancel, so $F$ and $C$ are independent of $j$. The exact
gcd follows by computing $2^h q^k-N^k$ modulo the fixed $C$. In particular,

$$v=1101:\ F=X^3+2X^2+4,$$
$$v=1000111:\ F=X^6+2X^2+4X+8,$$
$$v=100101:\ F=X^5+2X^2+4.$$

At $n=36,m=57,H=21$, the retained counts $k=7,11,13$ have
$\gcd(D,P)=7,71,1595$ and $\gcd(D,C)=7,71,11165$.
The evidence checks padding lengths one through twenty. No resultant
norm over unrelated roots is used by (1).

## Unequal numerators

Write $a_j=R_j2^{s_j}$. By the choice of $u=s/t$, the coefficients
$ta_j-sa_{j-1}$, including the cyclic final coefficient, are nonnegative.
The coefficient at degree $k-1$ vanishes at the chosen attainer.
When $F\ne0$, its degree is at most $k-2$ and $C>0$.
Evaluation gives

$$ (tN-sq)P=q^{k-d}C-tR_0D. \tag{2}$$

Again $\gcd(D,P)\mid C$. Here $S_0=(B+1)P/D$, with the
numerators already incorporated in $P$, giving the stated divisibility.
If $N/q\le s/t$, the left side of (2) is nonpositive, hence
$q^2C\le tR_0D$. The extra inequality
$q^2>(B+1)tR_0$ forces $D/C>B+1$ and contradicts integrality.

Neither this extra inequality nor the common-prefix size bound is
automatic in its complement. The
[[research/g0_cycles/global_large_reversal_returns/arithmetic_obstructions|exact counterexamples to those size relaxations]]
leave (1) and (2) valid and the full source question open.
