---
name: theory/models_computation/burst_compression/L4491_permanent_specialization_index/_proof
title: "The differentiated obstruction and its exact image"
desc: "A modulo-seven derivative identity persists at every degree, while three explicit degree-42 preimages give equality."
tags: []
sources: []
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T12:00:00Z
---

# The differentiated obstruction and its exact image

***

Use the notation of [the statement](_index.md). The exponent matrix is

$$U=\begin{pmatrix}
4&8&13&18&25&32&40&50&61\\
2&4&8&13&18&25&32&40&50\\
1&2&4&8&13&18&25&32&40\\
0&1&2&4&8&13&18&25&32\\
1&0&1&2&4&8&13&18&25\\
2&1&0&1&2&4&8&13&18&25
\end{pmatrix}.$$

In $\mathbb F_7$, $8/9=4$. Direct evaluation gives

$$\ell=(6,1,6,1,6,1),\qquad \ell A(4)=0,\qquad
\ell A'(4)=f=(3,1,1,5,6,0,6,1,0).$$

Differentiate the polynomial identity $A(Y)R(Y)=0$ and multiply by
$\ell$ at $Y=4$. The term $\ell A(4)R'(4)$ vanishes, so
$fR(4)=0$. Multiplication by $9^L$ preserves the zero residue.
Consequently $J_L\subseteq\ker(f:\Lambda\to\mathbb F_7)$ for every $L$.

The retained input `derivative_0011010011010.json` supplies three ordinary
integer kernel vectors. Their maximal-minor gcd is one, and a six-column
pivot of $A(8/9)$ is nonsingular. Thus these vectors form a basis of the
full saturated kernel $\Lambda$, of rank three. Their $f$-residues are
$5,6,4$. In particular $f$ maps $\Lambda$ onto $\mathbb F_7$, so its
kernel has index seven and the inclusion is proper.

The same input retains three degree-42 polynomial kernel vectors and
their exact images under $R\mapsto9^{42}R(8/9)$. The image vectors have
maximal-minor gcd seven. For a rank-three lattice, that gcd is its index
in its saturation: this follows by putting an integer basis matrix in
Smith normal form, whose product of invariant factors is the same gcd.
Their rational span is the rank-three kernel, so their lattice has index
seven in $\Lambda$. It is contained in $J_{42}$, which is contained in
the index-seven kernel of $f$. All three are therefore equal.

Finally the images are nested. If $r=9^LR(8/9)$, then

$$r=9^{L+1}(1-8/9)R(8/9),$$

so $(1-Y)R$ represents the same integer vector one degree later.
The inclusion proved above and the degree-42 equality now give the claim
for every $L\ge42$.

The finite base is a certificate computation: the checker verifies every
polynomial coefficient, the rational kernel equations, all maximal minors,
the derivative and the exact evaluated denominators. It does not trust a
discovery routine's saturation output. The three complete input vectors,+rather than a success log, are part of the evidence.


[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evidence/_index|Evidence, inputs and rerun command]].

The argument is sign-independent and concerns one finite binary window. It neither constructs an ordinary divergent orbit nor excludes any signed or quinary cycle.
