---
name: theory/g1_tower/L3662_residue_escape_height/_proof
desc: Odd-prime residue escape converts dyadic lower values into a conditional integer-height contradiction.
  Proof and scope.
tags: []
sources: []
created: 2026-10-27T12:29:05Z
updated: 2026-10-27T12:29:05Z
---

# theory/g1_tower/L3662_residue_escape_height/_proof

***

Let $v_2(0)=+\infty$, and use the coefficient norm
$\|Q\|_1=\sum_j|[x^j]Q|$. Integer combinations preserve the lower
bound $K$. If $M\equiv r\pmod p$ and $Q(r)\ne0$, then $Q(M)\ne0$.
Under the additional equality $M=\rho$ in $\mathbb Z_2$, its nonzero
ordinary integer value therefore satisfies

$$2^K\le |Q(M)|\le\max(1,|M|)^n\|Q\|_1. \tag{1}$$

This is conditional integer nonvanishing. It makes no assertion that an
arbitrary nonzero auxiliary has nonzero value at the dyadic bank.

For the second assertion choose at most $p$ of the given polynomials,
one covering each residue. If $d$ polynomials are selected, evaluation
at each residue defines a nonzero linear functional on $\mathbb F_p^d$.
The union of its at most $p$ proper kernels has fewer than $p^d$ elements:
for $p$ distinct hyperplanes the crude sum $p\,p^{d-1}=p^d$ counts their
common zero repeatedly; fewer hyperplanes give a strictly smaller bound.
The case $d=1$ has only the proper subspace $\{0\}$. Hence a coefficient
vector escapes all kernels. Lift each coordinate to
$[-(p-1)/2,(p-1)/2]$. The resulting integer combination has norm at most
$d(p-1)B/2\le p(p-1)B/2$ and still satisfies (1).

If the content is $C>0$, escape implies $p\nmid C$. The primitive
polynomial $Q^*=Q/C$ escapes the same residues, has lower value
$K-v_2(C)$ and norm $\|Q\|_1/C$. Its lower value-minus-height margin
increases by $\log_2(C/2^{v_2(C)})\ge0$. All content, including its odd
part, has been paid.

For the proportional-gap application a cofinal sequence for each residue
class with $(K-\log_2\|Q\|_1)/\max(1,\deg Q)\to+\infty$ excludes a fixed
positive integer $M=\rho$. Different sequences may cover different classes:
only the class of that same $M$ is used. For affine forms, two independent
forms of unbounded certified margin are another sufficient nonvanishing
certificate, since they cannot both vanish at a fixed $M$.

## Why volume alone does not supply escape

The lattice $\Lambda=\{P\in\mathbb Z[x]_{\le n}:P(1)\equiv0\pmod{2^K}\}$
has determinant $2^K$ and full image modulo every odd prime, since it
contains $2^K\mathbb Z[x]_{\le n}$. Nevertheless every member with norm
strictly less than $2^K$ has $P(1)=0$ as an ordinary integer. Such a member
cannot escape the residue $1$. Thus the theorem does not supply a short
escaping vector from volume and reduction rank alone.

The actual $3x-1$ and $5x+1$ constant-depth control banks are $M=1$.
Every auxiliary that vanishes at those banks also vanishes at their
residue $1$, as the direct control checks confirm. The contradiction uses
one ordinary integer bank, never a real theta value or variable finite
realizers.
