---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/cyclotomic_content
desc: Two complete-head divisors close dyadic clean windows; dense TM rank fails and sampling without carries has a remaining price gap.
tags: []
sources: []
created: 2026-10-28T21:03:33Z
updated: 2026-10-28T21:03:33Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/cyclotomic_content

The [clean-window method](clean_windows.md) can pay defects at every
power of two, despite the failure of its pure-tail stability test.
[[theory/g1_tower/L3978_dyadic_defect_source_irrationality/_index|L3978 proves irrationality of that complete source]]
with author standing. It retains the entire original prefix and uses
the first future defect in the exact Taylor valuation.

For $N=2^a$, $c=2N+1$, the full formal-base determinant has lower
content with cubic coefficient

$$
\min_{0\le v\le1}\frac{5-7v+15v^2+7v^3}{8}
\approx0.5319583964.
$$

The corresponding source precision has leading coefficient
$\min_{0\le u\le1}(80-60u+25u^2+35u^3/4)\approx52.4247106601$.
Those two estimates alone leave a cubic deficit of approximately
0.0021498180. A negative row-assignment estimate was therefore not
the right obstruction: it missed determinant cancellation, but even
the stronger content still needed another factor.

The additional factor is

$$
\prod_{d\ge1}\Phi_d(Q)^{\max(0,N-3d)},\qquad Q=q^{-1}.
$$

[[theory/g1_tower/L3977_clean_recurrence_cyclotomic_content/_index|L3977 proves this coefficientwise divisor]]
because the two-mode clean recurrence has Hankel rank at most $3d$
at a primitive $d$-th root of unity. Its odd integer specialization
lowers real height without lowering two-adic precision. An elementary
degree bound, without an asymptotic totient formula, gives the paid
margin $1499N^3/125000-O(N^2\log N)$.

The same proof can use $c=2N$ when the actual Taylor minimum is
unique, and $c=2N+1$ otherwise. The strict interlacing of their Taylor
thresholds proves that one always works. Source nonvanishing is not
inferred from a nonzero determinant polynomial.

The [[theory/g1_tower/L3978_dyadic_defect_source_irrationality/evidence/_index|shared evidence]]
reconstructs all primitive polynomials and their ordinary-word source
values. At offset $2N+1$ the retained finite examples are:

| N | Exact original precision | Coefficient norm logarithm | Gain divided by degree |
| ---: | ---: | ---: | ---: |
| 2 | 847 | 788.937042 | 29.031479 |
| 4 | 5023 | 4801.973729 | 55.256568 |
| 8 | 33318 | 32444.571825 | 109.178522 |
| 16 | 240509 | 236399.863520 | 256.821030 |

These samples are checks, not the cofinal proof.

## Recurrent defects: exact rank boundary and a tested repair

The finite-exponential premise fails for the Thue--Morse source.
At $Q=1$, its consecutive complete-head matrices at offset one
have full rank modulo 1000000007 for orders 4, 6, 8, 12, 16 and 24.
In particular, the order-six determinant is nonzero at $Q=1$ and
$X=1$, so even $Q-1$ is not a common coefficient factor of that
polynomial. This refutes applying the clean two-mode divisor there.
It does not bound other content or other matrices.

A stronger finite statement concerns every rational formal factor.
For the consecutive matrix, the highest-source coefficient is

$$
\det\bigl(Q^{\binom{c+i+j}2}\bigr)
=Q^{A_N(c)}\prod_{h=1}^{N-1}(Q^h-1)^{N-h},
$$

where
$A_N(c)=\sum_{i=0}^{N-1}[\binom{c+i}2+\binom i2+ci+i(N-1-i)]$.
It is monic over the integers. Any monic rational common factor
therefore has integer coefficients and survives reduction modulo
1000000007, which divides none of the parameter denominators.
At $c=1$, the modular gcd of this leading coefficient and the
constant-source coefficient is exactly $Q^{N(N-1)}$ for
$N=2,4,6,8,12,16$. Every matrix entry is divisible by
$Q^{i+j}$, so this is also the exact rational coefficient content
at those orders. In particular, there are no additional rational
cyclotomic factors in these finite dense pencils. This does not
bound content created after specializing $Q=3^8/2^{10}$, and it
does not assert the same formula at every order.

