---
name: theory/models_computation/L14155_exceptional_rows_of_a_transitive_rational_relation
desc: |
  A transitive rational relation containing all shortcut steps
  above one accepts every target prime to three outside one set
  of starts. Infinite exceptional sets require both bases to be
  powers of two. Every positive logarithmic degree occurs in binary.
tags: []
sources: []
id: L14155
statement: |
  On positive integers take T(x)=x/2 for even x and (3x+1)/2
  for odd x. Put U_3={y>=1:3 does not divide y}. Fix integer
  bases a,b>=2. Suppose R on positive integers is transitive,
  contains (x,T(x)) for every x>1 and is rational in bases a,b.
  A finite transducer accepts exactly the pairs in R on canonical
  base-a source and base-b target numerals, low digit first. Each
  transition reads one digit or none independently on each tape.
  Acceptance consumes both numerals in full with no delay bound.
  Let E={x>=1:some y in U_3 has (x,y) outside R}. Every x>=1
  outside E satisfies R(x,y) for all y in U_3. If either base is
  not a power of two then E is finite. Whenever E is infinite
  there are c>0 and an integer d>=1 such that, as real X tends
  to infinity, #(E intersect [1,X])=c(ln X)^d+O((1+ln X)^(d-1)).
  There is an x in U_3 outside E with R(x,x), ruling out a strict
  order. For each integer d>=1 some such R with a=b=2 has E
  infinite with this degree and is synchronous, read by a finite
  automaton on aligned binary digits, padding only the high end of
  the shorter numeral with zeros to the longer length.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/L14155_exceptional_rows_of_a_transitive_rational_relation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14155_exceptional_rows_of_a_transitive_rational_relation/_proof|_proof]]: Minimize the source length for a target. Growth on paths with
normal digits forces zero cost per digit and a row containing
all targets prime to three. Use both bases to constrain the
exceptions and bound the odd departures to realize each degree.

***

**One exceptional set of starts works for all targets prime to three.**

## Statement

On the positive integers take $T(x)=x/2$ for even $x$ and
$(3x+1)/2$ for odd $x$. Put $U_3=\{y\ge1:3\nmid y\}$. Fix integer
bases $a,b\ge2$ which may differ. Let $R$ be a transitive relation
on the positive integers containing $(x,Tx)$ for every $x>1$.

Suppose $R$ is rational in bases $a,b$. A finite transducer accepts
exactly its pairs of canonical numerals, source in base $a$ and
target in base $b$. Each word starts with the units digit and ends
with a nonzero digit. A transition reads zero or one digit on each
tape independently. There is no bound on the delay between heads.
An accepting path must read both words in full.

Put
$$
 E=\{x\ge1:\exists y\in U_3,\ (x,y)\notin R\}.
$$
Every $x\ge1$ outside $E$ has $R(x,y)$ for every $y\in U_3$.
If either base is not a power of two then $E$ is finite. In every
infinite case there are $c>0$ and an integer $d\ge1$ with
$$
 \#(E\cap[1,X])=c(\ln X)^d+O((1+\ln X)^{d-1})
 \qquad(X\to\infty,\ X\text{ real}).
$$
Some $x\in U_3\setminus E$ satisfies $R(x,x)$, so $R$ cannot be
a strict order.

For every integer $d\ge1$ there is such an $R$ with $a=b=2$,
infinite $E$ of degree $d$ and synchronous recognition. A finite
automaton reads pairs of digits of equal weight, low digit first,
padding only the shorter numeral with high zeros up to the length
of the longer one.

## What it says

Testing one column of $R$ detects every exceptional start.
The degree-one example can have precisely the powers of two as
exceptions. The targets in $U_3$ include even integers and one.

## What it does not give

The comparisons need not represent actual visits. The conclusion
does not prescribe the columns at multiples of three. The argument
uses transitivity on all positive integers, including on pairs
added to the shortcut edges.

## What was on file and what is new

[[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486]]
excludes a synchronous binary strict order and also treats restricted
domains. Here the two heads can move independently on the full
domain. The proof counts all rows missing at least one target in
$U_3$ and gives examples of each degree.

## Standing

Proved at tier 0. This is `theorem_i_no_automatic_well_founded_relation`
(1) in `paper/parts/front_matter/introduction.tex`. The [proof](_proof.md)
derives the count and the examples from the results in
`paper/parts/p06_certificates/automatic_relations.tex`.

**Dependency roles.** The paper proves the first-visit construction,
the minimum cost estimate, growth between normal numerals and the
classification of thin automatic sets used here. The parity coding of
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras, Theorem 1.2 and Corollary 1.3]]
is proved with the lift formula in `lemma_parity_bijection` of
`paper/parts/front_matter/conventions_and_engines.tex`.

## How to verify

Check that the minimum counts source digits while both lengths in
the growth comparison use the target base. Check closure off one
for both exceptional languages. For the examples recover the
halving runs from the path up to its first visit to one.

## Roadmap

The count and the realization of every positive degree are proved.
