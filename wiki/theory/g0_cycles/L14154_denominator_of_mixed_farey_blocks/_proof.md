---
name: theory/g0_cycles/L14154_denominator_of_mixed_farey_blocks/_proof
desc: |
  A single exchange gives a determinant supported on two and three.
  The common divisor of the word coordinates therefore divides both
  positive weight sums. Rotation preserves the reduced denominator.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/g0_cycles/L14154_denominator_of_mixed_farey_blocks/_proof

***

For [[theory/g0_cycles/L14154_denominator_of_mixed_farey_blocks/_index|L14154]]
use the concatenation, exchange and rotation identities of
`paper/parts/p05_non_reaching_orbits/cycles.tex`.

## The exchange

Write $V(v)=(D(v),N(v))$. Splitting the sum for $N$ at the join
and expanding $D$ gives `lem_cycles_concatenation`,
$$
 V(uv)=3^{k_v}V(u)+2^{\ell_u}V(v),\qquad
 \det(V(u),V(v))=N(uv)-N(vu).
$$
Interchange the names if necessary so $\ell_a k_b-k_a\ell_b=1$.
The order of the blocks in $w$ is unchanged.

Here is the floor comparison in `lem_cycles_christoffel_swap`.
Put $\ell=\ell_a+\ell_b$, $k=k_a+k_b$. For a prefix of length $t$
in $ab$ its count of ones is the floor of the linear interpolation
through $(0,0),(\ell_a,k_a),(\ell,k)$. Subtract this interpolation
from $tk/\ell$. The difference is $t/(\ell\ell_a)$ up to the join
and $(\ell-t)/(\ell\ell_b)$ thereafter. It lies in $[0,1/\ell]$.
This preserves both floors since $1/\ell$ is smaller than either
grid spacing $1/\ell_a,1/\ell_b$. For $ba$ the two differences
change sign and the lengths interchange. A floor drops only at the
interior join $t=\ell_b$, since each block has coprime length and
count. Thus $ba$ has one additional one in just this prefix. It
replaces $01$ in $ab$ by $10$ at positions $\ell_b-1,\ell_b$.
The moved one has $k_a$ later ones, so
$$
 W=\det(V(a),V(b))=2^{\ell_b-1}3^{k_a}.
$$

## Divisibility and return

As in `prop_cycles_positive_weights` (i) and (ii), give block $B_j$
weight $2^{\sum_{i<j}\ell_{B_i}}3^{\sum_{i>j}k_{B_i}}$.
Let $A,B$ be the sums of weights of copies of $a,b$ respectively.
Both are positive, and iterating concatenation gives
$V(w)=A V(a)+B V(b)$. Since $k_b\ge1$, $D(w)$ is odd and
nonzero modulo three. Thus $g=\gcd(D(w),N(w))$ is prime to $W$.
Taking determinants with $V(a)$ and $V(b)$ shows that $g$ divides
$BW$ and $-AW$, hence divides both $A$ and $B$.

The common sign gives
$$
 q(w)=|D(a)|A/g+|D(b)|B/g\ge |D(a)|+|D(b)|.
$$
The right side is even and at least two. The left side divides
$|D(w)|$, so it is odd and prime to three. It exceeds the right
side by at least one and is at least five.

For a left rotation $v=eu$ to $v'=ue$, with $e$ one bit,
concatenation gives `cycles_rotation` in `lem_cycles_cycle_equation`,
$$
 2N(v')=3^e N(v)+eD(v).
$$
Every rotation of $w$ has the same $D$, prime to six, so the gcd
and hence $q$ are unchanged. Following the branches of $v$ gives
$2^{\ell_v}T^{\ell_v}x=3^{k_v}x+N(v)$ by iteration. A return
therefore forces $D(v)x=N(v)$, impossible for integer $x$ since
$q(v)>1$. Negation preserves parity and conjugates the two maps,
giving the second exclusion.
