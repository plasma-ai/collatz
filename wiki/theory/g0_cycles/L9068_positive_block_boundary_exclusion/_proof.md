---
name: theory/g0_cycles/L9068_positive_block_boundary_exclusion/_proof
desc: "A finite integer boundary cap excludes every mixture of two specified positive blocks."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9068_positive_block_boundary_exclusion/_proof

***

For w=(e_0,...,e_(K-1)), write s_i=sum_(j<i)e_j and
N(w)=sum_(i=0)^(K-1) 3^(K-1-i)2^s_i. Then
N(UV)=3^K(V)N(U)+2^A(U)N(V), and
2^e_0 N(rotation(w))=3N(w)+D(w).
Thus the full gcd with D is unchanged by rotation. For the empty word,
K=A=N=D=0. Every nonempty positive-exponent word has odd numerator and
conductor prime to six. At a closed rational point the successive odd
states have exactly the prescribed valuations.
Both blocks have K=34,A=54 and positive conductor. Their affine
maps have slope3^34/2^54 strictly between0 and1, with fixed points

    x_U=14822636283420077/267443361963083,
    x_V=15256448051454893/267443361963083.

In a closed boundary orbit every boundary lies between the least
and greatest block fixed points. For example, a greatest boundary
above both fixed points has a predecessor whose contraction image
cannot attain that maximum; the least boundary argument is symmetric.
Thus each ordinary boundary is a positive odd integer at most57.

Direct shortcut iteration of all29 odd integers1..57 reaches1;
the longest path uses41 odd steps. util/prefix_exclusions.py
regenerates and checks these finite stopping paths. A point on a
nontrivial ordinary cycle cannot reach1, proving the assertion.
This uses an integer boundary of the same closed source. Finite
open paths alone are not asserted to create or exclude other cycles.
The literal maps and stopping paths use positive unit three;
native signed and multiplier-five cycles are not subjected to these
unrelated fixed-point or stopping conclusions.
