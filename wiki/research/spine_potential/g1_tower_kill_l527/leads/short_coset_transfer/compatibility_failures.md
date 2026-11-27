---
name: research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/compatibility_failures
desc: Exact failures of unit pivots, free-variable specializations, unrestricted real-tail bounds and bank-annihilator reformulations.
tags: []
sources: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/compatibility_failures

***

These failures concern specific links of the
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/positive_cosets|positive-coset route]]. They leave the paid dilation and
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/integral_images|actual integral-image route]] open. The finite algebra below
is replayed with L3449's evidence; the elementary identities have written
deductions here. All standing is author-recorded.

## Compatibility creates nonunit pivots

In the contact rows $D<n<L$, delete $q_1,\ldots,q_J$, divide
each row by its gcd, and make its highest-index coefficient positive.
Eliminate a repeated leading index by cross multiplication with the previous
pivot, then primitive-normalize again. This preserves the equation's integral
solution set. It does not preserve the integral row lattice.

For the affine tape $d_j=4j+5$, $g_j=1$, at
$(D,L,J)=(40,73,4)$, processing row 71 gives
$2q_{10}-q_7=0$. At $(80,145,8)$, row 114 gives pivot 15 on
$q_{47}$. For alternating bits $d_j=4j+5+(j\bmod2)$, row 120
has pivot three on $q_{41}$, with exact equation

$$
\begin{split}
 2q_0-6q_9-2q_{10}-4q_{11}-6q_{12}-2q_{13}-2q_{16}
 +4q_{19}+6q_{20}+2q_{21}-2q_{22}+2q_{24}-2q_{25}\\
 +5q_{27}+q_{28}+q_{29}+5q_{30}+q_{31}-4q_{32}-q_{33}-q_{34}
 -3q_{35}-q_{36}-2q_{37}-3q_{38}-q_{39}+3q_{40}+3q_{41}=0.
\end{split}
$$

Thus a persistent unit-pivot invariant is false even on the affine tape.
This is not a lower bound for all integral solutions.

A specific repair sets $q_0=1$, every remaining free coefficient to zero,
and solves the triangular system over $\mathbb Q$. Form the numerator,
evaluate both polynomials, clear their two evaluated denominators, and remove
their complete gcd. The primitive pairs have matching positive signs but the
following exact errors fail their norm test. The seeded tape uses successive
bits from Python's deterministic `Random(7).randrange(2)`.

| Tape | D | Odd denominator bits | Exact error | Bits of A+243B |
| --- | --- | --- | --- | --- |
| affine | 160 | 39 | 292 | 300 |
| alternating | 160 | 71 | 298 | 333 |
| seeded | 160 | 92 | 301 | 354 |
| affine | 320 | 160 | 596 | 675 |
| alternating | 320 | 241 | 599 | 756 |
| seeded | 320 | 281 | 592 | 796 |

At degree 320, extra evaluated cancellation gives only two, five and zero bits,
respectively, beyond the proved coefficient floor. Real positivity is already
present. Odd denominator payment defeats this particular specialization. Free
variables, paid coset reduction and other images remain available.

## Finite real certificates and factor division

A real-tail certificate must impose $L>D$ if it drops the numerator
tail. Without it, $\Phi=0$, $P=-3X$, $Q=2$, $L=D=1$
has formal contact and a zero series-tail bound, but $P(2/3)+Q(2/3)=0$.

There is a finite version requiring no real convergence. Set
$A_L=\sum_{n<L}c_nX^n$ and $R_L=QA_L-P$. For $L>D$,
$R_L$ has order at least $L$ and degree at most $L-1+\deg Q$.
If $B_L\geq|R_L(2/3)|$, then

$$
 |Q(2/3)|(c+A_L(2/3))>B_L
 \quad\Longrightarrow\quad P(2/3)+cQ(2/3)\ne0.
$$

Subtract $R_L$ from $Q(A_L+c)$ to prove this. A true infinite
tail bound gives the analogous infinite statement when it converges.

