---
name: morris_2011_mather_sets_jsr/maximal_growth_mather_interface
desc: |
  Morris v1, Theorem 2.1, Proposition 2.2 and Theorem 2.3: variational
  growth, maximizing measures and Mather sets, with exact hypotheses and
  the unresolved periodic-versus-aperiodic consumer interface.
tags: []
sources: []
created: 2026-09-14T00:00:00Z
updated: 2026-10-07T19:36:47Z
---

# morris_2011_mather_sets_jsr/maximal_growth_mather_interface

***

Ian D. Morris, *Mather sets for sequences of matrices and applications to the
study of joint spectral radii*, arXiv:1109.4615v1, 21 September 2011.
This account uses the [held v1 PDF](morris_2011_mather_sets_jsr.pdf), whose
identity is recorded on the
[[morris_2011_mather_sets_jsr/_index|source card]]. Printed and
physical file page numbers agree on the pages cited here. Equality with the
2013 published edition has not been checked.

**Reading standing.** The definitions and statements below were compared to
the primary page images. Claims checked, as an author reading: Theorem 2.1
(page 4), Proposition 2.2 (pages 4–5), and Theorem 2.3(1), (2), (4), (5)
(page 5), with the explicit setup on pages 1–4. The formula and recurrence
qualifier of Theorem 2.3(3) were also compared, but an explicit source
definition of recurrence has not been located; that clause has incomplete
definition coverage. No source proof or consumer application is verified.
The source uses the standard terms invariant, ergodic and support without
developing their foundational definitions on these pages.

## Matrix, norm and growth conventions

The source works with complex square matrices in \(M_d(\mathbb C)\), acting
on \(\mathbb C^d\). This account uses \(\mathcal A\) for the source's matrix
family, \(\varrho(\mathcal A)\) for its joint spectral radius, and
\(\rho(B)\) for the spectral radius of a single matrix \(B\). The
abbreviation \(r:=\varrho(\mathcal A)\) below is explanatory notation.
The nonempty-family convention is implicit in the source's indexing and
measure-attainment setup; this account makes no empty-family extension.

Page 1 defines \(\rho(B)\) as the maximum modulus of an eigenvalue of
\(B\), and recalls the Gelfand formula, using an induced matrix norm:

\[
\rho(B)=\lim_{n\to\infty}\|B^n\|^{1/n}
       =\inf_{n\geq1}\|B^n\|^{1/n}.
\]

For a bounded family \(\mathcal A\), the same page defines

\[
\varrho(\mathcal A)
 =\lim_{n\to\infty}\sup_{B_1,\ldots,B_n\in\mathcal A}
       \|B_1\cdots B_n\|^{1/n}
 =\inf_{n\geq1}\sup_{B_1,\ldots,B_n\in\mathcal A}
       \|B_1\cdots B_n\|^{1/n}.
\]

The source attributes existence of this limit and its equality with the
infimum to Fekete's lemma, given there as Lemma A.1. For a **compact** family,
equation (1), page 2, also states

\[
\varrho(\mathcal A)
 =\sup_{(B_j)_{j\geq1}\in\mathcal A^{\mathbb N}}
       \limsup_{n\to\infty}\|B_n\cdots B_1\|^{1/n}.
\]

The supremum here ranges over all sequences from the family. It does not
restrict to periodic sequences or to continued-fraction approximants.

Section 2, pages 2–3, fixes the following conventions:

- \(\log 0=-\infty\), extending logarithm continuously from
  \(\mathbb R_{\geq0}\) to \(\mathbb R\cup\{-\infty\}\). Thus the
  logarithmic formulas admit zero matrices and zero products; invertibility
  is not a hypothesis of these results.
- \(\|\cdot\|\) denotes the Euclidean vector norm and its induced matrix
  norm. The source normally uses triple bars for other vector or matrix norms.
  Below, \(N\) denotes a matrix norm and \(v\) a vector norm, with induced
  matrix norm \(N_v\); these are notation translations.
