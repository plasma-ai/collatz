---
name: library/hieronymi_terry_2014_ostrowski_addition_automata/addition_recognizability_statement_account
desc: |
  Theorem B and selected explicit definitions in the held Hieronymi–Terry
  arXiv v2 copy, with literal wording questions and unresolved prerequisites.
tags: []
sources: []
created: 2026-09-13T00:00:00Z
updated: 2026-09-13T19:28:50Z
---

# library/hieronymi_terry_2014_ostrowski_addition_automata/addition_recognizability_statement_account

This is the canonical account of **Theorem B** in Philipp Hieronymi and Alonza
Terry Jr., *Ostrowski numeration systems, addition and finite automata*. The
[[library/hieronymi_terry_2014_ostrowski_addition_automata/_index|source card]]
records the holding and the unexamined catalog context. The
[[library/hieronymi_terry_2014_ostrowski_addition_automata/hieronymi_terry_2014_ostrowski_addition_automata.pdf|held primary PDF]]
is the source of the statements below.

The file/printed page 1 strip reads
`arXiv:1407.7000v2 [math.LO] 8 Oct 2015`; the separate footer reads
`Date: October 15, 2018.` The footer says that a version of the paper will
appear in the *Notre Dame Journal of Formal Logic*. The source card's 2018
journal citation identifies an unexamined edition: no identity of text or
pagination is asserted. The held PDF has 17 file pages, 156617 bytes and SHA256
`443e1555be779f4e9ee58d073046ac4291dd3d6130aeade075cff5fe10f906fb`.

## Theorem B: literal statement, file/printed page 3

> **Theorem B.** Let $a$ is a quadratic. Then
> $\{(x,y,z)\in\mathbb N^3:x+y=z\}$ is $a$-recognizable.

The wording “Let $a$ is a quadratic.” is retained as printed. The recognizable
object is the displayed subset of $\mathbb N^3$. This account adds no base
restriction, reformulation, algorithmic conclusion or source-proof warrant to
that sentence. The explicit notation and definitions located below are kept
with their own source locations; their collection is not a claim that all
prerequisites have been resolved.

## Explicit representation notation, file/printed page 1

The selected introduction region defines a continued-fraction expansion
$[a_0;a_1,\ldots,a_k,\ldots]$ as an expression of the form

$$
a_0+\cfrac{1}{a_1+\cfrac{1}{a_2+\cfrac{1}{a_3+\cfrac{1}{\ddots}}}}.
$$

For a real number $a$, it calls $[a_0;a_1,\ldots,a_k,\ldots]$ the
continued-fraction expansion of $a$ if
$a=[a_0;a_1,\ldots,a_k,\ldots]$, with $a_0\in\mathbb Z$ and
$a_i\in\mathbb N_{>0}$ for $i>0$. It then lets $a$ be a real number with
continued-fraction expansion $[a_0;a_1,\ldots,a_k,\ldots]$ and introduces
the numeration system based on that expansion.

It sets $q_{-1}:=0$ and $q_0:=1$, and, for $k\geq0$, prints

$$
q_{k+1}:=a_{k+1}\cdot q_k+q_{k-1}. \tag{1.1}
$$

The next assertion says that every natural number $N$ can be written uniquely
as

$$
N=\sum_{k=0}^{n}b_{k+1}q_k,
$$

where $b_k\in\mathbb N$ such that $b_1<a_1$, $b_k\leq a_k$, and, if
$b_k=a_k$, then $b_{k-1}=0$. The word printed immediately afterwards is
$b_n\ldots b_1$: it is called the Ostrowski representation of $N$ based on
$a$, and denoted $\rho_a(N)$. Reading stops at “we write $\rho_a(N)$ for
this word”. The following reading suggestions and example are outside this
account.

The summation's upper index $n$, its $b_{k+1}$ summand and the word
$b_n\ldots b_1$ are preserved literally. Their indexing is not repaired here.
The selected sentences do not give an explicit range for every digit condition,
a separate zero-word convention, or a finite-expansion endpoint convention.
No such convention is supplied by this account.

## Introductory addition wording, file/printed page 2

The introduction asks how, given the continued-fraction expansion of $a$ and
the Ostrowski representations of two natural numbers based on $a$, to compute
the Ostrowski representation of their sum. It asserts an elementary three-pass
algorithm and says that, given the continued-fraction expansion of $a$,
addition of two $n$-digit numbers in Ostrowski representation based on $a$ can
be computed by three linear passes over the input sequence, hence in time
$O(n)$.

It then states that if $a$ is a quadratic number, the graph of addition in the
Ostrowski numeration system based on $a$ can be recognized by a finite
automaton, with the explicit pointer “see Theorem B for a precise statement”.
This is introductory wording, separate from Theorem B's labeled statement.
The algorithm, correctness, number of passes and running time are not checked
here. Reading of this passage stops after the precise-statement pointer; the
following attribution is not assessed.

## Alphabet, base and valuation notation, file/printed page 2

