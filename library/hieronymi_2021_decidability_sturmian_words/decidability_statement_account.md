---
name: hieronymi_2021_decidability_sturmian_words/decidability_statement_account
desc: |
  Theorem A: decidability of the common first-order theories of Sturmian
  word structures, with the explicit signatures and parameter conventions.
tags: []
sources: []
created: 2026-09-14T00:00:00Z
updated: 2026-10-07T11:54:44Z
---

# hieronymi_2021_decidability_sturmian_words/decidability_statement_account

***

This is an author-recorded statement account of **Theorem A**, not a proof
verification. The [source card](_index.md) records the holding and prospective
corpus hooks. The primary is the held [*Decidability for Sturmian words*](hieronymi_2021_decidability_sturmian_words.pdf)
by Philipp Hieronymi, Dun Ma, Reed Oei, Luke Schaeffer, Chris Schulz and Jeffrey
Shallit. Its visible title page identifies *Logical Methods in Computer Science*
20(3) (2024), pp. 12:1–12:38, DOI `10.46298/LMCS-20(3:12)2024`, submitted
August 31, 2022 and published August 5, 2024.

All file-page numbers below are one-based in that 38-page holding. File page 1
is the article's opening page; the journal strip gives the article pagination,
but there is no standalone 12:1 folio on that page. File pages 2–5 visibly carry
12:2–12:5. On printed 12:5, the source calls itself an extended version of the
paper [HMO+22] presented at CSL 2022. The card's arXiv:2102.08207 is a
bibliographic association; no arXiv version suffix or equality of journal and
preprint text is established here.

## Literal statement and its explicit definitions

**Theorem A** (printed 12:3, file page 3):

> The first-order logical theories $\mathrm{FO}(\mathcal K_{\mathrm{sturmian}})$ and
> $\mathrm{FO}(\mathcal K_{\mathrm{char}})$ are decidable.

The theorem's footnote 2 defines the first-order logical theory of a class:
for a signature $\mathcal L_0$ and a class $\mathcal K$ of
$\mathcal L_0$-structures, $\mathrm{FO}(\mathcal K)$ consists of the
$\mathcal L_0$-sentences that hold in **every** structure of $\mathcal K$.
The sentence above has no additional printed hypothesis or exception;
its classes and their restrictions are defined immediately before it.

On printed 12:2 (file page 2), the source first lets $\alpha,\rho\in\mathbb R$
with $\alpha$ irrational and defines its **Sturmian word with slope $\alpha$
and intercept $\rho$** as the infinite word over $\{0,1\}$

$$
c_{\alpha,\rho}=c_{\alpha,\rho}(1)c_{\alpha,\rho}(2)\cdots
$$

whose letters are given, for every $n\in\mathbb N$, by

$$
c_{\alpha,\rho}(n)
=\lfloor\alpha(n+1)+\rho\rfloor
-\lfloor\alpha n+\rho\rfloor-\lfloor\alpha\rfloor.
$$

When $\rho=0$, the source calls $c_{\alpha,0}$ the **characteristic word of slope
$\alpha$**. It explicitly regards $c_{\alpha,\rho}$ as a function from
$\mathbb N$ to $\{0,1\}$. The displayed word begins at position 1, while the
formula is stated for every $n\in\mathbb N$; both conventions are retained here.
The opening notation of Section 2 (printed 12:5, file page 5) uses
$i,j,k,\ell,m,n$ for natural numbers and writes $w_i$ for the $i$-th letter and
$w|_n$ for $w_1\cdots w_n$. These passages do not separately enumerate the set
$\mathbb N$; the structure below explicitly includes the constants 0 and 1.

The source defines $\mathcal L$ to be the signature of
$\mathrm{FO}(\mathbb N,<,+,0,1)$ and $\mathcal L_c$ to extend it by **one unary
function symbol $c$**. Thus its displayed signature has order, addition, the
constants 0 and 1, and that unary function. Footnote 1 explains that
“signature” is often called “language” in model theory, while the paper also
uses “language” for a set of words. The word symbol here is a function, not an
extra predicate or a symbol taking a slope argument.

For each slope and intercept, the source defines the $\mathcal L_c$-structure

$$
\mathcal N_{\alpha,\rho}
=(\mathbb N,<,+,0,1,n\mapsto c_{\alpha,\rho}(n)).
$$

It then sets

$$
\begin{aligned}
\mathrm{Irr}&:=(0,1)\setminus\mathbb Q,\\
\mathcal K_{\mathrm{sturmian}}
&:=\{\mathcal N_{\alpha,\rho}:\alpha\in\mathrm{Irr},\ \rho\in\mathbb R\},\\
\mathcal K_{\mathrm{char}}
&:=\{\mathcal N_{\alpha,0}:\alpha\in\mathrm{Irr}\}.
\end{aligned}
$$

The general word definition permits any irrational real slope. The classes
in Theorem A use only irrational slopes strictly between 0 and 1: rational
slopes and both endpoints are excluded. The intercept is unrestricted in
$\mathcal K_{\mathrm{sturmian}}$ and is fixed at 0 in
$\mathcal K_{\mathrm{char}}$. The general formula above retains the printed
$-\lfloor\alpha\rfloor$ term.

## Quantifiers and effectiveness: what is being decided

