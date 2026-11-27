---
name: theory/models_computation/L13109_source_bounded_polynomial_comparisons/_proof
desc: "Full author proof retaining original sources, native guards and the stated scope."
tags: []
sources: []
created: 2026-10-30T11:04:53Z
updated: 2026-10-30T11:04:53Z
---

# theory/models_computation/L13109_source_bounded_polynomial_comparisons/_proof

***

Write r=9/8. A positive native path from A has

$$r^tA\le a_t\le r^t(A+1)-1.$$

The partial native map is strictly increasing. For two ordered native paths
with initial difference D, their difference after t steps is at least
$r^t(D-1)+1$. If D=1, their residues must be 7 and 0 modulo 8;
their difference remains one, and $8^t$ divides the upper initial value.
Every positive source with one native step is at least seven.

## Two shifts

Suppose $g_s=A+a_j$. Growth and $A\le G-1$ give
$g_s<(1+r^j)G$, hence $r^s<1+r^j$.
If $s\le j$, put $k=j-s$, $B=a_k$, $D=G-B$.
The difference after s steps is A, so $D\ge1$. The adjacent case
would force A=1, impossible. Hence

$$r^s(D-1)+1\le A,\qquad r^kA\le G-D.$$

Multiplication gives $r^j\le(A-1)(G-D)/(A(D-1))<G$.
If $s>j$, compare a with the input path from $s-j$.
Its initial difference is at least two, and its difference after j
steps is A. Thus $r^j<A<G$.

## Signed three shifts

Suppose $g_s=A-a_j+a_{2j}$. Then

$$g_s\le r^{2j}(A+1)-1-(r^j-1)A<r^{2j}G,$$

so $s<2j$. Set $k=2j-s$, $B=a_k$, $D=B-G$.
The difference at time s is $a_j-A>0$, so $D\ge1$.
If D=1, then $a_j-A=1$, and strict positive integer growth forces j=1.
The stated bound holds in that case. Otherwise

$$r^s(D-1)+1\le a_j-A<r^j(A+1),\qquad r^kA\le G+D.$$

Thus $r^j<((A+1)/A)(G+D)/(D-1)\le2(G+2)$.

## Affine three shifts

Suppose $g_s=A+a_j+a_{2j}+1$, and put $x=r^j$.
If $s\le2j$, compare G with $B=a_{2j-s}$. Their final difference
is $A+a_j+1$, so their initial difference $D=G-B$ is at least two.
Consequently

$$r^s(D-1)+1\le A+a_j+1\le A+x(A+1),\qquad
r^{2j-s}A\le G-D.$$

It follows that $x^2<(1+x(1+1/A))(G-D)/(D-1)<3xG$.
If $s>2j$, compare a with the input from $s-2j$; their initial
difference is at least two and their final difference is $A+a_j+1$.
This gives $x^2<A+x(A+1)<2xG$. Finally
$g_s\le(1+x+x^2)(A+1)-2\le G(1+x+x^2)-2$, proving the bound on s.

## Full guarded constructions

For the signed construction, the only triples making
$\eta_t-\eta_{t+j}+\eta_{t+2j}$ nonbinary are 010 and 101.
For the affine construction, the only triples making
$\eta_t+\eta_{t+j}+\eta_{t+2j}-1$ nonbinary are 000 and 111.
Linearity of $8a_{t+1}-9a_t=\eta_t$ proves both state identities,
including the constant one in the affine case.

Write $a_t=r^tA+T_t$, with $0\le T_t\le r^t-1$.
For the signed sum, $B=T_{2j}-T_j=(r^j-1)T_j+T_j(\text{shifted digits})$
lies in $[0,1-r^j+r^{2j}-1]$. Thus the carry is in $[-(v-u),0]$.
For the affine sum, $B=T_j+T_{2j}+1$ lies in
$[1,r^j+r^{2j}-1]$, giving $c\in[-(v-2u),-u]$.
In either case v is odd. The digit window of length 2j and its allowed
overlaps are retained, rather than replaced by the enclosing carry interval.
If $a_0=(ug_0+c_0)/v$ is an integer, the native recurrence gives each
$a_t$ a power-of-two denominator, while its carry expression has denominator
dividing the odd v. Therefore every $a_t$ is integral; positivity follows
from the native recurrence. This proves the finite and infinite guard claims.

At j=1 the signed carries are $0,-1,-8,-9$, with complete edges
$(c,e,\eta,c')$ equal to

$$ (0,0,0,0),\ (0,1,0,-8),\ (-8,0,0,-9),\
(-9,1,1,-9),\ (-9,0,1,-1),\ (-1,1,1,0). $$

Their initial G residues modulo 73 are respectively $0,8,64,72$.
The affine carries are $-64,-72,-81,-89$, with edges

$$ (-64,0,0,-72),\ (-72,0,0,-81),\ (-72,1,0,-89),\
(-81,0,1,-64),\ (-81,1,1,-72),\ (-89,1,1,-81). $$

Their initial G residues modulo 217 are $1,191,25,215$.
Every edge satisfies $8c'=9c+v\eta-ue$. Both graphs branch and admit
aperiodic words; neither is a periodicity certificate. Their entire input
language, initial residue and positive price against the original G remain
conditions of application.
