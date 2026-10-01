---
name: library/korec_1994_density_estimate/theorem_1
desc: |
  Korec's Theorem 1: for each real c > log_4 3, a density-one set of
  nonnegative initial values has a shortcut-map iterate below its cth power.
tags: []
sources: []
created: 2026-09-11T02:39:07Z
updated: 2026-09-11T03:01:46Z
---

# library/korec_1994_density_estimate/theorem_1

***

Ivan Korec, *A density estimate for the 3x+1 problem*, *Mathematica Slovaca*
**44** (1994), no. 1, 85–89. The statement is **Theorem 1**, with its set
displayed as **(2)**, on journal page 85 of the
[[library/korec_1994_density_estimate/korec_1994_density_estimate.pdf|held DML-CZ copy]]:
PDF page 2, zero-based index 1. The
[[library/korec_1994_density_estimate/_index|source digest records the held version and reading coverage]].

## Source definitions

All definitions below occur on journal page 85 (PDF page 2, index 1), before
Theorem 1. Korec's $\mathbb N$ denotes the **nonnegative integers**. For
$y\in\mathbb N$, the map is

$$
T(y)=
\begin{cases}
(3y+1)/2,&y\text{ odd},\\
y/2,&y\text{ even}.
\end{cases}
$$

The iteration convention is

$$
T^0(y)=y,\qquad T^{n+1}(y)=T(T^n(y))\quad(n,y\in\mathbb N).
$$

For $M\subseteq\mathbb N$, its asymptotic density is defined by

$$
\lim_{x\to\infty}\frac{\operatorname{card}\{y\in M:y<x\}}{x},
$$

when the limit exists. This is ordinary asymptotic (natural) density, with a
strict cutoff $y<x$; it is not logarithmic density.

## Statement

For every real $c>\log_4 3$, the set

$$
M_c=\{y\in\mathbb N:(\exists n\in\mathbb N)\,T^n(y)<y^c\}
\tag{2}
$$

has asymptotic density $1$.

The explicit domain on the existential quantifier makes the preceding source
iteration convention visible; the printed display writes $(\exists n)$.
There are no additional hypotheses on the starting values or any assumed
Collatz-convergence hypothesis in this theorem.

## Scope and notation translation

The parameter $c$ is fixed before forming $M_c$ and taking the density limit.
For each starting value in $M_c$, a witnessing iterate exists; its index may
depend on that value and on $c$. The conclusion is density one of this set,
not membership of every nonnegative or positive integer. It supplies no
uniform hitting-time bound as part of the theorem statement.

The exponent condition is strict: $c=\log_4 3$ is excluded. The printed theorem
has no upper restriction $c<1$; in particular, $c=1$ and $c>1$ are in its
stated range. In the corpus's notation, replacing $c$ by $\theta$ gives
$\theta>\log 3/\log 4$, with the same logarithm base in numerator and
denominator. This is a notation change, not an improved exponent.

The source states existence of an iterate, rather than introducing a
trajectory-minimum function. Its $n=0$ convention includes the initial value.
For example, when $c>1$ and $y>1$, $n=0$ already satisfies the displayed
inequality. This is a direct convention check, not an additional source
result. Since $c>0$, $y=0$ is not in $M_c$: its iterates and $0^c$ are zero,
and the inequality is strict.

Restricting from nonnegative to positive starting integers changes at most
one starting value, so it leaves the density-one conclusion unchanged. This
finite-set observation is the convention translation needed for the positive
integer shortcut map in
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32's comparison with Korec]].
L32's comparison passage uses the same map formula and explicitly
does not consume Korec in its proof. The
[[library/reading_routes|ensemble-theorem reading route]] can use this statement
for its descent comparison. Neither use removes the possible density-zero
exceptional set or establishes that every positive integer reaches $1$.

## Coverage and proof pointer

**Author-recorded read status: claims checked**, limited to Theorem 1, display (2), and the
nonnegative-integer domain, map, iteration and asymptotic-density definitions
on journal page 85 (PDF page 2, index 1). These clauses and their locations
were compared with the primary page image. This is author statement reading,
not independent fidelity acceptance or proof verification.

**Retained source-statement review:** The
[[library/korec_1994_density_estimate/evidence/verify/theorem_1/_index|focused independent review records PASS]]
for the selected literal statement, explicit definitions, labeled elementary
convention translations and commissioned source-facing consumer clauses at
`4bcaa6e8b30b87502bf24033c4c96118cbcd785d`. It supplies no proof, actual
consumer-dependency, pointwise-convergence or tier warrant. This filing notice
and later generated metadata are outside that reviewed pin. The earlier
reading account remains an author report of activity.

The definitions necessary to state this result close on page 85; none
requires consulting a cited source. The paper's proof preparation, including
Lemma 1 and Lemma 2, is on page 86 (PDF page 3, index 2). Those lemmas and the
cited works have not been checked as part of this extraction.

The **Proof of Theorem 1** starts on journal page 87 and ends on page 88,
before Example 1 (PDF pages 4–5, indices 3–4). Only this proof location was
inspected; the argument was not audited. The examples and other results on
pages 86–89 are not covered by the claims-checked status. Only the held DML-CZ
version is covered; no alternative edition or erratum was consulted.
