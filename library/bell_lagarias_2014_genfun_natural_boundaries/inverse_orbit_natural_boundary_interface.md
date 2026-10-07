---
name: bell_lagarias_2014_genfun_natural_boundaries/inverse_orbit_natural_boundary_interface
desc: |
  Bell–Lagarias Theorems 1.1–1.4: inverse-orbit rationality, natural
  boundaries, exact exceptional-target qualifications, and the missing
  bridge to a forward value-set indicator.
tags: []
sources: []
created: 2026-09-14T20:20:05Z
updated: 2026-10-07T19:58:04Z
---

# bell_lagarias_2014_genfun_natural_boundaries/inverse_orbit_natural_boundary_interface

***

Bell and Lagarias characterize rational generating functions of finite unions
of backward orbits and obtain natural boundaries for almost every positive
inverse target, in the precise cofinite sense of Theorem 1.4 below. These
results concern the inverse sets defined here. The comparison with a forward
value-set indicator records the hypotheses still needed to transfer them.

Source: Jason P. Bell and Jeffrey C. Lagarias, *3x+1 Inverse Orbit Generating
Functions Almost Always Have Natural Boundaries*,
[held PDF](bell_lagarias_2014_genfun_natural_boundaries.pdf),
[arXiv:1408.6884v1](https://arxiv.org/abs/1408.6884v1). The first-page strip
is dated 28 August 2014; the internal date line is 22 August 2014, v4.3.
Both identify the same held file. It has 15 physical pages; all page numbers
below are one-based **file pages**, not journal pagination. Printed page
number 1 is visible on the first page. The
[source card](_index.md) retains the separate bibliographic and Section 7
coverage records.

**Standing:** claims checked, author-recorded, for the statements and
definitions expressly listed in the coverage table below. The account was
compared clause by clause with the held page images. Source proofs have not
been verified, and this is not an independent statement-fidelity assessment
or a proof of a forward-orbit application.

## Definitions: map, orbits, and coefficients

The source takes an integer $k\equiv\pm1\pmod 6$ and defines the map on
integers by (1.3), file p. 2:

$$
T_k:\mathbb Z\longrightarrow\mathbb Z,\qquad
T_k(n)=
\begin{cases}
(3n+k)/2,&n\text{ odd},\\
n/2,&n\text{ even}.
\end{cases}
$$

Here $k$ may be negative; $k=0$ is excluded. There is no coprimality
restriction on the starting integer or inverse target in the following
orbit definitions. Write $T_k^{\circ j}$ for $j$ iterations, with
$T_k^{\circ0}$ the identity. For $m\in\mathbb Z$, the source's unnumbered
definitions on file p. 2 are

$$
\mathcal O_k^+(m)=\{T_k^{\circ j}(m):j\ge0\},\qquad
\mathcal O_k^-(m)=\{n\in\mathbb Z:
T_k^{\circ j}(n)=m\text{ for some }j\ge0\}.
$$

Thus an inverse target belongs to its own backward orbit. These are sets:
a value is counted once regardless of multiple hitting times. With
$\mathbb N^+=\{1,2,3,\ldots\}$, equation (1.5), file p. 2, defines

$$
f_{k,m}(z)=\sum_{n\in\mathcal O_k^-(m)\cap\mathbb N^+}z^n.
$$

The exponent is a positive integer **value**, not a backward depth. Its
coefficient is the membership indicator, either 0 or 1; the constant
coefficient is 0. Equation (1.5) allows every integer $m$, while
Theorems 1.2–1.4 below concern $m\ge1$.

The positive intersection is essential. The source discusses the full
integer dynamics on file pp. 2–3 and explains after Theorem 1.4 on file p. 4
that general $k$ can have orbits containing both signs. For the domain
convention in this account, its wording about positive integers in
Theorem 1.4 is read together with (1.5): integer dynamics,
positive targets, and positive exponents. This clarification does not add
an assertion that every such $T_k$ preserves $\mathbb N^+$. For $k=\pm1$,
the source does state that positive and negative integers are separately
invariant under forward and backward iteration. In particular, $f_{1,m}=f_{-1,m}=0$ for $m\le-1$
(file p. 3). Its footnote 1 there gives $\mathcal O_k^-(0)=\{0\}$, so
(1.5) also gives $f_{k,0}=0$.

The natural-boundary conclusions concern analytic continuation from the
open unit disk. The source states that (1.5) is holomorphic on $|z|<1$.
The following radius bookkeeping is a direct consequence of the
definition: a finite positive support gives a polynomial with radius of convergence $+\infty$ (including
the zero function), whereas an infinite 0/1 support gives radius exactly 1.
For $m\ge1$, all distinct values $2^j m$, $j\ge0$, belong to
$\mathcal O_k^-(m)$ by the even branch, so $f_{k,m}$ has radius exactly 1.
One should therefore distinguish the positive-target family from arbitrary
integer targets, for which the radius need not equal 1. The same
finite/infinite-support distinction applies to the union series below.

In the conditional statement for $k=1$, the **3x+1 conjecture** is the
source's assertion that every positive integer under $T_1$ eventually
enters the cycle $\{1,2\}$ (file p. 1, following (1.1)). Equivalently,
$1\in\mathcal O_1^+(m)$ for every $m\ge1$, or
$\mathcal O_1^-(1)=\mathbb N^+$ (file p. 2). This condition is not
discharged here.

## Theorem 1.1: rationality of a finite backward union

**Source:** file p. 3, Theorem 1.1, including its final sentence.
Fix an integer $k\equiv\pm1\pmod6$ and a finite collection of integer
targets $m_1,\ldots,m_\ell$. Set

$$
S=\bigcup_{i=1}^{\ell}\mathcal O_k^-(m_i),\qquad
g(z)=\sum_{n\in S\cap\mathbb N^+}z^n.
$$

The following two conditions are equivalent:

1. $g(z)$ is a rational function of $z$.
2. There are a set $X$ of residue classes modulo $|k|$ and a positive integer
   $k_0$ such that the coefficients of $g(z)$ agree, for every $n\ge k_0$,
   with those of the rational function $h(z)$ displayed below.

$$
h(z)=\sum_{\substack{n>0\\n\bmod |k|\in X}}z^n
=\sum_{\substack{1\le a\le |k|\\a\bmod |k|\in X}}
\frac{z^a}{1-z^{|k|}}.
$$

Equivalently in condition (2), for every integer $n\ge k_0$,
$n\in S$ if and only if $n\bmod |k|\in X$. The difference $g-h$ is a
polynomial of degree at most $k_0-1$. If the equivalent conditions hold,
$X$ is closed under both maps $r\mapsto2r$ and $r\mapsto3r$ on residue
classes modulo $|k|$.

The representative range $1\le a\le|k|$ includes the zero class through
$a=|k|$, consistent with the strictly positive exponents. The statement does
not require $X$ to be nonempty. The modulus is specifically $|k|$, and
$k_0$ is a separate threshold. The series is the indicator of a **set union**;
a sum of the individual $f_{k,m_i}$ would count overlaps more than once.

**Proof pointer and dependencies:** section 3; the source's file p. 4
identifies Skolem–Mahler–Lech and the preceding backward-orbit trichotomy
as proof inputs. The contents paragraph on file p. 5 confirms this pointer.
Those arguments are not assessed here.

## Theorem 1.2: the four conditional targets for k=1

**Source:** file p. 4, Theorem 1.2, parts (1) and (2).
For $T_1$ on the positive integers and $m\ge1$:

1. If $m\notin\{1,2,4,8\}$, the unit circle $|z|=1$ is a natural
   boundary to analytic continuation of $f_{1,m}(z)$. This part is
   unconditional.
2. If the 3x+1 conjecture is true, then for each $m\in\{1,2,4,8\}$,
   $f_{1,m}(z)$ analytically continues to a rational function of $z$.
   If the conjecture is false, each of these four functions has the unit
   circle as a natural boundary to analytic continuation.

The possible exceptions in part (1) are the four specified **inverse
targets**. The conjectural qualification concerns their rationality; it does
not qualify the natural-boundary conclusion for all other positive targets.

**Proof pointer:** section 4, using the Pólya–Carlson theorem recalled in
section 2; stated on file p. 4. No source proof is verified here.

## Theorem 1.3: every positive target for k=-1

**Source:** file p. 4, Theorem 1.3.
For $T_{-1}$ on $\mathbb N^+$ and every $m\ge1$,

$$
f_{-1,m}(z)=\sum_{n\in\mathcal O_{-1}^-(m)}z^n
$$

has the unit circle $|z|=1$ as a natural boundary to analytic continuation.
The source asserts this unconditionally. Here the positive intersection
can be omitted because the backward orbit of a positive target stays
positive for $k=-1$.

**Proof pointer:** section 4, with the recalled Pólya–Carlson theorem,
as stated on file p. 4; proof unverified here.

## Theorem 1.4: finitely many possible exceptions for each k

**Source:** file p. 4, Theorem 1.4, using (1.5).
For each integer $k\equiv\pm1\pmod6$, all but finitely many positive
starting values $m\ge1$ have the property that $f_{k,m}(z)$ has the unit
circle $|z|=1$ as a natural boundary to analytic continuation.

To make the quantifiers explicit, the statement supplies, for each such
fixed $k$, a finite set $E_k^+\subset\mathbb N^+$ such that every
$m\in\mathbb N^+\setminus E_k^+$ has that natural boundary.
The superscript $+$ here is explanatory notation for the positive-target
exception set. The theorem does not assert a single set valid uniformly
for all $k$, give an explicit bound or list, or classify the functions at
members of a chosen exceptional set as rational. Thus “almost all” here
means all but finitely many positive targets for each fixed map parameter.

**Proof pointer:** section 5, as stated on file pp. 4–5; proof unverified
here. The source discusses effectivity separately (section 1.3, file p. 5);
the algorithm it points to in section 5 is not extracted here.

## Recalled Theorem 2.2: the shared analytic dichotomy

**Source:** file p. 6, section 2.2, Theorem 2.2 (Pólya–Carlson).
If $F(z)=\sum_{j=0}^{\infty}a_jz^j$ has integer coefficients and radius
of convergence **exactly** 1, exactly one of the following holds:

1. The circle $|z|=1$ is a natural boundary to analytic continuation of $F$.
2. $F$ analytically continues to a rational function of the form
   $P(z)/(1-z^q)^r$, where $P\in\mathbb Z[z]$ and $q,r$ are positive
   integers.

The letters $j,q,r$ replace the source's summation index $n$ and denominator
parameters $m,n$ to avoid collision with orbit parameters. This is the
source's recalled statement, not an independently verified proof or a
separate corpus theorem. Its hypotheses alone give a dichotomy; the
inverse-orbit hypotheses are what the main results use to specify a branch.

## Forward-versus-inverse object dictionary

For comparison only, equation (7.2) on file p. 14 defines

$$
h_{k,n}(w)=\sum_{j=0}^{\infty}T_k^{\circ j}(n)w^j.
$$

Here $j$ replaces the source's summation index $m$. The introducing prose
attributes this forward-series construction for fixed $n\ge1$ and $k=1$;
the displayed notation uses $T_k$. It says the series encodes the complete
sequence of forward iterates, has integer coefficients, and has radius not
known in general. Only this definition and radius statement are used here.
The Section 7 open problem and the existing L172 account are not
re-extracted or re-examined.

The comparison consumer is
[[../wiki/research/g2_divergence/gf/pinning_package_l180/doors/ap_dichotomy_indicator/_index|L180's forward-indicator dichotomy paragraph]],
headed "The dichotomy (proved; _proof.md Remark I)", which describes
$\chi_O$ as the indicator series of a divergent orbit's value set $O$,
asserts radius exactly 1, and states a rational versus natural-boundary
dichotomy. The comparison is limited to that paragraph;
its proof and surrounding consumer definitions are not assessed.

| Object | Exponent records | Coefficient records | Scope of the comparison |
| --- | --- | --- | --- |
| $f_{k,m}$, (1.5) | Positive integer value | Membership in the complete inverse set of target $m$ | Main inverse theorems apply with their stated parameters. |
| $g$, Theorem 1.1 | Positive integer value | Membership in a finite union of complete backward orbits | Union has no multiplicity. |
| $h_{k,n}$, (7.2) | Forward iteration time | Value of the corresponding iterate | Integer coefficients; no general radius-1 assertion in the defining passage. |
| Consumer $\chi_O$ | Integer value | Membership in the forward orbit's value set | Indicator description and radius 1 are consumer-attributed; no inverse-set identification is provided in the paragraph. |

The $h$ appearing in Theorem 1.1 is its residue-class rational function,
not the forward series $h_{k,n}$ of (7.2).

## Source-use and hypothesis matrix

| Source hypothesis or conclusion | What the consumer paragraph supplies | Missing premise or limit on transfer |
| --- | --- | --- |
| Exact integer map $T_k$ with $k\equiv\pm1\pmod6$ | An orbit is named; its map formula and parameter range are not given there. | Identify the map convention and admissible parameters before any use of the inverse theorems. |
| A complete backward orbit, or a finite union of such orbits under one fixed $T_k$ | A forward orbit value set $O$. | An equality of the relevant positive supports with such a backward union, or a separately justified transfer theorem, is required. |
| Indicator coefficients from (1.5) or Theorem 1.1 | $\chi_O$ is called an indicator. | Shared 0/1 coefficients do not identify the underlying forward and inverse sets. |
| Positive exponents and the positive-target restrictions of Theorems 1.2–1.4 | No further domain or map definition in the paragraph. | Preserve the positive intersection in (1.5), and establish the appropriate target domain; general signed dynamics cannot be treated as positive-invariant. |
| Integer coefficients and exact radius 1 in Theorem 2.2 | The paragraph expressly asserts radius 1 and invokes Pólya–Carlson. | This describes a common analytic dichotomy, conditional on the consumer's asserted premises; it does not decide which branch occurs. |
| Theorem 1.1's tail union of residue classes modulo $\lvert k\rvert$, closed under multiplication by 2 and 3 | A parenthetical equivalence involving eventual containment of a full arithmetic progression. | The special modulus and closure require the backward-union hypothesis. They do not establish or refute the consumer's AP equivalence or exclude its rational branch. |
| Theorem 1.2's four possible exceptional targets and its Collatz condition | No identification with an inverse target or a conditional application. | Do not assign these four exceptions to forward indicators or discharge the conjectural condition by analogy. |
| All positive targets for $k=-1$; cofinitely many positive targets for each fixed admissible $k$ | No corresponding family of backward sets. | Neither quantifier classifies forward indicators or their exceptional starting points. |
| Forward sequence $h_{k,n}$ in (7.2) | Forward value-set indicator $\chi_O$. | Sequence coefficients and value-membership coefficients are different; a radius assertion for one is not supplied for the other. |

No forward-orbit natural-boundary conclusion or arithmetic-progression
exclusion follows from this comparison. It records an unresolved object
identification/transfer obligation, not a new result about L180. The
consumer's own dichotomy and AP parenthesis remain attributed to that
paragraph, with their proof outside this account.

## Reading coverage and remaining source limits

| Held location | Coverage |
| --- | --- |
| File p. 1 | Title, version/date strip, (1.1), and the positive-integer Collatz condition read. Abstract is overview only. |
| File p. 2 | (1.3), unnumbered forward/backward definitions, (1.5), admissible integer parameters, and positive-support convention checked. |
| File p. 3 | Sign qualifications, zero-orbit footnote, and complete Theorem 1.1 including residue-class closure checked. |
| File p. 4 | Complete Theorems 1.2–1.4, including both conditional alternatives for the four targets, plus surrounding domain and proof-pointer prose checked. |
| File p. 5 | Effectivity and contents paragraphs read for context and section pointers. No algorithm assessed. |
| File p. 6 | Recalled Theorem 2.2 checked. Neighboring Theorems 2.1 and 2.3 are not extracted. |
| File p. 14 | (7.2) and its defining/radius prose checked for the object dictionary only. |

The selected main statements and explicit definitions above have no unresolved
transcription gap in this account. The following limits remain:

- Proofs of Theorems 1.1–1.4 and the recalled analytic results have not been
  verified. The complete Skolem–Mahler–Lech statement (Theorem 2.3, beginning
  on file p. 6 and continuing on p. 7) is not extracted; it is named only as
  a source-reported proof dependency of Theorem 1.1.
- The general exceptional set is not explicitly determined here. Section 5's
  algorithmic discussion and section 6's supplementary conditional results
  are not extracted. Theorem 1.4's finiteness assertion is retained at its
  stated positive-target scope.
- Full-page displays of file pp. 1–6 exposed neighboring context, including
  Theorem 2.1 and the beginning of Theorem 2.3. Such exposure is not additional
  claims-checked coverage. File p. 14 was inspected through definition-region
  crops; the later open-problem discussion was not studied.
- No other edition, external reference, consumer proof, or prior verification
  record was used. The existing Section 7/L172 coverage remains the separate
  record on the source card. The forward-indicator transfer remains open.
