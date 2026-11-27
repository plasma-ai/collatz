---
name: theory/models_computation/L9554_flat_word_cover_cost/_proof
desc: "Explicit native inverse blocks force exponentially many fixed-word cylinders for the full escaping forest."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# theory/models_computation/L9554_flat_word_cover_cost/_proof

***

Apply inverse letters from left to right. The native blocks are:

$$U(v)=\frac{8v-7}{9},\quad v\equiv2\pmod9;\qquad
V(v)=\frac{8v-10}{9},\quad v\equiv8\pmod9.$$

For a word of $j$ blocks, the final affine map has numerator coefficient
$8^j$ and denominator $9^j$. All intermediate guards are equivalent to
one root class modulo $9^j$. Distinct block words give distinct classes:
their first different blocks demand the disjoint classes $2,8$ modulo
nine after a common prefix; cancellation of the invertible numerator
recovers distinct original-root classes. The affine constants are also
distinct, since equality would give the same guarded root class.

Impose an odd root, giving one class modulo $2\cdot9^j$. The interval
$[2Y_j/3,3Y_j/4)$ has length $Y_j/12\ge2\cdot9^j$, so it contains
a representative of every class. Each such root exits below $Y_j$ on its
next forward step. Both block endpoints decrease. The largest possible
intermediate in $U$ is $(4v-2)/3<Y_j$; the intermediates in $V$ are
also below $Y_j$.

After $i\le j$ blocks the value is at least $(8/9)^i v_0-10>0$,
because $v_0\ge2Y_j/3\ge16\cdot9^j$. Every intermediate is positive
as well. The native guards hold throughout. No vertex repeats, since
the forward path reaches a root that exits. This supplies all $2^j$
distinct words as actual depth-$3j$ paths in the full escaping forest.

A flat fixed-word cylinder covers only its specified word. At least
$2^j$ cylinders are therefore required in this model. Since
$Y_j<48\cdot9^j$, the stated power lower bound follows.

The model restriction matters. A shared symbolic union can describe the
same $2^j$ words by the two-block construction itself. The argument does
not forbid compact grammars or uniform inductions, and gives no asymptotic
bound on a depth-pruned image. These paths have logarithmic length in $Y_j$.