- A matrix norm \(N\) is **submultiplicative** when
  \(N(BC)\leq N(B)N(C)\) for every \(B,C\in M_d(\mathbb C)\).
  Every norm induced by a vector norm has this property.
- A vector norm \(v\) is **extremal for \(\mathcal A\)** when its induced
  norm satisfies \(N_v(B)\leq r\) for all \(B\in\mathcal A\).
- The family is **relatively product bounded** when there is a constant
  \(C>1\) such that \(\|B_1\cdots B_n\|\leq Cr^n\) for every
  \(n\geq1\) and all \(B_1,\ldots,B_n\in\mathcal A\).

The opening of page 3 states that relative product boundedness is equivalent
to admitting an extremal norm, citing its references [29, 51]. That
equivalence is retained as source attribution; the cited works and proof
have not been checked here. Mere boundedness of the matrix family and
relative product boundedness are different hypotheses.

## Index space, invariant measures and cocycle

Page 3 defines an **index set** for a compact matrix family \(\mathcal A\)
to be a compact metric space \(I\) together with a continuous surjection
\(i\mapsto A_i\) from \(I\) onto \(\mathcal A\). Injectivity is not
assumed. The source works on the full one-sided sequence space
\(\Sigma_I:=I^{\mathbb N}\), with coordinates numbered from 1, equipped
with the product topology. Its left shift is the continuous surjection

\[
\sigma((x_i)_{i\geq1})=(x_{i+1})_{i\geq1}.
\]

For \(I=\{1,\ldots,\ell\}\), the notation is \(\Sigma_\ell\). When an
explicit metric is needed in this finite-index case, the source uses

\[
d_\Sigma(x,y)=2^{-\inf\{n\geq1:x_n\neq y_n\}},
\qquad 2^{-\infty}=0.
\]

The subscript on \(d_\Sigma\) is only to distinguish the metric from the
matrix dimension. The full shift is part of the interface: a restricted
set of allowed words is not inserted into these statements.

The source denotes by \(\mathcal M\) the Borel probability measures on
\(\Sigma_I\), by \(\mathcal M_\sigma\) those invariant under \(\sigma\),
and by \(\mathcal E_\sigma\) the ergodic invariant measures. It equips
\(\mathcal M\) with the weak-* topology: the smallest topology for which
\(\mu\mapsto\int g\,d\mu\) is continuous for every continuous
\(g:\Sigma_I\to\mathbb R\). Page 3 states that \(\mathcal M\) is compact
and metrizable and that \(\mathcal M_\sigma\) is closed, citing [59].
These are source-attributed background facts, not independently checked
measure-theory results.

For \(x=(x_i)_{i\geq1}\in\Sigma_I\) and \(n\geq1\), define

\[
\mathcal L_{\mathcal A}(x,n):=A_{x_n}A_{x_{n-1}}\cdots A_{x_1}.
\]

The source states continuity of this function and the cocycle relation

\[
\mathcal L_{\mathcal A}(x,n+m)
 =\mathcal L_{\mathcal A}(\sigma^n x,m)\mathcal L_{\mathcal A}(x,n)
 \quad(n,m\geq1).
\]

The newest factor is on the left. Equations (2) and (3), pages 3–4, express
the growth conventions in this notation:

\[
r=\lim_{n\to\infty}\sup_{x\in\Sigma_I}
       \|\mathcal L_{\mathcal A}(x,n)\|^{1/n}
 =\sup_{x\in\Sigma_I}\limsup_{n\to\infty}
       \|\mathcal L_{\mathcal A}(x,n)\|^{1/n}.
\]

Immediately before Theorem 2.1, page 4 attributes to the subadditive ergodic
theorem (its Theorem A.2) the following statement: if \(\mu\) is ergodic
and invariant, then for \(\mu\)-almost every \(x\),

\[
\lim_{n\to\infty}\frac1n\log\|\mathcal L_{\mathcal A}(x,n)\|
 =\inf_{n\geq1}\frac1n
       \int\log\|\mathcal L_{\mathcal A}(z,n)\|\,d\mu(z).
\]