There is a sampling repair with an exact first test. Let
$\tau_j=(-1)^{\operatorname{popcount}(j)}$,
$\alpha=(1+r)/2$, $\beta=(1-r)/2$, and $a_u=rz_u^2$.
At $Q=1$, pairing consecutive complete deposits gives

$$
g_{2j}+g_{2j+1}
=\sum_{u=0}^1c_u\bigl(\alpha+rz_u+\beta\tau_j\bigr)a_u^j.
$$

For $L$ a power of two and $0\le j<L$, binary carries are absent
in $Li+j$, so $\tau_{Li+j}=\tau_i\tau_j$. Also

$$
\sum_{k<Li+j}\tau_k a^k
=\left(\prod_{h<\log_2 L}(1-a^{2^h})\right)
       \sum_{b<i}\tau_ba^{Lb}
 +\tau_i a^{Li}\sum_{v<j}\tau_v a^v.
$$

Thus the matrix with indices $2(Li+j)$ is a row-only term plus
four separated row-column terms, and has rank at most five at
$Q=1$. The same finite grid gives rank exactly five once $N\ge6$.
This restores a cyclotomic zero at one without a clean interval.

The repair extends to a larger, but still quantified, factor. If
$\zeta^{2L}$ has order $e$, split the sampled rows by $i\bmod e$.
For $j<L$, the partial block before index $2(Li+j)$ has the form

$$
h_{2(Li+j)}-h_{2Li}
=\sum_{u=0}^1 a_u^{Li}
  \{A_{u,\lambda_i}(j)+\tau_i B_{u,\lambda_i}(j)\},
\qquad \lambda_i=\zeta^{2Li}.
$$

Here $A$ and $B$ are finite sums over the within-block index, obtained
from $\tau_{Li+v}=\tau_i\tau_v$. The Gaussian normalization factors
as a nonzero row factor, a column factor, and $\lambda_i^{2j}$.
Within each residue class, $\lambda_i$ is fixed. Hence there are
again at most five separated terms, and total rank is at most $5e$.
The determinant divisibility argument of L3977 gives

$$
\prod_{e\ge1}\Phi_e(Q^{2L})^{\max(0,N-5e)}
$$

as a coefficientwise divisor. Its root sets for different $e$ are
disjoint. This formula is tested at source nodes zero and one for
$(N,L)=(6,8),(8,8),(12,16)$; the divisor degrees are respectively
16, 48 and 288. The proof, rather than two-node interpolation,
supplies the coefficientwise statement.

Its degree is $2L\sum_e\varphi(e)(N-5e)_+=O(LN^3)$. The full
Gaussian clearing degree of this sampled matrix is

$$
\sum_{i<N}\binom{2(L+1)i}2
=\frac{(L+1)^2N(N-1)(2N-1)}3
 -\frac{(L+1)N(N-1)}2.
$$

For the chosen $L\ge N$, this is of order $L^2N^3$. Thus the
proved composed divisor by itself saves a vanishing fraction of
that degree. Additional source precision or specialized primitive
content would still need a separate argument.

Its complete prices, with $L$ the least power of two at least $N$,
are nevertheless negative in the first tests:

| N | Row stride | Column stride | Exact precision | Norm logarithm | Gain per degree |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 4 | 2 | 403 | 414.809785 | -5.904892 |
| 4 | 8 | 2 | 9160 | 10375.737138 | -303.934284 |
| 6 | 16 | 2 | 99008 | 118830.219859 | -3303.703310 |

All original coefficients are retained; all their finite polynomial
coefficients are positive. The exact failure point is quantitative:
the restored rank does not yet give enough primitive height saving
after the larger sampled prefix. No universal price upper bound is
claimed. A useful continuation must obtain enough common content at
the original source or a smaller-span construction; rank at one alone
does not supply either.

The remaining whole-H1 gap is still occurrence or replacement on an
arbitrary tending-depth orbit, including shallow bursts. None of these
calibrated tapes is inferred from H1. The same positive integer must
evaluate every form in the final ceiling argument.
