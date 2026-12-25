---
name: theory/models_computation/tao_power_rate/L15086_testing_the_signed_shift/_proof
desc: |
  Use all forced doublings modulo nine. Evaluate the
  conditional means of the shift on two cylinders of
  depth eight by exact integer recurrences.
tags: []
sources: []
created: 2026-12-25T03:00:54Z
updated: 2026-12-25T03:00:54Z
---

# theory/models_computation/tao_power_rate/L15086_testing_the_signed_shift/_proof

***

For [[theory/models_computation/tao_power_rate/L15086_testing_the_signed_shift/_index|L15086]]
## Doubling

In inverse order the pruned tree from a root $y$ must
double at the first step if $y\equiv1\bmod3$ or
$y\equiv5\bmod9$. In the latter case the odd inverse
lands at a multiple of three. Deleting the doubling
preserves the count. Compare shortcut means in L15076
to get $h(2y)=h(y)+1/4$. The chains
$7,5,1,2$ and $4,8$ cover the six unit classes modulo
nine. Each arrow doubles bijectively and preserves
unit Haar measure. At most one member per chain lies
in $(-1/8,1/8)$ and the long chain has ends differing
by $3/4$. Integrating gives both measure estimates.

## Weighted cylinder averages

At $a\bmod3^n$ write $U_n(a),V_n(a)$ for the integrals
of $F_0,pqF_1$ over the class under additive Haar
probability. On units $pqF_1=hF_0$. Both functions
vanish elsewhere. The rows start from $U_0=1,V_0=0$. For an
integer class modulo $3^n$ let $U',V'$ denote the
preceding row at $(2a-1)/3$ if integral, and zero
otherwise. The first bit and differentiation of its
probabilities give
$$
 4U_n(a)=3U_n(2a)+U',\qquad
 4V_n(a)=3V_n(2a)+V'+3(U'-U_n(2a))/4 .
$$
Indeed $V$ is $pq$ times the parameter derivative of
the cylinder mass by L15076. The functions vanish on
nonunits at positive precision. For $4z(a)=3z(2a)+w(a)$
let $d=2\cdot3^{n-1}$. Iteration gives
$$
 (4^d-3^d)z(a)=\sum_{i=0}^{d-1}4^{d-1-i}3^i w(2^ia).
$$
For $n=1,\ldots,8$ solve first for $U_n$, then $V_n$.
With $D_n=\prod_{s=1}^n(4^{2\cdot3^{s-1}}-3^{2\cdot3^{s-1}})$
the scaled rows $D_nU_n,4D_n^2V_n$ are integral by the
successive formulas. They give
$$
 1000 V_8(1564)<-919 U_8(1564),\qquad
 1000 V_8(3077)>1008 U_8(3077).
$$
By continuity, strict inequalities for the averages give
strict inequalities on open sets meeting the integers.

## First visits

At root $1$ the inverse bits $01$ return to $1$ and
$00$ reach $4$. Their limiting probabilities are $9/16$
and $7/16$ by L15076 and the equal mass of the returning
subtree with the factor $q^2$. Splitting the count at
this depth gives
$h(1)=(9/16)(1+h(1))+(7/16)h(4)-2p$, hence $h(1)-h(4)=1/7$.
A first visit of length at least two uses $00$. Apply
L15085 to the last bit from root four at depth $H-2$
with count $j$. Its leading terms are
$j/(H-2)-h(4)/(H-2)$. Replacing $j/H$ by $p$ in the
correction costs $O(H^{-3/2}\ln H)$ and gives the claim.
