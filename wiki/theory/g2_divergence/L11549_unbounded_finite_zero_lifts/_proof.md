---
name: theory/g2_divergence/L11549_unbounded_finite_zero_lifts/_proof
title: Unbounded finite zero-lift runs in three native alphabets — proof
desc: Complete author argument, with its ordinary-integer scope and remaining limitations.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-12-09T08:21:53Z
---

# Unbounded finite zero-lift runs in three native alphabets — proof

***

Consider two complete native words of equal length $b$ and equal odd
count, with shifted maps

$$
F_i(z)=\frac{Pz+c_i}{Q},\quad Q=2^b,\quad P>Q\text{ odd},
\quad c_i>0,\quad c_0\ne c_1.
$$

Put $d=P-Q$, $B=c_1-c_0$, and $v=v_2(B)$. Since $d$ is odd,
$Q$ is invertible modulo $d$. Take an even $N_0$ with
$Q^{N_0}\equiv1\pmod d$; for $d=1$ this condition is empty.
Write $t=v_2(P^{N_0}-1)\ge2$. Choose a positive $K$ with

$$
A=dK+c_0\equiv-B\pmod{2^{v+t}}.
$$

Such a $K$ exists since $d$ is odd. It gives $v_2(A)=v$ and
$-B/A\equiv1\pmod{2^t}$ in the odd-denominator rationals.

## Arbitrarily precise powers

If $g=1+2^t u$ with $u$ odd and $t\ge2$, factorization of $g^2-1$
and induction give

$$
v_2(g^{2^k}-1)=t+k.
$$

Suppose an exponent has achieved $g^e$ equal to a target
$1\pmod{2^t}$ through precision $2^{t+k}$. Adding $2^k$ to $e$
changes precisely the next undecided bit. This constructs an exponent
matching the target to every finite precision. An exponent can be
made positive and arbitrarily large by adding its finite modular order.

Apply this with $g=P^{N_0}$. For every $j$ there is a sufficiently
large positive $N$ divisible by $N_0$ such that

$$
AP^N+B\equiv0\pmod{Q^j}.
$$

This is a finite congruence, not a claim of an ordinary integer
exponent satisfying all precisions simultaneously.

## Freeze the complete original

Set

$$
Z_0=KQ^N+c_0\frac{Q^N-1}{d}
   =\frac{AQ^N-c_0}{d}>1.
$$

It is integral since $d\mid Q^N-1$. For $0\le i\le N$, its
type-zero endpoints are

$$
Z_i=\frac{AP^iQ^{N-i}-c_0}{d}.
$$

They are positive integers: $P\equiv Q\pmod d$ and
$A Q^N\equiv c_0\pmod d$. At the last cut,
$dZ_N+c_1=AP^N+B$ is divisible by $Q^j$. Thus the next $j$
blocks may all be type one. Their endpoints are positive integers
by the same conjugacy
$dF_1(z)+c_1=(P/Q)(dz+c_1)$.

Endpoint integrality supplies every internal native binary guard.
Indeed a prescribed word of length $b$ has exactly one admissible
residue modulo $2^b$, obtained by inverting its odd total multiplier;
equivalently this follows by backward induction through its branches.
(This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
Starting from $Z_0>1$, the literal positive shortcut branches remain
positive. There is no rational or refreshed ordinary source in this
construction.

Choose a fixed $a$ with $Q^a>K+c_0/d=A/d$. Then
$0<Z_0<Q^{N+a}$. The canonical original residue after $N+a$
blocks is exactly $Z_0$, and remains equal to it at all cuts through
$N+j$. Hence the appended canonical lift digits are zero for at least
$j-a$ consecutive blocks. Taking $j\ge H+a$ proves the result.

## Concrete alphabets

The displayed label order matters only for the constants.

| Alphabet | $P,Q$ | $c_0,c_1$ | $N_0$ | $t$ | $K$ | $A$ | $a$ |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| $110,101$ | $9,8$ | $4,6$ | 2 | 4 | 26 | 30 | 2 |
| $1101110,1110110$ | $243,128$ | $172,136$ | 88 | 5 | 40 | 4772 | 1 |
| $11110111000,11110110100$ | $2187,2048$ | $2224,2352$ | 276 | 4 | 1648 | 231296 | 1 |

For the middle alphabet the exact power lifting gives
$N=42685393999005208$ at $j=8$, and
$N=628946033276569399100952$ at $j=12$. These specify complete
ordinary integers by the formula for $Z_0$; their modular certificates
do not stand in for an unspecified endpoint. The evidence expands
the smaller cases, including $N=3608$ in the middle alphabet and
$N=276$ in the last, and follows their complete blocks.

The theorem refutes every uniform finite zero-run cutoff. It does
not refute a bound depending on the one original, an obstruction
under the complete global minimum, or exclusion of infinite ordinary
paths. It constructs finite native paths, so it excludes no signed
or quinary control cycle.
