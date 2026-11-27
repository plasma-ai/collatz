---
name: theory/models_computation/L5219_source_multirow_transport/_proof
title: "L5219: proof"
desc: "Exact multirow source transport."
tags: []
sources: []
created: "2026-10-27T18:11:15Z"
updated: 2026-10-27T18:11:46Z
---

# L5219: proof

***

Let indices be cyclic, and put $A_e=1+2e$. The source equations are

$$2n_{i+1}=A_{q_i}n_i+s q_i.$$

For $(Pv)_i=v_{i-1}$, pairing with the source vector gives

$$n^tPv=\sum_i n_{i+1}v_i
       =\tfrac12 n^tv+n^tQv+\tfrac{s}{2}q^tv,$$

and hence $n^tB=(n^t+s q^t)/2$. Because $s$ is odd and $q_i$ is the
actual parity of $n_i$, the actual parity of $y=n^tv+s c$ obeys
$e\equiv q^tv+c\pmod2$. Therefore

$$v'=(B+eI)v,\qquad c'=\frac{A_e c+e-q^tv}{2}$$

are integers. Direct substitution gives

$$n^tv'+s c'=\frac{A_e(n^tv+s c)+s e}{2}=T_s(y).$$

This is literal integer transport. Positivity, every desired upper bound,
and final return are separate conditions; the identity supplies none of
them. At $s=1$ every accepted positive label has its finite binary
expansion and unchanged unit injection.

## Coefficient monodromy

The only nonzero terms in the determinant of the cyclic diagonal-plus-shift
matrix $zI-B$ are the diagonal product and the complete cyclic shift.
Thus

$$\det(zI-B)=\prod_i(z+q_i)-1=z^r(z+1)^k-1.$$

Cayley--Hamilton gives $B^r(B+I)^k=I$. Since $r,k>0$, this identity gives
integer inverses for both $B$ and $B+I$; in particular both are unimodular.
They commute because they are polynomials in the same matrix. Every
binary branch word with $r$ zeros and $k$ ones therefore returns every
coefficient vector, irrespective of order.

The scalar is not commutative. Formal words $01$ and $10$, applied to the
same $(v,c)$ in time order, have equal final vectors, while
$c_{01}-c_{10}=1/4$. This also follows from
$T_{s,1}T_{s,0}(y)-T_{s,0}T_{s,1}(y)=s/4$ for the two affine branches.
These two formal words cannot both be literal words from the same
integer; the calculation does not accept incompatible parities.

For a word $u$, let $N_u$ be the unit-injection affine numerator and
$D_u=2^{|u|}-3^{\#1(u)}$. Even when its vector returns, label closure
still requires the entire equation

$$D_u(n^tv+s c)=sN_u.$$

There is also a literal capped nonclosure witness. At $s=13$ the source
through $131$ has period $24$, odd count $15$ and maximum $2786$.
The actual $24$-step path from $198$ to $211$ has word

    011110101111100011111000

and stays between $99$ and $1688$. Starting with an integer source
certificate for $198$, the vector returns, but $c$ increases by one.
The retained evidence reconstructs the seed, every literal update and
each cap. This refutes the inference from coefficient return, actual
integrality and complete height to output closure.

## Native controls

For an odd multiplier $m=1+2h$, replace $B$ by $P-hQ$. Then

$$v'=(B+h eI)v,\qquad
  c'=\frac{(1+2h e)c+e-q^tv}{2},\qquad
  \det(zI-B)=z^r(z+h)^k-1.$$

The same derivation works on the specified $3x-1$ cycles through $5,17$
and $5x+1$ cycles through $13,17$. Consequently the transport law alone
cannot force universal descent. No scaling of those controls, or of the
rational unit cycles through $19/5$ and $5/7$, is a unit integer output.
The exact tests cover all four native cycles and $1004$ binary source
patterns of lengths two through nine containing both symbols.
