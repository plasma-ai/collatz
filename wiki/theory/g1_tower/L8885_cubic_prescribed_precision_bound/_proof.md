---
name: theory/g1_tower/L8885_cubic_prescribed_precision_bound/_proof
title: "Proof: Cubic precision bound for prescribed images"
desc: "A cubic algebraic dyadic value gives a degree-independent resultant ceiling and a sharp degree-two precision exponent."
tags: []
sources: []
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:39:35Z
---

# Proof: Cubic precision bound for prescribed images

***

The only possible rational roots of the monic $m$ are $1$ and $-1$,
and neither is a root. Thus $m$ is irreducible. Modulo two,
$m=(z+1)(z^2+z+1)$ and the root $1$ is simple. Successive lifting of its
next bit gives exactly one root $\eta\in\mathbb Z_2$. All roots in an
algebraic closure of $\mathbb Q_2$ are integral, since $m$ is monic.

For $m\nmid V$, the resultant $R=\operatorname{Res}(m,V)$ is a nonzero
integer by irreducibility. Its product over dyadic conjugates has one
factor with valuation at least $\nu$ and all other factors integral.
Therefore $2^\nu\mid R$.

Every complex root $z$ of $m$ has $|z|<2$: if $r=|z|\ge2$, then
$|z^3+2z|\ge r^3-2r\ge4$, contradicting $z^3+2z=1$. Evaluating the
original polynomial at all three roots gives $|R|\le W_3(V)^3$.
If $V\equiv z+1\pmod2$, the monic cubic $m$ cannot divide $V$,
since its reduction would divide the polynomial $z+1$. Nonzero degree
at most two also suffices.

For sharpness, map the $(H+1)^3$ triples in $\{0,\ldots,H\}^3$ to
$u+v\eta+w\eta^2$ modulo $2^\nu$. Two collide if $(H+1)^3>2^\nu$.
Their difference is a nonzero polynomial of degree at most two, with
coefficient height at most $H$ and $W_3\le13H$. It cannot vanish at
$\eta$ because its minimal polynomial has degree three. This proves the
claimed exponent without any asymptotic inference from lattice tests.

For the digits, start with state $\eta$; choose its parity $c_0$, replace
the state by $3(\text{state}-c_0)/2$, and repeat in $\mathbb Z_2$.
After $n$ steps the remainder is $(2/3)^n$ times an integral state, so
it tends to zero dyadically. The first digit is one. Positivity of the
real digit sum supplies no value identification or H1 premise.

## Verification record

Author-recorded proof. Finite author checks supplement the derivation;
no independent verification or external value theorem is asserted.
