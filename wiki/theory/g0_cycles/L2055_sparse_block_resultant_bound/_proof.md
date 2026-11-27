---
name: theory/g0_cycles/L2055_sparse_block_resultant_bound/_proof
desc: "Proof of L2055: A binary block word has a controlled common divisor via its odd resultant, with an exact 2-adic valuation and a discrepancy norm bound."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# theory/g0_cycles/L2055_sparse_block_resultant_bound/_proof

***

## Divisibility by the resultant

Write $\mathcal R=\operatorname{Res}(X^k-2^h,Q)$.
Direct expansion gives

$$P=2^{m(k-1)}Q(N/2^m).$$

Modulo any common divisor of $D$ and $P$, $2^m$ is a unit, and $N/2^m$
is a common root of $f$ and $Q$. The integer polynomial Bezout identity
for the resultant shows that this divisor divides $\mathcal R$.
Because $D$ is odd, it divides the odd part $\Omega$.

## Nonvanishing and exact valuation

In a splitting field over the 2-adic numbers, every root $\alpha$ of
$f$ has valuation $h/k$. The terms of $Q(\alpha)$ have valuations

$$s_j+(k-1-j)h/k=(k-1)h/k+d_j.$$

These are distinct: equality for $j\ne\ell$ would imply
$k\mid(j-\ell)h$, impossible since $\gcd(h,k)=1$ and
$0<|j-\ell|<k$. Therefore the least valuation cannot cancel.
In particular $Q(\alpha)\ne0$ at every root, and multiplication over
all $k$ roots gives

$$v_2(\mathcal R)=h(k-1)+k\min_jd_j. \tag{1}$$

This also proves the resultant is nonzero; the displayed quantity is an
integer because it equals $ks_j+(k-1-j)h$ at the minimizing index.

## Complex norm bound

On the complex roots $2^{h/k}\omega^\ell$, Parseval for the finite Fourier
transform gives

$$\frac1k\sum_{\ell<k}|Q(2^{h/k}\omega^\ell)|^2
 =2^{2h(k-1)/k}\sum_{j<k}2^{2d_j}.$$

Apply the arithmetic-geometric mean inequality to these $k$ squared
absolute values, then divide the product by the square of the exact power
of two in (1). This yields

$$\Omega^2\le\left(\sum_{j<k}2^{2(d_j-\min d)}\right)^k
 \le k^k2^{2kw}. \tag{2}$$

The exponent $kw$ is integral, so the last bound can be tested using only
integers even when the intermediate terms are algebraic.

## Source consequence and limitation

For equal-length all-one-prefix blocks, the normalized sum recurrence
of L2051 is

$$S=\frac{(B+1)R P}{D},\quad B=2^H,\quad R=3^n-2^n.$$

If $S$ is an integer, $D/\gcd(D,P)$ divides $(B+1)R$.
Since $\gcd(D,P)\mid\Omega$, the smaller divisor
$D/\gcd(D,\Omega)$ must divide it too. Consequently

$$\frac{D}{\gcd(D,\Omega)}>(B+1)R \tag{3}$$

excludes an ordinary source. The converse is not asserted.
At $H=21,n=36,m=57$, exact tests give:

| Binary increments | $\gcd(D,P)$ | $\Omega$ | Bits in $D/\gcd(D,\Omega)$ |
|---|---:|---:|---:|
| 0001101 | 7 | 35 | 399 |
| 00001000111 | 71 | 355 | 625 |
| 0000000100101 | 1595 | 1595 | 734 |
| Mechanical word of length 13 with three ones | 1 | 1 | 744 |

In each row $(B+1)R$ has 79 bits and (3) holds. The first row refutes the
extension of mechanical-word coprimality to all binary block words.
These finite tests do not control (2)'s degree and discrepancy growth at
arbitrary $k$. Unequal block lengths also destroy the common $N,R$
factorization used here. Those are the precise remaining inputs for a
general source exclusion.

The resultant lemma is valid for other odd multipliers as an algebraic
divisibility. The forcing-one exclusion uses the specific $(B+1)R$ in
(3); forcing $d$ replaces it by $|d|(B+1)R$. The norm bound alone is not
a forcing-invariant exclusion of known control cycles.


**Verification record.** Author-recorded proof and exact author checks; no independent review.