Common evaluation roots also need exact accounting. If integral
$Q=(3X-2)Q'$ has coefficient height at most $H$, top-down division
$q'_i=(q_{i+1}+2q'_{i+1})/3$ proves $\operatorname{height}(Q')\leq H$.
The primitive factor permits integral division when the rational root is common
to $P,Q$. Formal order stays $L$, but a weighted precision bound
can lose one bit per division: for $R=(3X-2)R'$,

$$
 r'_n=-\sum_{i\leq n}3^{n-i}r_i/2^{n-i+1},\qquad
 \min_n(n+v_2(r'_n))\geq\min_i(i+v_2(r_i))-1.
$$

The example $\Phi=X^5,P=0,Q=3X-2$ has coefficient precision six,
but its quotient has precision five. After $t$ divisions the degree
saving is $t\log_23$, exceeding the possible $t$-bit loss. The
usual height margin therefore improves by at least $t(\log_23-1)$;
the precision itself is not invariant.

## A generic real/dyadic balance is false

For $t\geq2$, let $L=2t+1$, $D=t$,
$\Phi=1+X^L$, and $P=Q=2^t+3^tX^t$. The pair is primitive,
has height $3^t$, and $Q(2/3)=2^{t+1}$. The error $QX^L$
has coefficient precision $L+t$, while the geometrically weighted
tail maximum $\mu^*=\sum_{j=0}^t(2/3)^j$ is less than three.
Thus a bound claiming the extra valuation is at most $\log_2\mu^*$
is false; the discrepancy grows linearly in $t$, not logarithmically.
This tests a generic inequality, not H1.

A restricted envelope calculation is valid. If globally
$c_n\leq2^{\sigma n+A}$, $|q_j|\leq2^{K+1+\lfloor\sigma j\rfloor}H_b$,
and $\sigma<\log_2(3/2)$, then
$|[X^n]Q\Phi|\leq(k+1)H_b2^{K+1+A+\sigma n}$ for $\deg Q=k$.
The sufficient real-tail bound has ratio $2^\sigma(2/3)<1$.
Combining it with the guaranteed weighted precision
$L+\lfloor\sigma L\rfloor$ cancels the two leading $\sigma L$
terms. This compares specified upper/lower bounds; it is not a necessity for
every actual remainder or extra cancellation.

Nonzero Hankel minors of the old jet bit sequence also do not prohibit all
Toeplitz degeneracy in the parameter series. On a pure-deep tape take
$Q=1$, $P=\Phi$ truncated at support $e_j$,
$D=e_j$, $L=e_{j+1}$. The coefficient column of this contact
window is zero and its gap grows. These windows have $L/D\to1$, so
they do not yield the desired norm gain.

## The bank-annihilator reformulation retains the same gap

Suppose $\Phi_2(x)=-c$, with positive integer $c$, and put
$\Omega=3(\Phi+c)/(3X-2)$. Prefix congruences make every coefficient
of $\Omega$ integral. If the real series converges and
$\kappa=c+\Phi_R(x)$, then

$$
 \omega_n=-\kappa(3/2)^{n+1}+R_n,\qquad
 R_n=\sum_{j\geq0}c_{n+1+j}x^j.
$$

For a degree-$D$, order-$L$ pair, the vanishing alternative
$P(x)+cQ(x)=0$ is equivalent to
$(Q\Omega)_n=0$ for $D\leq n<L$. In one direction divide
$3(P+cQ)$ by $3X-2$; in the other truncate $Q\Omega$ below
$D$ and multiply back, using contact through $L-1$.
These equations imply

$$
 (QR)_n=\kappa(3/2)^{n+1}Q(x),\qquad D\leq n<L,
$$

not zero equations for $QR$. Taking consecutive differences recovers the
old Toeplitz equations plus the bank equation. Every common-factor pair
$(3X-2)V(D-1,L)$ is already an annihilator. One must first remove these
evaluation-zero pairs. No new restriction on a nonzero short bank-annihilator
follows solely from this reformulation or from qualitative real-tail swings.