This is an almost-everywhere statement. It does not by itself give the
growth of a particular prescribed sequence.

## Theorem 2.1 — variational descriptions of joint spectral radius

**Source location:** printed/file page 4. Let \(\mathcal A\subset
M_d(\mathbb C)\) be compact and indexed in \(I\), and let \(N\) be a
submultiplicative norm on \(M_d(\mathbb C)\). Then

\[
\begin{aligned}
\log r
 &=\sup_{\mu\in\mathcal M_\sigma}\inf_{n\geq1}
     \frac1n\int_{\Sigma_I}\log N(\mathcal L_{\mathcal A}(x,n))\,d\mu(x)\\
 &=\inf_{n\geq1}\sup_{\mu\in\mathcal M_\sigma}
     \frac1n\int_{\Sigma_I}\log N(\mathcal L_{\mathcal A}(x,n))\,d\mu(x)\\
 &=\sup_{x\in\Sigma_I}\inf_{n\geq1}
     \frac1n\log N(\mathcal L_{\mathcal A}(x,n)).
\end{aligned}
\]

Every supremum over \(\mathcal M_\sigma\) in the first two expressions
is attained by some ergodic measure. The supremum in the last expression
is attained by at least one \(x\in\Sigma_I\). In each of the first two
expressions, the infimum over \(n\geq1\) can be replaced by a limit as
\(n\to\infty\).

The attainment statement does not specify the same ergodic measure for
all of the fixed-\(n\) suprema in the second expression. The source gives
the infimum-to-limit replacement for the first two expressions; it does
not state that replacement for the last one. Unlike the next two results,
Theorem 2.1 has no printed positive-joint-spectral-radius assumption;
the source's \(\log0=-\infty\) convention remains in force.

## Maximizing measures and extremal sequences

Immediately after Theorem 2.1, page 4 defines

\[
\mathcal M_{\max}(\mathcal A)
 :=\left\{\mu\in\mathcal M_\sigma:
       \inf_{n\geq1}\frac1n
       \int\log\|\mathcal L_{\mathcal A}(x,n)\|\,d\mu(x)
       =\log r\right\}.
\]

It also gives two distinct pointwise definitions. An \(x\in\Sigma_I\)
is **strongly extremal** when there exists \(\varepsilon>0\) such that

\[
\|\mathcal L_{\mathcal A}(x,n)\|\geq\varepsilon r^n
\quad\hbox{for every }n\geq1.
\]

It is **weakly extremal** when the actual limit satisfies

\[
\lim_{n\to\infty}\|\mathcal L_{\mathcal A}(x,n)\|^{1/n}=r.
\]

In strong extremality, \(\varepsilon\) is allowed to depend on \(x\).
Weak extremality is defined by a limit, not merely a limsup. Page 4 states
that both definitions are unaffected by replacing the Euclidean matrix
norm with any other matrix norm, using equivalence of norms in finite
dimension.

## Proposition 2.2 — structure and norm independence of maximizing measures

**Source location:** printed/file pages 4–5, including the continuation at
the top of page 5. Let \(\mathcal A\subset M_d(\mathbb C)\) be compact
and indexed in \(I\), and assume \(r>0\). Then
\(\mathcal M_{\max}(\mathcal A)\) is compact, convex and nonempty; its
extreme points are precisely its ergodic elements.

For \(\mu\in\mathcal M_\sigma\) and **any** norm \(N\) on
\(M_d(\mathbb C)\),

\[
\mu\in\mathcal M_{\max}(\mathcal A)
\quad\Longleftrightarrow\quad
\lim_{n\to\infty}\frac1n
  \int\log N(\mathcal L_{\mathcal A}(x,n))\,d\mu(x)=\log r.
\]

If \(N\) is additionally **submultiplicative**, then also

\[
\mu\in\mathcal M_{\max}(\mathcal A)
\quad\Longleftrightarrow\quad
\inf_{n\geq1}\frac1n
  \int\log N(\mathcal L_{\mathcal A}(x,n))\,d\mu(x)=\log r.
\]

