---
name: library/corvaja_zannier_2005_height_sunit_points/corollary_1
desc: |
  Corollary 1 in the held 2004 arXiv version: literal height statement,
  reformulation (1.3), and an explicit map of supplied and missing conventions.
tags: []
sources: []
created: 2026-09-13T00:00:00Z
updated: 2026-09-13T19:28:50Z
---

# library/corvaja_zannier_2005_height_sunit_points/corollary_1

***

This is a literal source account with explicit definition gaps. The statements
and definitions below have been compared by the author with the selected page
images. That comparison does not establish definition closure, verify a source
proof, or provide an independent source-fidelity verdict.

## Source and locations

Pietro Corvaja and Umberto Zannier, *A lower bound for the height of a rational
function at S-unit points*, **arXiv:math/0311030v2, 22 April 2004**, in the
[held PDF](corvaja_zannier_2005_height_sunit_points.pdf). The title, authors and
version stamp appear on file page 1, printed page 1. The holding has 18 file
pages. The [source card](_index.md) retains the publication citation
*Monatsh. Math.* 144 (2005), 203–224; this account does not compare the journal
edition or another version.

Corollary 1 and reformulation (1.3) are on **file page 2, printed page 2**.
The selected Gamma antecedent and introductory group paragraph are on
file/printed page 1. The definitions used here are at the start of section 2,
before the Subspace Theorem, on file/printed page 3. Page numbers below refer
to these coinciding file and printed numbers.

## Literal statement and its antecedent

**Source cross-reference.** Corollary 1 begins “Let $\Gamma$ be as before.”
For this antecedent, the opening of Theorem 1 on page 1 supplies exactly:

> Let $\Gamma\subset\mathbf G_m^2(\overline{\mathbf Q})$ be a finitely
> generated group

Only that opening clause is used here; the remainder of Theorem 1 is unread.
The overbar in $\overline{\mathbf Q}$ is retained in the transcription.

**Source quotation, Corollary 1 (page 2).** Line wrapping and mathematical
fonts are normalized; the statement's wording and symbols are retained.

> Let $\Gamma$ be as before. Then for multiplicatively independent pairs
> $(u,v)\in\Gamma$ the height of the ratio $(u-1)/(v-1)$ verifies the
> asymptotic equivalence, as $\max\{h(u),h(v)\}\to\infty$:

The source's unnumbered display is

$$
h((u-1)/(v-1))\sim h(1:u:v).
$$

**Author explanation of the stated scope.** The source specifies $\Gamma$
first, restricts the pairs to multiplicatively independent $(u,v)\in\Gamma$,
and gives the limiting direction $\max\{h(u),h(v)\}\to\infty$. It calls the
relation an asymptotic equivalence. This account retains that wording without
adding a definition of $\sim$, an independently derived ratio limit, or
additional boundary conventions. The literal corollary contains no separate
finite-exception clause; the explicit finite-exception wording occurs in the
following reformulation.

## Reformulation (1.3)

**Source quotation (page 2).** The sentence immediately following Corollary 1
introduces the display with exactly this qualification:

> Note that, as before, this is (essentially) equivalent to the upper bound

The source's display (1.3) is

$$
\sum_{\mu\in M_K}\log^-\max\{\lvert u-1\rvert_\mu,
                              \lvert v-1\rvert_\mu\}
> -\epsilon\cdot\max\{h(u),h(v)\}.
\tag{1.3}
$$

Its following sentence reads:

> valid for all $\epsilon$ and all multiplicatively independent pairs
> $(u,v)\in\Gamma$ apart a finite set depending on $\epsilon$ and $\Gamma$.

**Author explanation of the limitation.** The quotation preserves “upper
bound,” “(essentially),” the strict $>$ sign, and the stated dependence of the
finite set on $\epsilon$ and $\Gamma$. In this selected sentence the source
says “for all $\epsilon$” without an explicit range or sign condition. No
range is supplied here from excluded statements. No bound on the size of the
finite set, description of its elements, or claim that it is empty appears
in this sentence. The source's asserted relationship between (1.3) and the
corollary is reported, not independently derived. The second “as before” is
retained as a source cross-reference; its preceding argument is not developed
in this account.

## Explicit conventions in the selected text

The following paragraphs paraphrase or transcribe **explicit source text**.
They do not complete the missing definitions listed in the map below.