The paragraph immediately before Theorem A begins “Let $a$ be quadratic.” It
says that, since the continued-fraction expansion of $a$ is periodic, there is
a natural number $c:=\max_{k\in\mathbb N}a_k$. It sets
$\Sigma_a=\{0,\ldots,c\}$ and says that $\rho_a(N)$ is a
$\Sigma_a$-word.

It defines $V_a:\mathbb N\to\mathbb N$ as the function mapping $x\geq1$
with Ostrowski representation $b_n\ldots b_1$ to the least $q_k$ with
$b_{k+1}\ne0$, and mapping $0$ to $1$.

Footnote 1 on this page explicitly says that a real number $a$ is quadratic
if it is a solution to a quadratic equation with rational coefficients. This
definition is recorded without a domain-extension inference. Theorem A and its
discussion are not included.

This paragraph's alphabet and representation conventions are attributed to
page 2 alone. Their identification or mathematical comparison with the page-10
conventions is outside this account.

## Notation paragraph, file/printed page 3

The paragraph headed “Notation.” gives the following conventions:

- $\mathbb N$ denotes the set of natural numbers $\{0,1,2,\ldots\}$.
- “Definable” always means definable without parameters.
- If $\Sigma$ is a finite set, $\Sigma^*$ denotes the set of
  $\Sigma$-words.
- If $a\in\Sigma$ and $X\subseteq\Sigma^*$, the set
  $\{a\ldots aw:w\in X\}$ of $\Sigma$-words is denoted by $a^*X$.
- If $x\in X^m$ for some set $X$, then $x_i$ denotes the $i$-th coordinate
  of $x$.

The letter $a$ in the word-prefix notation is recorded in that local use.
Reading stops before Section 2. The definability convention is included as
printed notation, not as coverage of a definability result.

## Section 3 notation location, file/printed page 10

The section is titled “Proof of Theorem A”. Only its selected opening notation
setup is recorded here; it provides no proof-derived warrant.

The opening lets $a$ be a quadratic irrational number, with continued-fraction
expansion $[a_0;a_1,\ldots,a_n,\ldots]$. It says that since the expansion
is periodic, it has the form

$$
[a_0;a_1,\ldots,a_{\xi-1},\overline{a_\xi,\ldots,a_\nu}],
$$

where $\nu-\xi$ is the length of the repeating block and the block starts
at $\xi$. It says that $\xi$ and $\nu$ can be chosen with $\xi>4$ and
$\nu-\xi\geq3$. It sets $\mu:=\max_i a_i$, $m:=2\mu+1$, and
$\Sigma_a:=\{0,\ldots,m\}$.

The displayed endpoints and stated length are retained without an indexing
repair. These are separately attributed page-10 conventions; no identification
or mathematical comparison with the page-2 alphabet is made. The setup's
footnote and proof arguments are not read or used to complete it.

## Definition 3.1, file/printed page 10

The immediate preface lets $\Sigma$ be a finite set and denotes the set of
words of finite length on $\Sigma$ by $\Sigma^*$. Its external-reading
pointer is not used as an additional definition or theorem.

**Definition 3.1** calls a nondeterministic finite automaton $\mathcal A$
over $\Sigma$ a quadruple $(S,I,T,F)$, with these components:

- $S$ is a finite nonempty set, called the set of states of $\mathcal A$.
- $I$ is a subset of $S$, called the set of initial states.
- $T\subseteq S\times\Sigma\times S$ is a nonempty set, called the
  transition table of $\mathcal A$.
- $F$ is a subset of $S$, called the set of final states of $\mathcal A$.

It says that an automaton $\mathcal A=(S,I,T,F)$ is deterministic if $I$
contains exactly one element and, for every $s\in S$ and $w\in\Sigma^*$,
there is exactly one $s'\in S$ such that $(s,w,s')\in T$. The star in this
printed $w\in\Sigma^*$ clause is retained; no transition-extension
definition or replacement by a letter is supplied here.

It says that an automaton $\mathcal A$ on $\Sigma$ accepts a word
$w=w_n\ldots w_1\in\Sigma^*$ if there is a sequence
$s_n,\ldots,s_1,s_0\in S$ such that $s_n\in I$, $s_0\in F$, and,
for $i=1,\ldots,n$, $(s_i,w_i,s_{i-1})\in T$. Both the word order and
the initial/final state indices are preserved as printed.

A subset $L\subseteq\Sigma^*$ is recognized by $\mathcal A$ if $L$ is
the set of $\Sigma$-words accepted by $\mathcal A$. The definition calls
$L\subseteq\Sigma^*$ recognizable if $L$ is recognized by some
deterministic finite automaton.

The interposed recognizable-language equivalence attributed to [11], after
Definition 3.1 and before the convolution paragraph, is outside the reading
coverage. No equivalence theorem or external reference is credited here.

## Convolution and Definition 3.2, file/printed page 10

