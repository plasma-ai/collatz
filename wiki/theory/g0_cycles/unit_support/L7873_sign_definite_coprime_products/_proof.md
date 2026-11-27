---
name: theory/g0_cycles/unit_support/L7873_sign_definite_coprime_products/_proof
desc: |
  Author argument with exact hypotheses, controls and limits.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7873_sign_definite_coprime_products/_proof

***

## Reduction and a denominator lower bound

Write the actual rows as $m n_i+c=2^{a_i}n_{i+1}$, with
$A=\sum a_i$ on a cycle of length $k$. For a path of $L$ rows the
coprimality hypothesis includes all $L+1$ states. For $h_i\ge0$, not all
zero, put $\alpha=\sum a_i h_i$, $\beta=\sum h_i$, and
$\delta_j=h_{j-1}-h_j$. Indices are cyclic for a cycle; for a path set
$h_{-1}=h_L=0$. Pairwise coprimality and coprimality with $2m$ give the
reduced expression

\[
 P=2^\alpha\prod_{\delta_j>0}n_j^{\delta_j},\qquad
 Q=m^\beta\prod_{\delta_j<0}n_j^{-\delta_j}.
\]

If $h$ is not constant on a cycle, there is a negative jump with
$h_j\ge1$. On a path use the first positive coefficient. Thus
$Q\ge m^\beta n_j$. All the original ratios exceed one when $c=1$,
so $P/Q-1\ge1/(m n_j)$. When $c=-1$ all ratios lie in $(0,1)$,
so $1-P/Q\ge1/(m n_j)$. In both cases

\[
 |P-Q|\ge m^{\beta-1}.
\]

A unit gap forces $\beta=1$, hence a coordinate vector. This argument
does not apply to mixed-sign vectors. If all coefficients are nonpositive,
invert the ratio and apply the same argument.

## The constant-vector exception

For $h=(t,\ldots,t)$ with $t\ge1$, the reduced gap is
$|2^{tA}-m^{tk}|$. Factoring a difference of powers shows that a unit
gap forces $t=1$: the cofactor for $t\ge2$ exceeds one.

For $m=3$, $2^A=3^k+1$ has only $(A,k)=(2,1)$. Indeed an even $k$
gives $2^A\equiv2\pmod8$, forcing $A=1$ and a contradiction; odd $k$
gives $2^A\equiv4\pmod8$, forcing $A=2,k=1$. For $3^k=2^A+1$,
$A=1$ gives $k=1$, and $A=2$ gives none. For $A\ge3$, reduction
modulo eight makes $k$ even. The factors $3^{k/2}-1$ and
$3^{k/2}+1$ are powers of two differing by two, hence are $2,4$.
This gives $(A,k)=(3,2)$. Only $(2,1)$ has positive unit offset in
an ordinary positive cycle, and its state is one.

The negative unit cycle $(5,7)$ realizes the full-period exception
$8/9$. The positive multiplier-five cycles $(13,33,83)$ and
$(17,43,27)$ remain valid controls. Nothing here excludes mixed-sign
products from either control or from a positive ordinary source.

## Proper chords

For distinct coprime states, an accepted endpoint-gcd equation is
$m n_i+c\gcd(n_i,n_j)=2^e n_j$, hence $m n_i+c=2^e n_j$.
Oddness determines $e=v_2(m n_i+c)$ and then determines $n_j$
uniquely. Thus this is the original successor. Self-chords are outside
the distinct-state hypothesis; their endpoint gcd need not be one.
The argument consumes ordinary integer states and exact literal rows.
It is valid for both offset signs and cannot itself distinguish the target.