Thus the arbitrary-norm limit characterization and the submultiplicative-norm
infimum characterization have different hypotheses.

## Theorem 2.3 — Mather set and its five properties

**Source location:** printed/file page 5. Let \(\mathcal A\subset
M_d(\mathbb C)\) be compact with \(r>0\), and let \(I\) be an index set
for \(\mathcal A\). The theorem defines its **Mather set** by

\[
Z_{\mathcal A}:=
\bigcup_{\mu\in\mathcal M_{\max}(\mathcal A)}\operatorname{supp}\mu
\ \subseteq\Sigma_I.
\]

This is the union itself, without an added closure. The following numbering
is the theorem's printed numbering.

**(1) Support, compactness and invariance.** There exists
\(\widehat\mu\in\mathcal M_\sigma\) such that
\(Z_{\mathcal A}=\operatorname{supp}\widehat\mu\). In particular,
\(Z_{\mathcal A}\) is compact and nonempty, and
\(\sigma Z_{\mathcal A}=Z_{\mathcal A}\).

**(2) Maximizing measures characterized by mass on the Mather set.** For
every \(\mu\in\mathcal M_\sigma\),

\[
\mu\in\mathcal M_{\max}(\mathcal A)
\quad\Longleftrightarrow\quad\mu(Z_{\mathcal A})=1.
\]

**(3) Recurrent points and spectral-radius growth.** Every
\(x\in Z_{\mathcal A}\) which is recurrent with respect to \(\sigma\)
satisfies

\[
\limsup_{n\to\infty}r^{-n}\rho(\mathcal L_{\mathcal A}(x,n))=1.
\]

The formula and its recurrence qualifier are source-compared. The selected
statement pages do not define recurrence, and an explicit definition was
not located in source navigation; definition coverage for this clause is
incomplete. In particular, the qualifier has not been removed or replaced
with mere membership in \(Z_{\mathcal A}\). The conclusion is a limsup
of a normalized spectral radius, not equality for every finite product.

**(4) Strong extremality and extremal-norm equality.** Every
\(x\in Z_{\mathcal A}\) is strongly extremal. If \(\mathcal A\) is in
addition relatively product bounded, then for **every** extremal vector
norm \(v\) for \(\mathcal A\), its induced matrix norm satisfies

\[
N_v(\mathcal L_{\mathcal A}(x,n))=r^n
\quad\hbox{for all }x\in Z_{\mathcal A}\hbox{ and }n\geq1.
\]

The first assertion does not require relative product boundedness; the
second assertion includes it and uses an extremal norm, not an arbitrary
matrix norm.

**(5) Weak extremality implies attraction in average distance.** Let
\(d_\Sigma\) be any metric generating the topology of \(\Sigma_I\), and
define \(\operatorname{dist}(x,Z_{\mathcal A})
:=\inf\{d_\Sigma(x,y):y\in Z_{\mathcal A}\}\). If
\(z\in\Sigma_I\) is weakly extremal, then

\[
\lim_{n\to\infty}\frac1n\sum_{k=0}^{n-1}
  \operatorname{dist}(\sigma^k z,Z_{\mathcal A})=0.
\]

The conclusion concerns the average of the distances. It does not state
that each distance tends to zero, that \(z\in Z_{\mathcal A}\), or that
\(z\) is periodic.

## Source-use and consumer hypothesis ledger