**Group context (page 1).** The selected introductory paragraph describes
$u,v$ as running along $S$-units in a number field for a finite set $S$, and
then says, equivalently, that $(u,v)$ may run through a finitely generated
group $\Gamma\subset\mathbf G_m^2(\overline{\mathbf Q})$. The same paragraph
states that a pair $(u,v)$ lies in some proper algebraic subgroup of
$\mathbf G_m^2$ if and only if $u,v$ are multiplicatively dependent. This is
reported source wording; no subgroup fact or elementary independence criterion
is proved or substituted here.

**Logarithms (section 2, page 3).** The source defines

$$
\log^+x:=\max\{0,\log x\},\qquad
\log^-x:=\min\{0,\log x\},\qquad x>0,
$$

and says that these functions are nondecreasing.

**Field and places (section 2, page 3).** The source declares $K$ a number
field, $M_K$ the set of places of $K$, and $M_0$ the subset of finite places.
For a finite subset $S\subset M_K$ containing all archimedean places, it
uses $O_S$ for the ring of $S$-integers and $O_S^\times$ for its group of
units ($S$-units). For a place $\mu\in M_K$, it denotes the corresponding
absolute value by $\lvert\cdot\rvert_\mu$, “normalized with respect to $K$,”
explained there as normalization such that the product formula holds.

**Scalar height (section 2, page 3).** The source writes the absolute Weil
height as

$$
H(x)=\exp(h(x))=\prod_\mu\max\{1,\lvert x\rvert_\mu\}.
$$

This is the source's displayed-in-prose equality; no additional logarithmic
identity is derived here.

**Affine-coordinate norm (section 2, page 3).** For
$\mathbf x=(x_1,\ldots,x_n)\in K^n$ and a place $\mu\in M_K$, the source puts

$$
\lvert\mathbf x\rvert_\mu=\max_i\lvert x_i\rvert_\mu.
$$

**Projective height (section 2, page 3).** For
$\mathbf x=(x_1:\cdots:x_n)\in\mathbf P_{n-1}(K)$, the source puts

$$
H(\mathbf x)=\prod_\mu\max\{\lvert x_1\rvert_\mu,\ldots,
                                  \lvert x_n\rvert_\mu\}
             =\prod_\mu\lvert\mathbf x\rvert_\mu.
$$

It specifies that in the last term the point is considered in $K^n$, calls
this the height of $\mathbf x$, and says it is well defined in view of the
product formula. These are source assertions, not proofs supplied by this
account. The projective formula is written with uppercase $H$.

## Definition map and unresolved closure

Here **explicit text** means a declaration or statement actually present in
the selected regions; **cross-reference** means wording that refers elsewhere;
**transcription** identifies notation without adding a definition; and
**absent/unresolved** names material not explicitly supplied by this reading.
A missing elementary definition does not make the source statement false; it
limits the definition closure of this account.

