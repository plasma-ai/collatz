---
name: theory/g1_tower/L3468_parity_cylinder_reciprocal_bound/_proof
desc: An elementary automaton estimate combined with actual integer parity cylinders gives subpolynomial anchor counting and reciprocal summability.
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L3468_parity_cylinder_reciprocal_bound/_proof

***

## Cylinders and the automaton

A parity word $w$ of length $\ell$ and $S$ odd letters has affine map

$$
 T_w(n)=\frac{3^Sn+C_w}{2^\ell}.
$$

Induction on its letters proves that the integers following exactly this
word form one residue class modulo $2^\ell$. Equivalently, the unique
solution of $3^Sn+C_w\equiv0\pmod{2^\ell}$ has the specified parity
prefix: at each step the next division by two fixes the next binary digit.
For an actual integer start the terminal value also lies in one class
modulo $3^S$, since $2^\ell T_w(n)\equiv C_w\pmod{3^S}$. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

Let $C_V(\ell)$ count prefixes starting with 1 in which each completed
one-run has length at least $V$; a final unfinished run is permitted.
Use states $E,1,\ldots,V$, the last saturated. The edges are
$E\to E,1$, $r\to r+1$ for $r<V$, and $V\to V,E$.
Choose $1<\lambda<2$ such that

$$
 (\lambda-1)^2\lambda^{V-1}\ge1.
$$

Weights $w_E=1$, $w_r=(\lambda-1)\lambda^{r-1}$ satisfy
$Aw\le\lambda w$ for the outgoing adjacency matrix $A$.
The smallest weight is $w_1$. The sum of terminal weights of all
length-$\ell$ paths starting in state 1 is at most
$\lambda^{\ell-1}w_1$, and at least $C_V(\ell)w_1$. Hence

$$
 C_V(\ell)\le\lambda^{\ell-1}.
$$

Every fixed $\lambda>1$ permits such a $V$.

## Distinct integer values

Fix $V$ and discard the finite initial set of anchors whose future may
contain a shorter run. For $X\ge1$ take $\ell=\lfloor\log_2X\rfloor+1$.
Distinct anchor values in $[1,X]$ have distinct length-$\ell$ words,
because $2^\ell>X$. Their words are counted by $C_V(\ell)$, so

$$
 N_{\rm anchor}(X)\le C_V'+X^{\log_2\lambda}.
$$

The exceptional constant depends on the fixed tail, not on $X$.
Choosing $\log_2\lambda<p$ and splitting heights into dyadic shells
proves summability of anchor inverse $p$-th powers for every $p>0$.
Inside an odd run beginning at $x$,
$T^r(x)=(3/2)^r(x+1)-1\ge(3/2)^rx$, so its mass is at most
$x^{-p}/(1-(2/3)^p)$. The even gap before the next anchor $z$ consists
of values $2z,4z,\ldots$, and contributes at most
$z^{-p}/(2^p-1)$. This proves summability over all times.

Suppose instead that a fixed word of length $m$ is absent from a tail
of a divergent positive integer orbit, without the all-deep hypothesis.
The number of eligible length-$\ell$ words is at most

$$
 (2^m-1)^{\lfloor\ell/m\rfloor}2^{\ell\bmod m}
 \le C_m r^\ell,\qquad r=(2^m-1)^{1/m}<2.
$$

The bound follows by considering disjoint $m$-letter blocks only.
Apply the same cylinder injection to all distinct orbit values, rather
than just anchors. Their counting exponent is $\log_2r<1$, so their
reciprocals sum. If any word occurs only finitely often, it is absent
from a tail; the contrapositive gives infinite recurrence of every word
in a nonsummable orbit. No frequency or equidistribution is asserted.

## Raw real source

Start at an odd value $x_0$, enumerate consecutive odd values $x_i$,
and let $e_i$ count intervening even letters before index $i$. Define

$$
 P_i=\frac{3^i}{2^{i+e_i}},\qquad
 \sigma_i=\frac13\sum_{h<i}2^{e_h}(2/3)^h.
$$

The finite affine recurrence gives $x_i=P_i(x_0+\sigma_i)$ and

$$
 1+\frac{\sigma_i}{x_0}
 =\prod_{h<i}\left(1+\frac1{3x_h}\right).
$$

For $0\le u\le1/3$, positive constant multiples of $u$ bound
$\log(1+u)$ above and below. Thus the real raw series converges exactly
when $\sum_h1/x_h$ converges. Even gaps have total reciprocal mass at
most that of their following odd anchors, so this is also equivalent
to whole-orbit reciprocal summability.

The argument counts distinct positive values of one orbit. Finite
positive realizers, repeated cycle values and rational or 2-adic starts
do not supply this premise. Parity-cylinder bijections also hold for
3x−1 and 5x+1; the result therefore cannot be read as excluding their
cycles or all rapid divergence. Its conclusion is summability, not
nonexistence.