The selected paragraph lets $\Sigma$ be a set containing $0$, lets
$z=(z_1,\ldots,z_n)\in(\Sigma^*)^n$, and lets $m$ be the maximal length
of $z_1,\ldots,z_n$. It adds to each $z_i$ the necessary number of zeros
to get a word $z_i'$ of length $m$. The side on which these zeros are added
is not explicitly specified in this paragraph.

The convolution of $z$ is the word
$z_1*\cdots*z_n\in(\Sigma^n)^*$ whose $i$-th letter is the element of
$\Sigma^n$ consisting of the $i$-th letters of $z_1',\ldots,z_n'$.

**Definition 3.2.** A subset $X\subset(\Sigma^*)^n$ is
$\Sigma$-recognizable if the set

$$
\{z_1*\cdots*z_n:(z_1,\ldots,z_n)\in X\}
$$

is $\Sigma^n$-recognizable.

The source's $\subset$ symbol, input tuple type, coordinate order and final
$\Sigma^n$-recognizable qualification are retained. No strict-inclusion
interpretation of that symbol is supplied here. Neither the following
representation-reminder paragraph nor the convolution footnote is included.

## Definition 3.3, file/printed page 11

**Definition 3.3.** Let $X\subseteq\mathbb N^n$. We say that $X$ is
$a$-recognizable if the set

$$
\{(0^{l_1}\rho_a(N_1),\ldots,0^{l_n}\rho_a(N_n)):
  (N_1,\ldots,N_n)\in X,\ l_1,\ldots,l_n\in\mathbb N\}
$$

is $\Sigma_a$-recognizable.

The zeros are explicit prefixes here and the lengths $l_1,\ldots,l_n$ are
separately quantified as printed. This records Definition 3.3; it supplies no
identification of alphabet conventions or unstated convolution-padding rule.
Reading stops before “In this section we will prove”.

## Source gaps and prospective use

The following limitations remain; none is filled by source-proof reasoning,
external literature, a remembered convention or a computation:

- The page-1 representation display and its named word have unresolved
  indexing, and the selected text does not explicitly supply the digit index
  ranges, zero-word and endpoint conventions noted above.
- The local uses of “real”, “quadratic” and “quadratic irrational” are recorded
  at their own locations. No extra domain restriction or domain extension is
  inferred to close their use in this account.
- The page-2 and page-10 alphabet conventions have not been identified or
  mathematically compared. There is no cross-page normalization or
  dependency-completeness claim.
- Definition 3.1 prints a transition table of type
  $S\times\Sigma\times S$ but quantifies $w\in\Sigma^*$ in its
  deterministic clause. No missing transition extension or correction has been
  supplied from the selected regions.
- The convolution paragraph does not specify a padding side. Definition 3.3's
  displayed prefixes do not supply an unstated implication resolving that
  paragraph in this account. The selected definitions do not separately state
  an arity range or an empty-tuple convention; none is added here.
- The page-10 periodic setup's displayed endpoints and stated block length are
  recorded without repair or proof warrant. The interposed [11] equivalence and
  external prerequisites remain unexamined.
- No proof location for Theorem B has been established from the selected
  statement/definition regions. Its proof is unread and unverified, as are the
  source algorithms and their correctness and complexity. No journal-edition
  equivalence has been established.

The exact citation in
[[theory/models_computation/L68_congruence_covering_partition/_index|L68's prospective shelf context]]
at lines 201–205, revision `345444af43d907a6f5046a83cb12d469b1a6ff90`,
names this adder as a held input for the named door, explicitly not grounding
consumed by the page. Only that citation context was read. There is no consumer
application, model bridge, consumer-proof assessment or change of standing here.

## Reading coverage

Read status: claims checked for the literal Theorem B and the explicit
definition/notation clauses recorded above, by author clause comparison against
the held primary images. The bibliographic facts and introductory wording were
compared only in those roles; the page-10 opening was compared as notation
setup only. The unresolved prerequisites remain as stated. This is not
whole-source coverage, dependency completeness, proof verification, independent
statement-fidelity acceptance or a tier claim.

| File page | Printed page | Region read and compared, with its scope |
| --- | --- | --- |
| 1 | 1 | Title/authors/arXiv strip and document-date/journal-appearance footer; continued-fraction notation, (1.1), representation and $\rho_a$ through “for this word”. |
| 2 | 2 | Introductory addition assertion through the Theorem B pointer, as introductory wording only; pre-Theorem-A alphabet/base/$V_a$ paragraph; quadratic-number footnote 1. |
| 3 | 3 | Theorem B; complete Notation paragraph, stopping before Section 2. |
| 10 | 10 | Opening setup as notation-location context only; immediate notation preface and Definition 3.1; convolution/zero-padding paragraph and Definition 3.2. |
| 11 | 11 | Definition 3.3, stopping before “In this section we will prove”. |

Full images of these five pages displayed adjacent material. Semantic reading
was restricted to the listed regions; adjacent exposure is not assessment.
Theorem A, its consequences, Section 2, Corollary 2.8, proof remarks and Section
3 arguments, applications and external references remain outside the coverage.
The original source card's other catalog content remains unexamined.