The
[[../wiki/research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/_index|L47 exact-rate door's periodic-versus-aperiodic comparison]]
is a prospective use of this structural interface. Under “Which operator is
being measured” it records that L47's \(M_0,M_1\) act on an unbounded excess
ladder, with a boundary-seeded count rather than an unrestricted operator
norm, so they are not a compact family in a fixed \(M_d(\mathbb C)\). Under
“Remaining comparison questions” it says that consuming the Perron data of
periodic slope approximants or finite ladder truncations needs a comparison
that specifies the truncation, initial state, boundary loss and order of
limits, and that no such comparison follows from the entropy calculation
alone. Its
[[../wiki/research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/mather_language_lift|language-lift sketch]]
applies Theorem 2.1 to a constructed finite-memory family at author standing.
Those are the door's assertions, not findings established by this source
reading. Only those two passages supply consumer context here.

| Interface item | What the source requires or supplies | What the inspected consumer excerpt supplies | Missing identification or implication |
| --- | --- | --- | --- |
| Matrix family | A compact family in a fixed \(M_d(\mathbb C)\); compact metric index set with a continuous surjection onto it. | Operators \(M_0,M_1\) on an unbounded excess ladder, and finite truncations of it. | Identify the family, dimension, indexing and compactness. No concrete matrices are substituted here. |
| Products and admissible sequences | Full one-sided shift; \(A_{x_n}\cdots A_{x_1}\). | Periodic slope approximants. | Identify the words and product order; justify any proposed passage from a constrained family of words to this full-shift interface. |
| Growth quantities | Joint spectral radius, integrated logarithmic norm growth, pointwise root growth, and the particular normalized spectral-radius limsup in (3). | Perron data of approximants and the boundary-seeded aperiodic rate. | Establish agreement of objects and normalization before comparing values. |
| Periodic products | No periodic-attainment conclusion appears in Theorem 2.1, Proposition 2.2 or Theorem 2.3. | Periodic approximation is the posed comparison. | A maximizing measure or nonempty Mather set does not supply a named maximizing periodic product in these statements. The periodic-versus-aperiodic bridge remains open. |
| Maximizing measures | Invariant Borel probability measures; the variational criterion or Theorem 2.3(2). | No measure or support identification. | Supply the relevant measure and establish its invariance and maximizing criterion. |
| A particular aperiodic sequence | Mather-set membership gives (4); recurrence is additionally required for (3); weak extremality is the premise of (5). | An aperiodic rate, without these source hypotheses. | Identify the sequence and prove the hypothesis needed for the chosen clause. Existence of an ergodic maximizer or an almost-everywhere growth statement does not identify that sequence. |
| Equality in an extremal norm | Relative product boundedness and an extremal vector norm in (4). | Neither condition is supplied. | Establish those extra conditions if this equality is to be used. |

These are author-recorded interface obligations. The source statements have
not been applied to the consumer's matrices, approximants or aperiodic
sequence; no comparison inequality or exact-rate conclusion is obtained.

## Source map, dependencies and limits of coverage

| Printed/file location | Material inspected and retained |
| --- | --- |
| Page 1 | Title/version strip; spectral radius and joint spectral radius definitions and limit/infimum convention. |
| Page 2 | Equation (1); Section 2 logarithm, norm, extremal-norm and relative-product-boundedness conventions. |
| Page 3 | Relative-product-boundedness/extremal-norm equivalence as source attribution; index and shift spaces; measure classes and topology; cocycle; equation (2). |
| Page 4 | Equation (3); source-attributed almost-everywhere formula; complete Theorem 2.1; maximizing measures and extremal-sequence definitions; start of Proposition 2.2. |
| Page 5 | End of Proposition 2.2; Mather-set definition and all five Theorem 2.3 clauses, with the recurrence-definition limitation above. |
| Page 6, before Section 3 | Explicit proof pointer: Theorem 2.1, Proposition 2.2 and Theorem 2.3 are proved in Section 4, following preparatory Section 3; the first two also depend on general subadditive results in the appendix. |

The source's references [29, 51] for extremal norms and [59] for the measure
space facts, and its Lemma A.1 and Theorem A.2, are dependency pointers,
not independently verified imports here. The appendix theorem statements
and source proofs are outside this extraction. No proof verification is
inferred from the page comparison.

Full images of pages 1–5 and the Section 2 ending on page 6 were inspected.
The post-theorem remark and example on page 5 are surrounding context, not
extracted results. Navigation elsewhere in the held PDF does not give
statement coverage to the application sections or appendix. No application
example, later edition, erratum or separate finiteness-counterexample result
is incorporated. Recurrence-definition coverage, edition equality, the
unverified source dependencies, and every consumer bridge in the ledger
remain explicit limitations.
