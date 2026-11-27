---
name: theory/g0_cycles/L2722_full_u_physical_pair_obstruction/_proof
desc: "Exact full-U physical-pair obstruction, its interval consequence, and strict weighted and positive-sum repairs."
tags: []
sources: []
created: 2026-10-28T15:35:00Z
updated: 2026-10-28T15:35:00Z
---

# theory/g0_cycles/L2722_full_u_physical_pair_obstruction/_proof

***

All statements here have author standing. The only finite input is
[the full exponent word](evidence/assets/word.json). Indices are zero based.
For a positive word $w$ of length $n$ define

$$
\rho(w)=\sum_{j=0}^{n-1}3^{n-1-j}2^{w_0+\cdots+w_{j-1}}.
$$

Let $n=612$, $s=970$, $t=n/2$, $a=s/2$, $D=2^a-3^t$, and
$M=2^a+3^t$. Directly evaluating this sum at every rotation gives positive
rational points $x_i=\rho(\sigma^i w)/(DM)$ satisfying
$2^{w_i}x_{i+1}=3x_i+1$. Their numerators and denominators are odd, so the
displayed exponents are the literal rational odd-step exponents.

The checker reconstructs the half heights and normalized quantities

$$
h_i=\sum_{j=0}^{t-1}w_{i+j}-a,\quad
\ell_i=\max(-h_i,0),\quad r_i=\max(h_i,0),
$$

$$
P_i=2^{\ell_i}x_i,\quad Q_i=2^{r_i}x_{i+t},\quad
U_i=P_i-Q_i,\quad S_i=P_i+Q_i.
$$

It verifies primitivity, distinct physical phases, the positive slope band,
the strict minimum bounds in the statement, and the entire U path. In
particular $U_0=-25$, $\max_i|U_i|=1485$, and every physical and S point
has reduced denominator $D>1$. Thus the M-conductor is satisfied at every
phase and the ordinary D-conductor is absent.

The folded clock is
$\alpha_i=w_i+\ell_i-\ell_{i+1}$, of period $t$ and total $a$. For
$c_i=3^{t-1-i}2^{\alpha_0+\cdots+\alpha_{i-1}}$ and
$N(q)=\sum_{i<t}c_i2^{q_i}$, both same-source equations are checked:

$$
N(\ell)+N(r)=D S_0,\qquad N(r)-N(\ell)=M U_0.
$$

These identities do not assert separate periodic legality of the two
physical half tracks: $\ell_{i+t}=r_i$ and $r_{i+t}=\ell_i$.

## Complete physical norms and the envelope consequence

For nonzero rational $z$, let $\operatorname{core}(k)$ remove every
factor of 2 and 3 from $|k|$. Then

$$
H_6(z)=\frac{\operatorname{core}(\operatorname{num}z)}
{\operatorname{core}(\operatorname{den}z)}.
$$

Every nonzero element of $\mathbb Z[1/6]$ has norm at least one. This is
where an ordinary source would be used in an exclusion argument.

The checker examines all $612\cdot611/2$ distinct physical pairs and
finds a minimum of exactly one. It is attained at $(14,320)$, where
$x_{14}-x_{320}=-4$. Every nonzero difference of the first 306 S points
has norm greater than three. Since S is 306-periodic, this covers all
nonzero S differences in the full presentation.

At the actual minimum root 467 write every phase literally as
$x_i=\lambda_i m+\beta_i$, where $m=x_{467}$. The checked interval
$[3,U_{467}]$ contains this $m$ and uses the scalar product bound, every
minimum-phase inequality, and

$$
C=\sum_i\min(1,\lambda_i^{-1}),\qquad
m<\frac{C(2^s+3^n)}{6(2^s-3^n)}.
$$

For completeness, if $R=2^s/3^n>1$, the positive orbit product gives
$\log R=\sum_i\log(1+1/(3x_i))<C/(3m)$, while
$\log R>2(R-1)/(R+1)$. The scalar bound is the first positive integer
$B$ for which $(3B+1)^n<2^sB^n$. Both apply to this rational word.
Descriptively, $m$ is about $7656.3720$ and $U_{467}$ about $7664.2067$;
the check uses exact fractions.

If $2^d3^p$ divides the numerator of $x_i-x_j$ in the localization
away from 2 and 3, then

$$
\frac{|x_i-x_j|}{2^d3^p}\ge H_6(x_i-x_j)\ge1.
$$

This includes the usual two-sided common-word divisor: $d$ is the total
of common forward exponents plus the smaller first differing exponent,
and $p$ is the number of common preceding letters. Oddness at the
first differing successor gives the forward 2-part; backward transport
gives the 3-part.

Any correct envelope over a root interval containing $m$ is at least its
value at $m$. Hence no physical pair has an envelope below one at root
467, and the max-root min-pair bound cannot be below one. Moreover, with
$A=\lambda_i-\lambda_j$ and $B=\beta_i-\beta_j$, the coefficient bound
$(U_{467}|A|+|B|)/(2^d3^p)$ bounds the endpoint envelope from above.
It cannot repair this failure. Subdivision into intervals and selecting
different physical pairs cannot cover the actual $m$ either. This conclusion
does not require enumerating the other roots.

## Repairs that do fire

Exact evaluation gives

$$
0<H_6(x_{315}-4x_{520})<\tfrac12,
\qquad
0<H_6(x_{23}+x_{461})<\tfrac13.
$$

At the first pair $\ell_{315}=5$ and $\ell_{520}=7$, so its norm is also
$H_6(P_{315}-P_{520})$. It is about $0.4896692$. The positive-pair norm
is about $0.3297336$. Multiplication by 2 preserves the norm, giving the
positive (2,1,1) expression $2x_{23}+x_{461}+x_{461}$ as well.
Also $0<H_6(S_{56}-32S_{162})<3/4$.

Thus this example does not defeat weighted physical or S pairs, P
differences, or the indicated positive sums. It refutes a proposed supplier
from full U to strict physical-difference or unweighted S-difference cuts.
It does not refute the conjunction with ordinary S, the least ordinary
source implication, or a uniform supplier from that complete conjunction.

## Controls and integrality

The norm necessity preserves every actual integer orbit, independently of
sign. The evidence replays the positive $3x-1$ cycles through 5 and 17 and
the $5x+1$ cycles through 13 and 17, using the primes 2 and 5 for the latter.
Their tested nonzero integer expressions all have norm at least one.
These controls do not have the full primitive even-even antecedent here;
that absence supplies no sign or multiplier separation theorem.

Both conductor identities refer to the same rational cycle, not to a
collection of unrelated words or a 2-adic orbit. Ordinary S is expressly
missing, and leastness is not used in the finite counterexample.
