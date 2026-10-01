---
name: library/applegate_lagarias_1995_density_bounds_1/theorem_1_2
desc: |
  Theorem 1.2: a target-dependent lower bound for signed integer predecessors,
  with the map, cutoff, target restrictions, and constant convention explicit.
tags: []
sources: []
created: 2026-09-11T03:20:32Z
updated: 2026-09-11T07:54:33Z
---

# library/applegate_lagarias_1995_density_bounds_1/theorem_1_2

***

David Applegate and Jeffrey C. Lagarias, *Density Bounds for the 3x+1
Problem. I. Tree-Search Method*, *Mathematics of Computation* **64**, no. 209
(January 1995), pp. 411–426. The
[[library/applegate_lagarias_1995_density_bounds_1/_index|source card records the held journal version and reading coverage]].
Theorem 1.2 and its display (1.8) occur on printed p. 413, PDF page 3
(zero-based index 2). Its definitions (1.1)–(1.2) occur on printed p. 411,
PDF page 1 (zero-based index 0).

## Map and counted set

The paper defines $T:\mathbb Z\to\mathbb Z$ in (1.1) by

$$
T(x)=
\begin{cases}
(3x+1)/2,&x\equiv1\pmod2,\\
x/2,&x\equiv0\pmod2.
\end{cases}
$$

For any $a\in\mathbb Z$, definition (1.2) counts integers whose orbit
reaches $a$. With the integer domains and existential quantifier written out,
it is

$$
\pi_a(x)=\#\{n\in\mathbb Z:|n|\le x\ \text{and}\quad
\exists k\in\mathbb Z_{\ge0},\ T^{(k)}(n)=a\}.
$$

Here $T^{(k)}$ denotes $k$ iterations, including $T^{(0)}$ as the identity.
The printed definition uses “some” $T^{(k)}(n)=a$, with $k\ge0$; the
display above expands that notation. The cutoff $x$ is a size bound; the
theorem prints $x\ge|a|$ without a separate integrality restriction on $x$.
The set counts each starting integer $n$ once, regardless of how many
iterations reach $a$. It is not restricted to positive starting integers.

## Statement

For every integer $a$ with $a\not\equiv0\pmod3$, there exists a positive
constant $c_a$ such that

$$
\pi_a(x)\ge c_a x^{0.65}\qquad\text{for all }x\ge|a|.
$$

This is Theorem 1.2, display (1.8). The constant may depend on $a$; the same
$c_a$ works throughout the stated range of $x$. The threshold includes
$x=|a|$, and the displayed exponent is $.65$, written as $0.65$ above.

The printed target restriction is $a\not\equiv0\pmod3$. It already
excludes $a=0$; a separate nonzero hypothesis is unnecessary. The theorem
imposes no positivity, parity, or cycle condition on the target. Its signed
integer domain and its all-$x$ threshold are part of the statement.

## Constant convention and proposed use

The theorem asserts that $c_a$ exists and is positive. Its statement neither
calls $c_a$ effective nor gives a numerical value or an algorithm for it.
The explicit threshold $x\ge|a|$ does not by itself supply an effective
constant. No conclusion about what the unread proof might supply is recorded.

The
[[research/g2_divergence/b1/asymptotic_size_floor_l83/leads/tree_search_cycle_root/_index|tree_search_cycle_root lead proposes this theorem as a general-target predecessor floor]].
The source statement supplies the signed count under the map above. Using it
as an effective positive-predecessor estimate still requires a justification
of the signed-to-positive counting bridge for the intended target and of any
effective or numerical constant the application needs. Neither bridge is
established by this extraction. Off-cycle re-anchoring and the L83 rider also
remain outside its conclusions.

## Retained source-statement review

The [[library/applegate_lagarias_1995_density_bounds_1/evidence/verify/theorem_1_2/_index|retained review records a scoped PASS for the literal theorem, explicit definitions and selected source-facing attribution]].
Its subject is Theorem 1.2/(1.8), necessary definitions (1.1)–(1.2),
and the consumer's source-facing lines 41–51 at the frozen review pin.
The complete report and source map preserve the exact assessed clauses.
No proof, effectivity, constant recovery, signed-to-positive bridge,
re-anchoring, application or claim-tier warrant follows. Consumer lines
52–60 and the source pages' threshold-sufficiency statements remain unassessed.

The author reading record below is preserved as a historical account.
The reviewer read complete PDF pages 1 and 3 as context; that broader reading
does not certify the author's reported upper-page activity or the truth
of neighboring material.

## Reading coverage and proof limitation

Read status: **claims checked**, limited to Theorem 1.2 and definitions
(1.1)–(1.2). Their domains, map branches, counted set, iteration range,
target restriction, constant quantifier, exponent, and threshold were read
clause by clause against the held page images. The source locations were
checked against those images as well. This is an author comparison, not
independent acceptance or proof verification.

Only the relevant upper portions of printed pp. 411 and 413, plus p. 411's
page-number footer, were inspected. The abstract is not used as a substitute
for the theorem statement. No source proof or computational certificate was
read; a precise proof location has not been established by this reading.
Theorem 2.1, the argument at (2.15), and the tree-search implementation remain
unexamined. The displayed statement invokes no further named result beyond
the definitions given above; its proof dependencies have not been audited.
No erratum or alternate-version comparison is recorded.