| Entry | Kind | Location and extent |
| --- | --- | --- |
| $\Gamma$ in “as before” | Cross-reference, with explicit antecedent | Corollary 1, p. 2, refers back to the opening clause of Theorem 1, p. 1: a finitely generated group $\Gamma\subset\mathbf G_m^2(\overline{\mathbf Q})$. No other Theorem 1 hypothesis or conclusion is extracted. |
| $\mathbf G_m^2(\overline{\mathbf Q})$ and elementary group terminology | Transcription; absent/unresolved definitions | The notation occurs on p. 1. The selected regions do not give elementary definitions of this group or of finite generation, subgroup, or proper algebraic subgroup. |
| $\overline{\mathbf Q}$ | Transcription; absent/unresolved prose definition | The overbar is visible on p. 1. The source card and consumer gloss it as the algebraic closure of $\mathbf Q$; that is their recorded explanation, not a prose definition supplied by these selected source regions. |
| Multiplicative independence/dependence | Explicit text; absent/unresolved elementary criterion | Corollary 1 restricts to independent pairs. The selected p. 1 paragraph states the proper-algebraic-subgroup relation reported above. It supplies no elementary integer-exponent definition of independence here. |
| $\sim$ and limiting convention | Explicit text; absent/unresolved symbol definition | Corollary 1 says “asymptotic equivalence” as $\max\{h(u),h(v)\}\to\infty$. The selected regions do not explicitly define $\sim$. |
| $\epsilon$ and exceptions in (1.3) | Explicit text; absent/unresolved parameter range | Page 2 says “for all $\epsilon$” and excludes a finite set depending on $\epsilon$ and $\Gamma$. It gives no explicit range for $\epsilon$ in that sentence. |
| The reformulation's “as before” | Cross-reference, unresolved here | Page 2 retains a backward reference in its “(essentially) equivalent” sentence. No preceding equivalence argument is imported or verified. |
| $K$, $M_K$, $M_0$, $S$, $O_S$, $O_S^\times$ | Explicit text; absent/unresolved elementary constructions and field choice | The p. 3 declarations are recorded above. Elementary definitions of number field, place and $S$-integer are not supplied there; neither is an explicit choice of $K$ for the corollary's $\Gamma$ in the selected regions. |
| Local absolute values and product formula | Explicit text; absent/unresolved numerical normalization formulas | Page 3 specifies normalization with respect to $K$ so that the product formula holds. It does not give individual numerical normalization formulas in these definitions. |
| $\log^+$ and $\log^-$ | Explicit text | The p. 3 formulas above have the stated domain $x>0$. No extension to zero is supplied here. |
| Scalar $H(x)$ and $h(x)$ | Explicit text | Page 3 gives $H(x)=\exp(h(x))$ and the scalar product formula above, in its number-field notation. |
| Affine-coordinate norm and projective $H(\mathbf x)$ | Explicit text | Page 3 gives the formulas above for $K^n$ and $\mathbf P_{n-1}(K)$, with its representative convention. The affine formula defines a local norm, not a separately stated global affine-vector height. |
| Lowercase projective $h(1:u:v)$ | Absent/unresolved | Corollary 1 uses it, but the selected definitions explicitly give uppercase projective $H$. They do not explicitly state a lowercase projective-height definition or a projective $H=\exp(h)$ convention. The scalar equality is not extended by inference. |
| Boundary of $(u-1)/(v-1)$ and logarithm arguments | Absent/unresolved | The selected corollary does not separately state $v\ne1$ or a convention for an undefined ratio. The logarithm definitions require positive arguments. No boundary exclusion is derived from independence here. |

## Consumer context and proof standing

The citation paragraph in
[[research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|L568's periodic-conductor lead]]
identifies Corollary 1's height form as the matching source shape and records
INCOMPLETE definition closure. That paragraph also identifies the claimed
absence of exceptional translates for independent pairs as **unverified
consumer reasoning**. It is neither accepted source wording here nor a bridge
established by this extraction. The paragraph's claimed reachable application
is not examined; this link supplies citation context only.

The [source card](_index.md) preserves the earlier INCOMPLETE source-fidelity
record about revision `dc4da98f50618f1db8372ddbd4421f532af498c5`. That record
is not a verdict on this result page. Its report and archives were not read
for this account. No mathematical standing of L568 is changed.

No detailed proof location for Corollary 1 is established from the deliberately
read regions. **Source proofs are unread and unverified.** Theorem 1 is used
only for its opening Gamma antecedent; its remaining statement, the Main
Theorem, the Subspace Theorem, Lemma 1, and proof material are separate unread
subjects.

## Author reading coverage

Only file/printed pages 1–3 of the held PDF were rendered and displayed for
this account. Deliberate source reading and author comparisons cover:

- Page 1: title, authors and edition stamp; the selected introductory Gamma
  and multiplicative-dependence paragraph; and only the opening Gamma clause
  of Theorem 1.
- Page 2: Corollary 1's wording and unnumbered display; the immediately
  following reformulation sentence, display (1.3), and finite-exception
  sentence, including its unchanged qualifications and parameter wording.
- Page 3: section 2's initial logarithm, field/place, local-absolute-value,
  scalar-height, affine-coordinate-norm and uppercase-projective-height
  definitions, ending before the Subspace Theorem.

Full-page displays incidentally exposed adjacent text: the abstract and other
introduction text and the rest of Theorem 1 on page 1; preceding commentary,
the Main Theorem and proof strategy on page 2; and continued strategy,
acknowledgments, the Subspace Theorem and Lemma 1 on page 3. These incidental
displays are not deliberate extraction or verification of those subjects.
Pages 4–18 were not rendered or read.

The authored source clauses and stated absences were compared with those
selected regions after writing. Consumer context was compared only with its
citation paragraph. This is an author comparison and gap inventory, with no
new whole-statement “claims checked” or independent-fidelity assertion while
the named definition gaps remain. It supplies no proof of the asymptotic
relation, the reformulation's equivalence, subgroup consequences, or a Collatz
application.
