---
name: theory/models_computation/L5450_finite_rectangle_height/_proof
title: "Proof of the finite rectangle height bound"
desc: "Rectangle repetition closes a directed cycle; numerical order separates product recognizability from synchronous recognizability."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Proof of the finite rectangle height bound

## The graph and the path bound

Discard empty rectangles. Suppose
\(x_0 R x_1 R\cdots R x_k\), and choose an index \(i_t\) for each
edge \((x_t,x_{t+1})\in A_{i_t}\times B_{i_t}\). Consecutive indices
are edges of \(G\), because
\(x_{t+1}\in B_{i_t}\cap A_{i_{t+1}}\). An infinite path therefore
gives an infinite walk in the finite graph and hence a directed cycle.

Conversely, let \(i_0,\ldots,i_{r-1},i_0\) be a directed cycle of
\(G\), including the case \(r=1\). Choose
\(z_t\in B_{i_{t-1}}\cap A_{i_t}\), with indices taken modulo
\(r\). Then \((z_t,z_{t+1})\in A_{i_t}\times B_{i_t}\).
Repeating this finite sequence is an infinite \(R\)-path. Thus \(R\)
is well founded exactly when \(G\) is acyclic. In an acyclic graph
the \(k\) edge labels of an \(R\)-path are distinct, so \(k\le m\).
For \(m=0\) the relation is empty and the conclusion holds as well.

One can expose the closing edge without the graph. If two edges at
positions \(p<q\) use the same rectangle, then
\(x_q\in A_{i_p}\) and \(x_{p+1}\in B_{i_p}\), so
\(x_q R x_{p+1}\). This closes the path from \(x_{p+1}\) to
\(x_q\); adjacent repetitions give a self-loop. Transitivity is not
assumed anywhere in this argument.

## Consequence for the integer map

Use the shortcut map \(T(n)=n/2\) for even \(n\) and
\(T(n)=(3n+1)/2\) for odd \(n\), halted at \(1\). The chains
\(2^k\to2^{k-1}\to\cdots\to1\) already force unbounded path
length if every nonterminal edge is included.

Even the odd edges alone suffice. For each \(k\ge2\), put

\[
x_j=3^j2^{k-j}-1\qquad(0\le j\le k).
\]

For \(j<k\), the source \(x_j\) is odd and greater than \(1\),
and direct substitution gives \(T(x_j)=x_{j+1}\). Thus these are
paths of \(k\) odd edges. Choosing \(k>m\) contradicts the bound.
The starts vary with \(k\). No infinite trajectory of one positive
integer has been inferred from this family.

## Why synchronous automatic relations are not covered

For words over \(\Sigma\), a relation recognizable by a morphism
\(h:\Sigma^*\times\Sigma^*\to M\) to a finite monoid is a
finite union of products. Indeed,

\[
h(u,v)=h(u,\epsilon)h(\epsilon,v),
\]

so an accepting subset \(F\subseteq M\) has inverse image

\[
\bigcup_{ab\in F}
\{u:h(u,\epsilon)=a\}\times
\{v:h(\epsilon,v)=b\}.
\]

This proves the direction needed here directly. Its factors are unary
regular languages. Conversely each product of unary regular languages
is product-monoid recognizable, and finite unions remain so.
Restricting to canonical numeral words does not change the product form.

An automaton over the paired-letter alphabet instead recognizes a
language in \((\Sigma\times\Sigma)^*\). It need not factor through
a finite monoid on \(\Sigma^*\times\Sigma^*\).
For example, encode positive integers most significant digit first,
left-padding the shorter binary expansion with zeros. A three-state
comparator records equality until the first unequal paired digit, then
remembers which number is larger. It recognizes \(x>y\), independently
of common extra leading zeros. This relation is well founded on positive
integers, yet has the chains \(k+1>k>\cdots>1\) for every \(k\).
It cannot be a finite union of global products by the proved bound.

The distinction between these two monoids is also explicitly described
in Section 9, printed page 230, of
[[../library/bruyere_hansel_michaux_villemaire_1994_logic_p_recognizable/_index|Bruyère, Hansel, Michaux, and Villemaire (1994)]].
That passage is source context; the finite-product argument above is
self-contained.

## Verification record

Author-recorded proof. The graph equivalence, bound, odd-run formula, and
separating numerical-order example are proved above. No independent
verification or claim about all automatic Collatz orders is supplied.
