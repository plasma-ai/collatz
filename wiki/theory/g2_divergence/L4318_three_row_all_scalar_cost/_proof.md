---
name: theory/g2_divergence/L4318_three_row_all_scalar_cost/_proof
title: 'Exact raw cost over every scalar of a primitive direction: proof'
desc: |
  A rank-two preimage lattice gives an exact three-row representation cost, including arbitrarily large output scalars, by Gauss reduction and a finite convex search.
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# Exact raw cost over every scalar of a primitive direction: proof

***

No row is independently divided by its content. The coefficient basis
$(b,-a),(u,v)$ is unimodular and maps the first two rows to
$\lambda(1,-z)$ and $(A_0,E-zA_0)$. Adding $K$ therefore makes
the row image

$$
\mathbb Z\,d(1,-z)+\mathbb Z\,(A_0,E-zA_0).
$$

Under the unimodular change $(A,B)\mapsto(A,zA+B)$,
membership of $sf$ is equivalent to
$E\mid se$ and $d\mid sa_f-A_0se/E$. Equivalently $Ed$ divides
both $sde$ and $s(Ea_f-A_0e)$. Their gcd
$g=\gcd(de,Ea_f-A_0e)$ divides $Ed$: it divides both
$dEa_f$ and $dEe$, and $\gcd(a_f,e)=1$.
Consequently the least positive scalar is $s=Ed/g$.

Substitution proves that $P$ maps to $sf$ and $Q$ maps to zero.
The vector $Q$ is primitive because $\gcd(a,b)=1$ and
$\gcd(\lambda/d,\kappa/d)=1$. It generates the whole integral
kernel of this rank-two map. Any scalar mapping to an integer row is
a multiple of the least scalar, and subtracting its corresponding
multiple of $P$ leaves an integer multiple of $Q$. This proves the
complete preimage description, including negative scalars.

## Closing the unbounded scalar search

Gauss-reduce the lattice basis $P,Q$ in Euclidean norm, retaining the
unimodular coordinate tags $(m,n)$. Denote the reduced vectors by
$b_1,b_2$. Then

$$
\|b_1\|_2^2\le\|b_2\|_2^2,\qquad
2|\langle b_1,b_2\rangle|\le\|b_1\|_2^2.
$$

At least one reduced vector has nonzero $m$. Let $C$ be the smaller
$\ell^1$ norm of the reduced vectors having nonzero $m$; thus
$C\le\sqrt3\|b_2\|_2$. With Gram determinant $\Delta$,
a candidate $\ell b_1+j b_2$ of norm at most $C$ must satisfy

$$
j^2\Delta/\|b_1\|_2^2\le C^2,
\qquad
\Delta\ge\tfrac34\|b_1\|_2^2\|b_2\|_2^2.
$$

It follows that $|j|\le2$. At each of these five values,
$\sum_i|\ell b_{1i}+jb_{2i}|$ is convex and piecewise linear.
Its real breakpoints are $-jb_{2i}/b_{1i}$ where $b_{1i}\ne0$.
The integer minimizer lies at a floor or ceiling of a breakpoint, or
on an interval joining such points. Excluding $m=0$ excludes at most
one integer $\ell$, unless the entire line has $m=0$ and is discarded.
The immediate neighbors of the breakpoint integers then suffice as well.
The initial eligible basis vector guarantees a candidate. This is a
finite exact minimization of all nonzero output scalars.

## Why the output scalar matters

For the genuine bank with $z=704,d=1,(a,b,c)=(13,22,46)$, retain
the two failure rows and $K$ from the shared raw-bank asset. The primitive
direction

$$
f=(204853720644603,-101831257944640)
$$

has least image scalar $4779$. At that scalar alone the least raw cost
is $3914513517763$. Allowing every scalar gives cost $51$, with
weights $(38,4,9)$ and output scalar $778977=163\cdot4779$.
The finite evidence reconstructs the rows and executes the exact
minimization, with exhaustive small-domain comparisons on actual banks
and arbitrary integer row maps. These are author checks, not an independent
review of the infinite argument.

The theorem resolves representation cost for a specified direction.
It supplies no rule forcing useful directions on a moving Collatz history.
