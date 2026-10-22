---
desc: "Primary-source interface and consumed proof check for the rational exact-unit application"
---

# Source check

The source is Corvaja and Zannier, *Some New Applications of the Subspace
Theorem*, Compositio Mathematica 131 (2002), 319–340,
DOI 10.1023/A:1015594913393. Reading on 2026-10-20 covered the supplied
notation on printed page 320, all of Section 1 on pages 324–330,
and bibliography entry [Sc] on page 340. Both text and the permitted
print regions were inspected. The isolated-token exposure described in
`report.md` applies to the boundary diagnostic, not an additional theorem
reading.

## Exact interface

The notation distinguishes the projective height of a vector from the
product of its coordinates' individual heights. Theorem 4 uses the latter
in its approximation hypothesis. In its printed generality the coefficients
may be nonzero algebraic numbers; taking every coefficient to be 1 is
therefore within its scope. Tuples themselves have coordinates in a
fixed number field.

For a finite S containing all infinite places, the source's outside-S
height of an S-integer is zero logarithmically and one multiplicatively.
For an exact S-unit, the outside-S heights of both the number and its
inverse are zero. Hence for positive-height units the strict approximate
unit condition is satisfied for every positive epsilon.

In the application \(K=\mathbb Q\), \(N=3\), \(\delta=1/1000\), and
\(\epsilon=1/10000\). Thus \(\delta>5\epsilon\). The extra outside-S
factor for \(w_0\) equals one. The exact specialized inequality is
\[
\left|w_0+w_1+w_2+w_3\right|_2
 < H(w_0)^{-1}
   \left(\prod_{j=0}^3 H(w_j)\right)^{-1/1000}.
\]
Every coordinate must be nonzero, and no subsum containing \(w_0\) may
vanish. The statement is finiteness of actual tuples, not just finiteness
of their projective classes. No requirement that \(w_0\) itself be a
unit appears.

## The consumed proof mechanism

The proof starts with the fixed linear forms given by the approximating
sum at the distinguished place and coordinate projections at the other
positions and places. Their independence follows from the nonzero
coefficient of \(w_0\).

Writing \(s=\sum c_iw_i\), the product formula and the bounds for the
outside-S heights give the displayed upper bound on the product of the
normalized linear forms:
\[
|s|_v H(w_0)H_S(w_0)^{N+1}
\left(\prod_{i=1}^N H(w_i)^{(N+1)\epsilon}\right)
H(w_0:\cdots:w_N)^{-N-1}.
\]
Outside finitely many hyperplanes, the Subspace Theorem gives the
opposing bound with the additional projective-height exponent
\(-\epsilon\). Using
\(H(w_0:\cdots:w_N)\le\prod_iH(w_i)\) produces the source's
inequality (1.5). The approximation hypothesis contradicts it because
\(\delta>(N+2)\epsilon\). Thus an infinite family would have an infinite
subfamily in a fixed hyperplane. This is a reduction to exceptional
spaces, not their omission.

Choose a maximal space \(V\) of linear relations valid on an infinite
subfamily. If a relation has a unit-coordinate coefficient \(x_i\)
different from both 0 and the distinguished coefficient \(x_0\),
eliminate that coordinate from the approximating sum. The retained set
\(J=\{j:x_j\ne x_i\}\) contains 0 and omits \(i\); its new coefficients
are nonzero. Coordinate heights are deleted, not added, and the
outside-S exponent on \(w_0\) decreases. Thus the old smallness inequality
implies the one needed for the induction in the smaller dimension.

The reduced tuples cannot take only finitely many values. Otherwise their
nonzero errors would belong to a fixed finite set. Distinct original
tuples over the fixed number field have scalar heights tending to
infinity along a subsequence, by bounded-height finiteness, while their
errors tend to zero. These facts are incompatible. In the rational
specialization, bounded-height finiteness is simply finiteness of pairs
of bounded integer numerators and denominators.

Induction supplies a vanishing distinguished subsum of the eliminated
expression on an infinite subfamily. Maximality puts its coefficient
vector back into \(V\). These are precisely the truncation relations
needed for Lemma 1. The lemma then gives a 0–1 relation with distinguished
coefficient 1, contradicting the original no-subsum condition.
Thus no exceptional infinite family remains.

## Lemma 1 and the linear-algebra distinction

The print distinguishes \(\Lambda(x)=T(x)-x_\ell T(\mathbf1)\) from
\(L=\pi\Lambda|_{V_1}\). The text extraction can obscure this distinction.
It is essential to the kernel argument.

First delete any coordinate identically zero or identically equal to
coordinate 0, applying induction on the number of coordinates. Over an
infinite field a vector space cannot be covered by finitely many proper
linear subspaces. This makes the truncation choice uniform for a fixed
index. If coordinate 0 were identically zero while some other coordinate
were nonzero, the hypothesis itself would produce a vector with nonzero
coordinate 0; this also rules out that degeneracy.

Under the assumption that no 0–1 vector exists, choose a decomposition
\(V=V_1\oplus V_2\) maximizing the initial set of coordinates which all
equal coordinate 0 on \(V_1\), with the indicated remaining coordinates
zero on \(V_2\). If this set is already the whole set, the conclusion
follows.

Otherwise choose an index \(\ell\) beyond it. For \(x\in\ker L\),
\(\Lambda(x)\in V_2\) has at most one nonzero coordinate value.
If it is nonzero, rescaling produces a 0–1 vector. Under the contrary
assumption, \(\ker L\subseteq\ker\Lambda\).
For \(x\in\ker L\cap\operatorname{Im}L\), the displayed decomposition
on page 327 forces the \(V_2\) component similarly to vanish, and leaves
\(x\in\operatorname{Im}T\cap\ker T=\{0\}\).
Rank-nullity therefore splits
\(V_1=\ker L\oplus\operatorname{Im}L\).

In this new decomposition, the coordinates in the truncation support,
the old initial set, and \(\ell\) agree on \(\ker L\), while the
complementary component vanishes outside that enlarged set and at
\(\ell\). Renumbering with \(\ell\) last gives a strictly larger
admissible initial set, contradicting maximality. If the obtained 0–1
vector initially has coordinate 0 equal to zero, the truncation
hypothesis applied at one of its nonzero coordinates produces a 0–1
vector with coordinate 0 equal to one.

This inspection supplies the same-paper bridge actually used to exclude
vanishing distinguished subsums. It does not substitute a general
linear relation for the stronger 0–1 relation.

## External boundary

The Subspace Theorem, Liouville's elementary height bound in the base
case, and bounded-height finiteness are external foundations of the
published theorem. The supplied bibliographic entry identifies Schmidt's
1991 *Diophantine Approximations and Diophantine Equations*, Lecture Notes
in Mathematics 1467. That book was not read, and no kernel proof or new
independent whole-source certification is claimed. L822 uses the printed
published theorem at the exact specialization verified above.
