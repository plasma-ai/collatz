---
name: theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/verify/source_fidelity
desc: "Exact Corvaja\u2013Zannier specialization and the bounded primary-source reading supporting the normalized-cluster review."
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/verify/source_fidelity

The external input is Pietro Corvaja and Umberto Zannier, *Some New
Applications of the Subspace Theorem*, Compositio Mathematica 131 (2002),
319–340, DOI 10.1023/A:1015594913393. The source is the supplied 22-page
journal PDF, whose PDF page number is printed page minus 318, counting from
one. Its corpus source path is
`library/corvaja_zannier_2002_subspace_applications/corvaja_zannier_2002_subspace_applications.pdf`.

Reading depth: the supplied text and original page images of printed page 320,
Notation and Statements up to “By Laurent series”; printed pages 324–330,
Section 1 through the complete proof of Theorem 4; and printed page 340,
bibliography entry [Sc] only. The inspected images were rendered at 300 dpi.
Other sections of the PDF were not displayed or read. The rendering helper
uses page-layout data solely to crop the authorized boundaries.

## The exact specialization

The notation on page 320 defines the usual absolute logarithmic height, the
sum of the individual heights \(\widehat h\), its exponential
\(\widehat H=\prod_i H(w_i)\), and the height outside \(S\).
The distinguished coordinate's height is not projective height.

Theorem 4 on page 324 allows \(N\geq0\), algebraic nonzero coefficients,
and tuples in a fixed number field. Its two relevant conditions are
\[
h_S(w_i)+h_S(w_i^{-1})<\varepsilon h(w_i)\quad(1\leq i\leq N),
\]
and
\[
\left|\sum_{i=0}^{N}c_iw_i\right|_v
 <\bigl(H(w_0)H_S(w_0)^{N+1}\bigr)^{-1}
 \widehat H(w)^{-\delta},
\quad\delta>(N+2)\varepsilon.
\]
No subsum involving \(c_0w_0\) may vanish. The theorem concludes that only
finitely many such tuples exist.

For L824 take \(K=\mathbb Q\), \(v=2\), \(N=2J\), coefficients equal to
the indicated rational signs, \(w_0=Z_k\), and the other coordinates the
normalized positive rational units. Being exact \(S\)-units makes their two
outside heights zero; being nontrivial powers of two divided by powers of
three gives strictly positive ordinary heights. Choosing
\(0<\varepsilon<\delta/(2J+2)\) therefore meets the strict first condition.
Being an \(S\)-integer makes \(H_S(Z_k)=1\).
The resulting specialization is exactly the inequality used in the frozen
proof. Allowing algebraic coefficients in the source is stronger than the
rational-coefficient specialization; no enlargement of the application
domain is needed.

## Consequential source proof steps inspected

The source's proof is an induction on the finite number of nondistinguished
coordinates, not on a dynamical termination statement. The case \(N=0\)
uses a height lower bound. For the rational-sign exact-unit specialization,
the usual rational product formula already gives that lower bound.

On pages 327–329 the proof chooses the sum as one local linear form and the
coordinate forms as the remaining forms. The product-formula calculation in
(1.3) retains the distinguished \(H(w_0)\) and its outside-height factor.
Comparison with the Subspace Theorem inequality (1.4), using projective
height at most the product of individual heights, gives (1.5).
The strict inequality \(\delta>(N+2)\varepsilon\) rules out tuples outside
a finite union of proper hyperplanes, up to finitely many cases.

Passing to an infinite family in one hyperplane is legitimate: there are
finitely many hyperplanes. A maximal space of relations on an infinite
subfamily is nonzero. For a relation \(x\) and a coordinate \(i\ne0\)
with \(x_i\ne0,x_0\), eliminating \(w_i\) leaves the index set
\(\{j:x_j\ne x_i\}\), which contains zero and omits \(i\).
The new coefficients are nonzero on this set and fixed in the tuple.
The truncated product height decreases, while the distinguished outside
height has a smaller exponent; both changes preserve the strict
approximation condition. Thus the induction applies to the smaller tuple.

The reduced tuples cannot form a finite set on the selected infinite
sequence. Their nonzero linear sums would then lie in a finite nonzero
set, whereas the approximation errors tend to zero after taking heights
tending to infinity. For a fixed number field, bounded individual heights
permit only finitely many tuples. The L824 application also has its own
direct error-valuation proof of distinctness, so it does not leave this
point implicit.

Induction gives a vanishing subsum of the reduced expression that includes
coordinate zero. Among finitely many subsets, one occurs infinitely often.
Maximality of the relation space puts the corresponding truncated relation
back in that space. The signs of the vector can be reversed without changing
space membership.

Lemma 1, on pages 325–327, converts these closure properties into a
zero-one relation with distinguished coefficient one. Its argument was
checked through the following nontrivial steps:

1. Projection removes any coordinate identically zero or identically equal
   to coordinate zero, preserving the hypotheses and lifting the desired
   relation.
2. Over an infinite field a finite union of proper subspaces cannot cover
   the relation space. Thus a suitable truncation operator can be chosen
   for every fixed coordinate, independently of the vector.
3. In the maximal coordinate decomposition, put
   \(\Lambda(x)=T(x)-x_iT(\mathbf1)\) and let \(L\) be its projection
   onto the first summand. A nonzero vector whose coordinates have only
   one nonzero value already gives the desired zero-one vector after
   scaling. Otherwise \(\ker L\subseteq\ker\Lambda\).
4. If \(x\in\ker L\cap\operatorname{Im}L\), the displayed decomposition
   forces \(x_i=0\), then \(T(x)=0\) and \(x_0=0\). The remaining
   correction vector again has at most one nonzero coordinate value, so
   is zero under the contrary assumption. Thus
   \(x\in\ker T\cap\operatorname{Im}T=\{0\}\).
5. Rank-nullity gives the required direct sum. Its enlarged set of equal
   coordinates includes the newly chosen index. Permuting it to the last
   position produces a strictly larger admissible decomposition,
   contradicting maximality.

The resulting zero-one relation is precisely a forbidden subsum. This
checks the source mechanism consumed here, including exceptional-set
handling, retention of the distinguished coordinate, and the finiteness
argument. No essential step was supplied from an excluded source.

## Scope of this source check

The published Subspace Theorem remains an external theorem, not reproved
here. The supplied [Sc] entry identifies Schmidt's 1991 book, Lecture Notes
in Mathematics 1467; that book was not supplied or read. The source's
mentions of alternative S-unit proofs and other applications were not used.
This is an application-fidelity and consumed-proof check for L824, not a
claim to certify every theorem or every algebraic-coefficient variant in
the entire paper.

The primary images resolve the extraction's damaged symbols, notably
\(\widehat H\), the negative exponent, and \(L\) versus \(\Lambda\).
No source correction is needed for the application, and no transcription
or corpus source was edited.
