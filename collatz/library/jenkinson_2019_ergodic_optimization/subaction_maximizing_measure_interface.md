---
name: library/jenkinson_2019_ergodic_optimization/subaction_maximizing_measure_interface
desc: |
  Jenkinson's maximum-average and revelation interface, with labeled source
  statements, subaction inequalities, expanding-map qualifications, and the
  unresolved bridge to component-level annihilation.
tags: []
sources: []
created: 2026-09-14T20:19:13Z
updated: 2026-09-14T20:53:27Z
---

# library/jenkinson_2019_ergodic_optimization/subaction_maximizing_measure_interface

***

Jenkinson's survey supplies a precise interface between invariant-measure
maximization and a potential corrected by an additive coboundary. Its support
conclusions concern maximizing invariant probability measures. They do not
provide the component calculus or sign-annihilation argument requested by
[[research/spine_potential/negation_mirror_transfer_l143/doors/component_level_blindness/_index|L143's component-level-blindness door]].
The comparison below concerns only that door's paragraph beginning “What opening
it would take,” through the words “and should expect” (lines 41–47); the
continuation and the rest of the door are not assessed.

**Source and standing.** This account uses the
[held PDF](jenkinson_2019_ergodic_optimization.pdf): Oliver Jenkinson,
*Ergodic Optimization in Dynamical Systems*, arXiv:1712.02307v1 [math.DS],
6 December 2017. Page references below are both printed and physical PDF page
numbers on the inspected pages. The [source card](_index.md) records the holding.
Definitions 2.1, 5.1–5.2 and Propositions 2.2–2.3, 5.3, with their explicit
surrounding definitions and qualifications below, are **claims checked** by the
author against the page images. This is statement reading, not proof
verification or independent acceptance. Theorem 6.2 and Corollary 6.3 are
reported in full as survey statements, but their expanding-map convention is
not fully resolved here; they are not fully specified application theorems here.
The proof-page formulas are recorded as source assertions, not verified proofs.

## Setting and Definition 2.1: maximum ergodic average

Section 2, p. 2, defines the following setting:

- \(\mathcal D\) consists of pairs \((X,T)\), with \(X=(X,d)\) a compact
  metric space and \(T:X\to X\) continuous.
- \(\mathcal M_T\) is the set of \(T\)-invariant Borel probability measures;
  the survey gives it the weak* topology and states that it is compact.
- \(\mathcal C\) consists of triples \((X,T,f)\), with \((X,T)\in\mathcal D\)
  and \(f:X\to\mathbb R\) continuous.
- \(C(X)\) is the space of continuous real-valued functions, with
  \(\|f\|_\infty=\max_{x\in X}|f(x)|\). The space \(\mathrm{Lip}\) of
  Lipschitz real functions has seminorm
  \(\mathrm{Lip}(f)=\sup_{x\ne y}|f(x)-f(y)|/d(x,y)\) and Banach norm
  \(\|f\|_{\mathrm{Lip}}=\|f\|_\infty+\mathrm{Lip}(f)\).

The source's existence assertions use a nonempty state space. Although the
opening definition of \(\mathcal D\) does not separately print
\(X\ne\varnothing\), that is the intended scope when asserting existence of
probability measures below. No empty-space conclusion is asserted here.

**Definition 2.1 (p. 2).** For \((X,T,f)\in\mathcal C\),

\[
\beta(f)=\beta(T,f)=\beta(X,T,f)
       =\max_{\mu\in\mathcal M_T}\int f\,d\mu
\]

is the *maximum ergodic average*. An *\(f\)-maximizing measure* is an
\(m\in\mathcal M_T\) with \(\int f\,dm=\beta(f)\). The set of all such
measures is \(\mathcal M_{\max}(f)\), also written with \(T\) or \((X,T)\)
as additional arguments. The maximum is over all invariant Borel probability
measures, not over arbitrary measures or an unspecified restricted family.

The adjacent notation on pp. 2–3 is

\[
\alpha(f)=\min_{\mu\in\mathcal M_T}\int f\,d\mu=-\beta(-f),
\qquad
\mathcal M_{\min}(f)=
\left\{m\in\mathcal M_T:\int f\,dm=\alpha(f)\right\}.
\]

The survey identifies
\([\alpha(f),\beta(f)]=\{\int f\,d\mu:\mu\in\mathcal M_T\}\) as the set
of ergodic averages. Its optimization convention is maximization.

## Propositions 2.2–2.3: orbit formulations and attainment

**Proposition 2.2 (p. 3, equation (2)).** For \((X,T,f)\in\mathcal C\), set

\[
S_nf=\sum_{i=0}^{n-1}f\circ T^i,
\qquad
X_{T,f}=\left\{x\in X:\lim_{n\to\infty}\frac{S_nf(x)}n
                                  \text{ exists}\right\}.
\]

Then

\[
\beta(f)
=\sup_{x\in X_{T,f}}\lim_{n\to\infty}\frac{S_nf(x)}n
=\sup_{x\in X}\limsup_{n\to\infty}\frac{S_nf(x)}n
=\limsup_{n\to\infty}\frac1n\sup_{x\in X}S_nf(x).
\tag{2}
\]

The first supremum is restricted to points whose time average exists. The other
two expressions retain the source's limsups. The source points to its reference
[86, Proposition 2.2]; that work has not been inspected here.

**Proposition 2.3 (p. 3).** If \((X,T,f)\in\mathcal C\), then:

1. There is at least one \(f\)-maximizing measure.
2. \(\mathcal M_{\max}(f)\) is compact.
3. \(\mathcal M_{\max}(f)\) is a simplex, and in particular convex.
4. Its extreme points are exactly its ergodic measures. In particular, there
   is at least one ergodic \(f\)-maximizing measure.

Compactness uses the weak* topology introduced on p. 2. The source uses the
standard terms *simplex*, *ergodic*, *support* and *generic point* without
supplying new definitions of them in these passages. The proof pointer is
[86, Proposition 2.4], not a proof checked in this account.

The introduction, p. 1, equation (1) and the sentence following it, also states
orbit attainment: an ergodic maximizing measure \(m\) and an \(m\)-generic
point \(x\) may be chosen so that
\(\lim_{n\to\infty}S_nf(x)/n=\beta(f)\). This is existence of an attaining
orbit, not a statement about every orbit or uniqueness of a maximizing measure.

**Boundary of this setting (p. 3).** With noncompact \(X\), even when \(T\)
and \(f\) are continuous and \(\mathcal M_T\ne\varnothing\), replacing the
maximum by a supremum need not yield any maximizing measure. The survey warns
that any of the equalities in (2) may fail. Its references to additional
noncompact hypotheses have not been followed.

## Definitions 5.1–5.2 and Proposition 5.3: a revealed representative

**Definition 5.1 (p. 8).** For \((X,T)\in\mathcal D\), a function
\(f\in C(X)\) is *revealed* if \(f^{-1}(\max f)\) contains a compact
\(T\)-invariant set. The immediately following prose says that then
\(\beta(f)=\max f\), and the maximizing measures are exactly the nonempty
family of invariant measures supported on that maximum set.

Here and in Definition 5.2 the source prints “a compact \(T\)-invariant set”
without the adjective “nonempty.” Its probability-measure conclusion makes
nonemptiness the intended reading; the empty set would not certify revelation.
This qualification is explicit in this account rather than silently inserted
into a quotation of the definition.

The more general hypothesis considered next on p. 8 is a \(\psi\in C(X)\)
with

\[
\int\psi\,d\mu=0\qquad\text{for every }\mu\in\mathcal M_T.
\tag{4}
\]

If \(f+\psi\) is revealed as well, the survey states
\(\beta(f)=\beta(f+\psi)=\max(f+\psi)\) and
\(\mathcal M_{\max}(f)=\mathcal M_{\max}(f+\psi)\), with the same
maximum-set support characterization. Equation (4) is an assertion about
invariant integrals; it does not assert pointwise vanishing of \(\psi\).

The survey defines a *continuous coboundary* on p. 8 by

\[
\psi=\varphi-\varphi\circ T,\qquad \varphi\in C(X),
\]

and identifies it as a natural choice satisfying (4). This is an additive
coboundary, with the displayed sign convention. The more general discussion of
(4) does not assert that every continuous function satisfying (4) is such a
coboundary.

**Definition 5.2 (p. 9, equation (5)).** For \((X,T,f)\in\mathcal C\), a
continuous coboundary \(\psi\) is a *revelation* if \(f+\psi\) is revealed:

\[
(f+\psi)^{-1}\bigl(\max(f+\psi)\bigr)
\text{ contains a compact }T\text{-invariant set}.
\tag{5}
\]

**Proposition 5.3 (p. 9).** If \(\psi\) is a revelation for
\((X,T,f)\in\mathcal C\), then

\[
\begin{aligned}
\beta(f)&=\max(f+\psi),\\
\mathcal M_{\max}(f)
 &=\mathcal M_{\max}(f+\psi)\\
 &=\left\{\mu\in\mathcal M_T:
     \operatorname{supp}\mu\subseteq
       (f+\psi)^{-1}\bigl(\max(f+\psi)\bigr)\right\}
 \ne\varnothing.
\end{aligned}
\]

**Notation qualification.** The printed display has \(\mu\in\mathcal M\)
with no subscript. The immediately preceding p. 8 prose explicitly restricts
the characterization to \(T\)-invariant measures. The \(\mathcal M_T\) above
records that restriction; it is an annotated normalization of the display,
not permission to use arbitrary Borel probability measures.

The next paragraph states the *subordination principle* in this setting: if
\(\mu\in\mathcal M_T\) maximizes \(f\), and
\(\nu\in\mathcal M_T\) has \(\operatorname{supp}\nu\subseteq
\operatorname{supp}\mu\), then \(\nu\) also maximizes \(f\). A revelation
is the premise of this consequence. The paragraph cites [27,124]. These are
statements about supports of invariant measures, not about parts of a
certificate.

## Subaction inequality and its equality set

Footnote 8 on p. 8 distinguishes the functions: \(\psi=\varphi-\varphi\circ T\)
is the revelation, while \(\varphi\) has been called a *sub-action*, transfer
function, Barabanov function or maximizing function. The footnote notes that
terminology is not uniform.

Writing Proposition 5.3 in inequality form gives, for a revelation,

\[
f(x)+\varphi(x)-\varphi(Tx)\le\beta(f)\qquad(x\in X).
\]

This is an explanatory rewriting of the source's maximum identity. It is
also the unnormalized form of the explicit inequality (7), p. 11, where the
survey has first normalized \(\beta(f)=0\):

\[
f+\varphi-\varphi\circ T\le0.
\tag{7}
\]

For an already given revelation the bound is attained, and Proposition 5.3
places the support of every maximizing measure in
\(\{x:f(x)+\varphi(x)-\varphi(Tx)=\beta(f)\}\). Conversely, its support
characterization includes every invariant probability measure supported there.
It does not say that equality holds on all of \(X\), or that every point of
the equality set belongs to the support of some maximizing measure. The corrected
potential need not vanish pointwise; in particular, (7) is an inequality, not
the coboundary equation \(f=\varphi\circ T-\varphi\).

For source location only, the proof discussion on p. 11 introduces

\[
\varphi(x)=\sup_{n\ge1}\sup_{y\in T^{-n}(x)}
                 \bigl(S_nf(y)-n\beta(f)\bigr).
\tag{6}
\]

Here \(T^{-n}(x)\) denotes the preimages used in that displayed construction.
The survey claims this produces the revelation in Theorem 6.2. This account
reads the asserted formula, normalization and inequality, but does not verify
the construction's finiteness, preimage conventions, regularity or proof.
Equation (6) is not offered as a construction for corpus objects.

## Theorem 6.2 and Corollary 6.3: the stated Mañé–Conze–Guivarc'h interface

Footnote 9, p. 10, lists *Mañé–Conze–Guivarc'h lemma* among names for
revelation theorems. **Theorem 6.1** on that page is a model statement: for a
given type of dynamical system and a given type of continuous function, a
revelation exists. Its unspecified types do not supply a theorem for arbitrary
\((X,T,f)\in\mathcal C\).

**Theorem 6.2 (p. 10, “Revelation theorem: expanding \(T\), Lipschitz \(f\)”).**
For expanding \((X,T)\in\mathcal D\), every Lipschitz function
\(f:X\to\mathbb R\) has a Lipschitz revelation.

Thus the printed assumptions are compact metric \(X\), continuous
\(T:X\to X\), the additional hypothesis *expanding*, and a Lipschitz real
potential. The conclusion is existence of a revelation in Definition 5.2,
with the stated Lipschitz regularity. No transitivity or uniqueness assertion
is printed in this theorem. The preceding paragraph identifies it as a
particular case of Bousch [30], for more general amphidynamical systems, and
says it recovers versions in [26,51,52,144]. Those works are not inspected here.

**Corollary 6.3 (p. 10, “Revelation theorem: expanding \(T\), Hölder \(f\)”).**
For expanding \((X,T)\in\mathcal D\), every \(\alpha\)-Hölder function
\(f:X\to\mathbb R\) has an \(\alpha\)-Hölder revelation, for every
\(\alpha\in(0,1]\). The preceding sentence identifies an \(\alpha\)-Hölder
function for \(d\) with a Lipschitz function for the metric
\(d_\alpha(x,y)=d(x,y)^\alpha\).

Using that metric conversion and the p. 2 Lipschitz seminorm, the regularity
condition can equivalently be written as the existence of a finite constant
\(H\ge0\) such that
\(|f(x)-f(y)|\le H d(x,y)^\alpha\) for all \(x,y\in X\).
This is a notation expansion of the source's definitions, not an added result.

**Unresolved expansion and regularity conventions.** The p. 11 discussion calls
\(\lambda>1\) an expanding constant when
\(d(Tz,Tz')\ge\lambda d(z,z')\) for all sufficiently close \(z,z'\).
It also uses inverse branches. The selected statement does not give a separate
full definition specifying their domains, existence or any surjectivity
convention. This account therefore retains *expanding* as the survey's
hypothesis; the isolated metric inequality is not certified as its complete
replacement. No inspected external reference supplies the missing convention.

Theorem 6.2 says “Lipschitz revelation,” hence refers to \(\psi\) under
Definition 5.2. The p. 11 proof discussion also states the goal of showing that
\(\varphi\) is Lipschitz. These are different functions. The claimed regularity
has not been proof-verified, and its precise terminology remains unresolved in
this account. The source's proof begins on p. 11 and is not verified. The
maximum and support consequences, whenever a revelation is available, have the
scope of Proposition 5.3 above.

## Admissibility ledger for the L143 citation

The admitted consumer paragraph requests a component notion over an ingredient
dialect stable under “mu” and a coboundary-style annihilation argument for
components unable to encode the sign of \(b\). It supplies none of the
following object identifications or hypotheses. This is a comparison with that
paragraph, not an assessment of unread parts of the consumer.

| Proposed use | Source assertion and hypotheses | Missing bridge in the paragraph |
| --- | --- | --- |
| Additive coboundary | \(\psi=\varphi-\varphi\circ T\), \(\varphi\in C(X)\), for compact metric \(X\) and continuous \(T\). Its integral is zero for each \(\mu\in\mathcal M_T\). | Define \(X,d,T\) and the topology; identify the component with a real continuous function and produce the stated transfer function. |
| Annihilation of invariant integrals, (4) | \(\psi\in C(X)\) and \(\int\psi\,d\mu=0\) for every invariant Borel probability measure. This is weaker data than presenting a coboundary representation; no general converse is imported. | Identify a nonempty family \(\mathcal M_T\) and the relevant integrals. The consumer's “mu” is not identified with an invariant measure. Explain why these integral equalities would control its component/sign question. |
| Subaction inequality | A revealed coboundary correction obeys \(f+\varphi-\varphi\circ T\le\beta(f)\), with maximizing supports in the equality set. | Supply a real continuous potential, the invariant-measure optimization problem and a revelation; relate its support conclusion to the proposed component calculus. A one-sided bound alone is not the requested sign-annihilation conclusion. |
| Existence via Theorem 6.2 or Corollary 6.3 | The additional expanding-map hypothesis and Lipschitz or \(\alpha\)-Hölder potential, \(0<\alpha\le1\), with the source-convention qualification above. | Establish these dynamical and regularity hypotheses for actual consumer objects. A named citation supplies neither expansion nor the missing full convention. |
| Component/sign annihilation | No selected source statement asserts that a certificate component cannot encode the sign of \(b\). | Define components, their stability, sign encoding and the implication from a coboundary, integral identity or support restriction to that target. This application argument remains open. |

The p. 10 Livsic discussion does not close the converse gap: it says the system
must be suitably hyperbolic and the function suitably regular, and points to
[109,99,138]. It is contextual prose, not a fully specified converse theorem
extracted here. Nor does vanishing of all invariant integrals identify a
certificate component or establish its inability to encode a sign.

## External dependencies and remaining source limits

The following entries were identified in the survey's own bibliography, not
read as separate sources. They supply provenance and proof pointers only.

| Survey reference and bibliography page | Work as identified by the survey | Role and unresolved access |
| --- | --- | --- |
| [86], p. 23 | O. Jenkinson, *Ergodic optimization*, Discrete & Continuous Dynamical Systems 15 (2006), 197–224. | Proposition 2.2 and Proposition 2.4 are the survey's proof pointers for its Propositions 2.2–2.3. Underlying text uninspected. |
| [30], p. 21 | T. Bousch, *Le lemme de Mañé-Conze-Guivarc'h pour les systèmes amphi-dynamiques rectifiables*, Annales de la Faculté des Sciences de Toulouse, Mathématiques 20 (2011), 1–14. | Cited parent result for Theorem 6.2; neither its full hypotheses nor its proof has been inspected. |
| [26], p. 21; [51]–[52], p. 22; [144], p. 25 | Bousch, *Le poisson n'a pas d'arêtes* (2000); Contreras, Lopes and Thieullen, *Lyapunov minimizing measures for expanding maps of the circle* (2001); Conze and Guivarc'h, *Croissance des sommes ergodiques*, manuscript circa 1993; Savchenko, *Homological inequalities for finite topological Markov chains* (1999). | Earlier versions cited on p. 10. Their results and edition details have not been independently reconstructed or checked. |
| [117]–[118], p. 24 | R. Mañé, *On the minimizing measures of Lagrangian dynamical systems* (1992); *Generic properties and problems of minimizing measures of Lagrangian systems* (1996). | Historical parallels mentioned on p. 10, not a verified transfer from flows to the present map setting. |
| [27], p. 21; [124], p. 25 | Bousch, *La condition de Walters* (2001); I. D. Morris, *A sufficient condition for the subordination principle in ergodic optimization* (2007). | References in the subordination paragraph after Proposition 5.3; separate texts uninspected. |

Other background references, including [94] for the noncompact warning and
[109,99,138] for the contextual Livsic discussion, remain uninspected. This
account does not import their theorems or full hypothesis lists. No alternate
edition or erratum has been compared. The substantive unresolved source issue
for applying Theorem 6.2/Corollary 6.3 is the complete expanding-map and
regularity convention; the invariant-measure notation and nonempty-set
qualifications are stated explicitly above.

## Reading and source map

| Printed / file pages | Clauses studied and compared with page images | Coverage boundary |
| --- | --- | --- |
| 1 | Title, author, arXiv strip; Introduction (1), maximum-average definition and attainment sentence. | Abstract and model-problem continuation are context only. |
| 2–3 | §2 setting and norms; Definition 2.1; adjacent minimum notation; Propositions 2.2–2.3; noncompact warning. | Theorem 2.4 and other settings are not extracted. |
| 8–9 | Definitions 5.1–5.2, (4)–(5), coboundary definition, footnote 8, Proposition 5.3 and following subordination paragraph. | Earlier thermodynamic context, examples and bilateral-revelation discussion are not extracted. |
| 10 | Theorem 6.1's schematic role; historical attribution; Theorem 6.2, Corollary 6.3 and metric conversion; footnote 9. | Theorem 5.5 and proof-history narrative are not checked results here; expansion remains qualified. |
| 11 | Stated formula (6), normalization and inequality (7); stated transfer-function regularity goal and expanding-constant clause. | Surrounding proof was visible as page context; its derivations and construction were not verified. |
| 21–25 | Bibliography entries [26,27,30,51,52,86,117,118,124,144]. | Entries only; no reading of the referenced works. |

Full page context was available for these twelve pages, of which seven contain
the selected substantive clauses and five the selected bibliography entries.
Keyword navigation through the 26-page holding is not reading coverage of its
other statements. Neither source reading nor the prospective consumer link
establishes an invariant-measure model for Collatz or closes the L143 bridge.