By the displayed structure and footnote-2 definition, the input is an
$\mathcal L_c$-sentence with ordinary first-order quantifiers ranging over
$\mathbb N$. Its order, addition and word evaluations concern that domain.
The parameters $\alpha$ and $\rho$ are fixed in each member structure; they are
not extra variables of $\mathcal L_c$. Membership in the common theory asks
whether the sentence holds in every structure of the specified class. Thus the
universality over slopes and intercepts here comes from the definition of the
class theory, rather than from real-slope quantifiers inside the input sentence.
There is no additional restriction in the printed theorem to an existential
or universal fragment of first-order logic.

The paragraph immediately after Theorem A (printed 12:3) distinguishes this
from individual theories. It attributes decidability of
$\mathrm{FO}(\mathcal N_{\alpha,0})$ for quadratic irrational $\alpha$ to [HT18],
and states that if the continued fraction of $\alpha$ is not computable, then
$\mathrm{FO}(\mathcal N_{\alpha,0})$ is undecidable. Footnote 3 calls a real
number quadratic when it is a root of a quadratic equation with integer
coefficients. These are introductory source assertions, not independently
checked results or exceptions to Theorem A. In particular, the common-theory
statement does not promise a decision procedure for every fixed irrational
slope. It also does not restrict its classes to computable or quadratic slopes.

The abstract (file page 1) describes the single-word expansions as “uniformly
$\omega$-automatic” and says that decidability of the theory of the class is
deduced from this. This is an introductory description of the method. Theorem
A itself states decidability of the two sets of sentences; it does not specify
an input encoding of a real slope, an oracle, a running-time bound or a
nonuniform choice. No Ostrowski representation, automaton or Pecan instruction
occurs in its statement or in the explicit definitions above. Their
constructions and correctness are not extracted here. In particular, the
abstract's terminology is not used here to assert ordinary
$\omega$-automaticity or decidability of every individual fixed-slope structure.

The separate slope-quantification statement is **Theorem C**, whose literal
conclusion is that $\mathrm{FO}(\mathcal M)$ is decidable (printed 12:4, file
page 4). It concerns a different structure, defined across printed 12:3–12:4:
$\mathcal L_m$ is the signature of $(\mathbb R,<,+,\mathbb Z)$, with a unary
predicate for $\mathbb Z$, and $\mathcal L_{m,a}$ adds another unary predicate.
For $\alpha\in\mathbb R_{>0}$, $\mathcal R_\alpha=(\mathbb R,<,+,\mathbb Z,\alpha\mathbb Z)$.
For each $\mathcal L_{m,a}$-sentence $\varphi$, the source sets
$M_\varphi=\{\alpha\in\mathrm{Irr}:\mathcal R_\alpha\models\varphi\}$, and
$\mathrm{Irr}_{\mathrm{quad}}$ is the set of quadratic irrational reals in
$\mathrm{Irr}$. Its $\mathcal M$ is the expansion of $(\mathrm{Irr},<)$ by
predicates for all these $M_\varphi$ and constants for every
$q\in\mathrm{Irr}_{\mathrm{quad}}$. The domain for first-order quantification
in this separate structure is $\mathrm{Irr}$; the formulas indexing its
predicates are sentences about the real-domain structures
$\mathcal R_\alpha$. This identifies the scope of the source's broader
slope-quantification result, without identifying its signature with
$\mathcal L_c$ or supplying an interpretation between the structures. The
canonical result extracted on this page remains Theorem A.

## Coverage and unresolved inputs

**Read status: claims checked for Theorem A and its explicit statement
definitions**, by author comparison with the held page images. Coverage is the
unnumbered word, signature, structure and class definitions on 12:2, Theorem A
and footnote 2 on 12:3, the immediately following fixed-slope qualification and
footnote 3, and the opening natural-number/word-index notation on 12:5. The
identity and abstract on file page 1, the extended-version sentence on 12:5,
and the different signatures, domains and Theorem C sentence on 12:3–12:4 were
read for the limited qualifications stated above.

No missing external definition is identified for the literal Theorem A
statement. This is not a claim that its proof dependencies are covered. The
abstract names the general Ostrowski adder of Baranwal, Schaeffer and Shallit;
the external paper supplying that adder is not an input to this account.
Neither that construction nor the algorithms, encodings, further decidability
generalizations or Pecan demonstrations have been assessed. The fixed-slope
reference [HT18] and the earlier CSL paper [HMO+22] likewise remain unexamined
external references. An arXiv edition comparison remains unresolved.

The source's introductory implication outline from Theorem B to Theorem A is
on printed 12:4 (file page 4); this is a proof pointer only. No proof argument
is followed or verified here. Incidental display of surrounding introductory
and preliminary text is not additional statement coverage. This account
records no independent verification or corpus claim tier.

The existing citation at [[../wiki/theory/models_computation/L68_congruence_covering_partition/_index|L68's prospective literature hook]]
identifies this holding as a prospective input, not grounding consumed by that
page. No implication to a survivor growth law, corner-word regularity or a
finite automaton for a corpus language is established here. A use of Theorem A
would still need an explicit formulation in its signature and a justified
connection to the intended corpus assertion; this account supplies neither
that application nor a repair of another source account.
