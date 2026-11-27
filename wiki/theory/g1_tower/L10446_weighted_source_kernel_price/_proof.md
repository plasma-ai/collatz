---
name: theory/g1_tower/L10446_weighted_source_kernel_price/_proof
title: Weighted kernel price and the exact escape condition
desc: Complete row division gives small integer coefficients, while a separate nonvanishing input is needed to consume one ordinary integer source.
created: 2026-10-28T18:08:00Z
updated: 2026-10-28T18:08:00Z
---

# Weighted kernel price and the exact escape condition

Put $\alpha=\log_2 3$. All unmarked logarithms are base two. The profile
assumption implies a uniform $o(n)$ error over all nonzero $c_k$ with
$k\leq2n$: a fixed finite initial segment contributes only $O(1)$, and
the remaining errors are at most $2\epsilon n$ for each fixed
$\epsilon>0$ and all sufficiently large $n$.

## Integer price vectors

The cancellation equations have $n+1$ integer unknowns $r_j$ and at most
$m=\lfloor\rho n\rfloor$ rows. Their entries are

$$
B_{kj}=2^{\lfloor\beta j\rfloor}c_{k-j},
\qquad n+1\leq k\leq n+m,\quad 0\leq j\leq n.
$$

Each nonzero entry in a given row has both logarithmic magnitude and binary
valuation $\beta k+o(n)$, uniformly. Divide every nonzero row by its full
integer gcd, and discard zero rows. The resulting integer matrix has all
entries bounded by $C_n=2^{o(n)}$. The powers of two in the gcd already
give this bound; dividing any further odd factors can only reduce size.

For completeness, a matrix with $v=n+1$ columns, at most $m$ rows and
entries of absolute value at most $C$ has a nonzero integer null vector
of norm at most $R$, provided

$$
(R+1)^v>(2vCR+1)^m.
$$

Indeed, two distinct points of $\{0,\ldots,R\}^v$ then have the same
image. Since $m/v$ stays below one, one can choose
$\log R=O_\rho(\log(v(C+1)))$. With $C=C_n$ this is $o(n)$.
This argument neither prescribes $r_0$ nor ensures that the evaluated pair
is nonzero.

## Height and contact

For any such short vector, set $q_j=2^{\lfloor\beta j\rfloor}r_j$,
$Q=\sum q_jz^j$ and $P=[QF]_{\leq n}$. Uniformly for $j,k\leq n$,

$$
|q_j|\leq2^{\beta j+o(n)},\qquad
|p_k|\leq2^{\beta k+o(n)}.
$$

The second estimate follows by summing at most $n+1$ convolution terms.
Consequently the integer evaluations

$$
a=\sum_{j=0}^np_j2^j3^{n-j},\qquad
b=3^d\sum_{j=0}^nq_j2^j3^{n-j}
$$

satisfy, when nonzero as a pair,

$$
\log(|a|+|b|)\leq\max(\alpha,1+\beta)n+o(n).       \tag{1}
$$

For the infinite tail put $N=n+m+1$. There is an $\epsilon_n\to0$
such that for every nonzero coefficient with $\ell\geq m+1$,
$v_2(c_\ell)\geq(\beta-\epsilon_n)\ell$.
For $k\geq N$, $j\leq n$ implies $k-j\geq m+1$, so every nonzero
convolution term has valuation at least

$$
\lfloor\beta j\rfloor+(\beta-\epsilon_n)(k-j)
\geq(\beta-\epsilon_n)k-1.
$$

Thus $QF-P$, whose coefficients through degree $N-1$ vanish, converges
at $q=2/3$ in $\mathbb Q_2$ and has valuation at least
$(1+\beta-\epsilon_n)N-1$. If $F(q)=-3^dM$, then
$a+bM=-3^n(QF-P)(q)$, giving

$$
v_2(a+bM)\geq(1+\beta)(n+m+1)-o(n).               \tag{2}
$$

No real convergence of $F(q)$ was used. In particular the theorem does
not require $\beta<\alpha-1$.

## Exactly what consumes the ordinary integer

The difference between (2) and (1) has coefficient

$$
\eta_\beta=(1+\beta)(1+\rho)-\max(\alpha,1+\beta)>0
$$

if $\rho>\alpha-1$. If the one fixed $M\geq1$ gives a nonzero
$a+bM$, ordinary integer size implies

$$
2^{v_2(a+bM)}\leq|a+bM|\leq (|a|+|b|)M.
$$

This contradicts a linearly growing margin. It follows that, under any
integer realizer, every sequence of short vectors must eventually give
either the zero pair or a pair proportional to $(-M,1)$. This alternative
is not excluded by the price proof.

Let $g=\gcd(a,b)>0$. Removing it changes contact minus logarithmic height
by exactly $\log(g/2^{v_2(g)})\geq0$ whenever the linear form is nonzero.
All odd content therefore helps the margin; no factor may be omitted from
the primitive calculation. It does not remove an exact root.

For a primitive pair $(A,B)$, $|B|>1$ excludes every integer root,
and $B=0$, $A\ne0$ does also. A sufficient ternary test is
$v_3(a)<v_3(b)$, interpreting $v_3(0)=\infty$. In particular,
$p_n\not\equiv0\pmod3$ makes $a$ a ternary unit, whereas $3^d\mid b$.
Two evaluated pairs with nonzero determinant are another sufficient
alternative: if both have contact-minus-height exceeding $\log M$,
both forms would have to vanish at $M$, which their determinant forbids.
Neither sufficient condition is supplied at cofinally many orders here.

## Controls

For $F=1/(1-2z)$, corresponding to the native cycle $1,2$, take $d=1$
and $M=1$. The profile has $\beta=1$. If $m\geq1$, the formal kernel
condition forces $Q=(1-2z)R$, $P=R$, $\deg R\leq n-1$:
multiply $QF-P=O(z^{n+m+1})$ by $1-2z$, and compare degrees at most
$n+1$. Every nonzero primitive evaluated pair has direction $(1,-1)$.
In particular $p_n=0$ and escape fails.

For the negative-three cycle $5,7,10$, the source sign is positive:
$F=1/(1-2z^2)$, $F(2/3)=9$, $d=2$, $M=1$, and the form is $a-bM$.
For $m\geq2$ the same argument gives $Q=(1-2z^2)R$, $P=R$ and
direction $(1,1)$. Again the legitimate integer root survives.

For an odd multiplier $p$, the conditional price coefficient becomes
$(1+\beta)(1+\rho)-\max(\log_2p,1+\beta)$.
For $p=5$, $\beta=0$ it is negative for all $\rho<1$. For some positive
$\beta$ it is positive; the price calculation alone supplies no exclusion
for either multiplier. Any escape theorem needs its own native controls.
