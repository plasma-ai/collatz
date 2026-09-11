---
name: library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/equation_2
desc: |
  Equation (2): the finite binary-word counting function, its source
  conventions, and the separate consumer normalization Phi_R.
tags: []
sources: []
created: 2026-09-11T00:00:00Z
updated: 2026-09-11T03:21:32Z
---

# library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/equation_2

The [source digest](_index.md) identifies Halbeisen and Hungerbühler,
*Optimal bounds for the length of rational Collatz cycles*, Acta Arith.
78 (1997), 227–239. This extraction uses only its held 13-page author copy,
SHA-256 `73b79d1fb89c6a766807dbefca40964757d8f06e0e068831fb6499eceb67e553`
(216615 bytes). The recursion is **display (2)** in Section 2, “Auxiliary
results,” on printed author-copy page 2: [PDF page 2](halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds.pdf#page=2),
zero-based PDF index 1. There is no separate numbered Definition heading.
The author copy prints local page numbers; an exact correspondence to individual
journal pages in 227–239 has not been verified.

**Read status (author record): claims checked for the definition packet below.** The source
formulas, domains and notation were compared clause by clause with images of
printed pages 1–3. This author reading does not verify a source proof. The consumer
normalization is separately labeled.

## Independent source fidelity

The [retained focused assessment](evidence/verify/equation_2/_index.md)
reports **PASS / refutation-failed** only for the literal finite definitions
and notation in (2)–(3), the stated map conventions, and the expressly
commissioned finite consumer normalization and reindexing. This is a scoped
source-fidelity warrant, with no claim-tier assertion.

The global $\mathbb N$ convention and domain/codomain closure remain
unresolved. Bibliographic venue, date, catalog provenance, total physical page
count, and exact journal-page correspondence were not independently
established. No source proof, cycle result, consumer program correctness,
infinite conjugacy, or Collatz application is accepted by this assessment.

## Source definitions and recursion

On printed page 2, Section 2 opens by defining $S_{l,n}$ as the set of binary
sequences of length $l$ containing exactly $n$ ones, and writes

$$
S_l=\bigcup_{n=0}^{l}S_{l,n},\qquad
S=\bigcup_{l\in\mathbb N}S_l.
$$

A word is written $s=(s_1,\ldots,s_l)\in S_l$. The source denotes its length
by $l(s)$, as stated at the top of printed page 3. Immediately after display
(4) on that page, $s\bar s$ denotes concatenation of $s,\bar s\in S$, and
$n(s)$ denotes the number of ones in $s$. Thus $s0$ and $s1$ in the recursion
append a bit on the right; $l(s)$ is the length before that append.

The source introduces $\varphi:S\to\mathbb N$ recursively by the three clauses
of **(2)**:

$$
\begin{aligned}
\varphi(\{\})&=0,\\
\varphi(s0)&=\varphi(s),\\
\varphi(s1)&=3\varphi(s)+2^{l(s)}.
\end{aligned}
\tag{2}
$$

Here $s$ is an arbitrary element of $S$, as the continuation on printed page 3
specifies. The empty braces in the initial clause are reproduced from the
source; they supply the empty-word base case. The text inspected does not
separately state whether its global convention for $\mathbb N$ includes zero.
The displayed domain/codomain notation above is retained together with the
explicit base case, without imposing a different global convention.

The adjacent explicit expression on printed page 3 is **(3)**:

$$
\varphi(s)=\sum_{j=1}^{l(s)}
s_j\,3^{s_{j+1}+\cdots+s_{l(s)}}\,2^{j-1}.
\tag{3}
$$

The source's indices start at $j=1$, so the first letter carries $2^0$;
the power of $3$ counts ones strictly to its right. In interpreting this
expression, an empty suffix sum is zero and an empty outer sum is zero.
These are the empty-sum conventions used in the transcription. The source
presents (3) as the explicit form of (2), with a “see also [6]” pointer;
that external reference and any derivation are outside this reading.

## Map and order conventions in the source

On printed page 1, Section 1 defines, for $x\in\mathbb R$,

$$
g_0(x)=\frac{x}{2},\qquad g_1(x)=\frac{3x+1}{2}.
$$

The same paragraph defines $\mathbb Q[(2)]$ as the rationals whose denominator
in lowest terms is odd, and assigns parity according to the numerator.
Display (1) defines the Collatz sequence from $x_0\in\mathbb Q[(2)]$ by
applying $g_0$ to an even preceding value and $g_1$ to an odd preceding value.

For a prescribed word $s=(s_1,\ldots,s_l)$, the opening of Section 2 on
printed page 2 defines the real affine function

$$
\phi_s:\mathbb R\to\mathbb R,\qquad
\phi_s=g_{s_l}\circ\cdots\circ g_{s_2}\circ g_{s_1}.
$$

For a nonempty word, $s_1$ acts first. This prescribed-letter composition is
defined on real inputs independently of the parity-selected rational sequence
in (1).
The source's affine $\phi_s$ and counting function $\varphi$ are different
objects. No pseudo-cycle equivalence or formula for $\phi_s$ from Lemma 2 is
imported here.

## Translation to the existing consumer

The inspected portions of
[lopez_stoll_barrier.py](../../research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence/util/lopez_stoll_barrier.py)
are the opening module docstring and finite-word `phi` routine. They use
the recursion as a definitional convention.
The correspondence is:

| Source notation | Consumer notation or operation |
| --- | --- |
| $s_j$, with $1\le j\le l(s)$ | `word[j-1]`, indexed from zero |
| $l(s)$ | $l(u)$ in the docstring; the prefix length in the loop |
| $n(s)$ | $h(u)$ in the docstring; `sum(word)` |
| $\varphi(\{\})=0$ | Initial accumulator `val = 0` |
| Append $s0$ or $s1$ | Read the next bit left to right; update only for a one |
| $\varphi(s)$ | `phi(word)` |
| Real maps $g_0,g_1$ | Docstring maps $T_0,T_1$ |

These identifications apply to finite binary words. They do not claim input
validation for arbitrary Python lists or inspect code beyond the named excerpts.

**Consumer definition, not a statement attributed to this source:**

$$
\Phi_R(u):=-\frac{\varphi(u)}{3^{n(u)}}.
$$

This is the consumer's normalization, written with the source's counting
notation. It is not printed in the inspected definition packet. For a finite
word with $h=n(u)$ ones at zero-based positions
$d_0<\cdots<d_{h-1}$, rewriting source display (3) gives

$$
\varphi(u)=\sum_{i=0}^{h-1}2^{d_i}3^{h-1-i},\qquad
\Phi_R(u)=-\sum_{i=0}^{h-1}\frac{2^{d_i}}{3^{i+1}}.
$$

These last two formulas are a notation conversion and consequence of the
consumer definition: the one at $d_i$ has $h-1-i$ ones to its right, and
$3^{h-1-i}/3^h=3^{-i-1}$. For $h=0$, both sums are empty and the consumer
normalization is zero, including for the empty word. This finite conversion
does not establish convergence or conjugacy for infinite words, validate
López–Stoll fixtures, or check the consumer's proof legs.

## Coverage and dependencies

| Printed author-copy page | PDF page / zero-based index | Clauses inspected |
| --- | --- | --- |
| 1 | 1 / 0 | Title/authors; Section 1 real maps, rational domain, parity, and recurrence (1) |
| 2 | 2 / 1 | Section 2 word sets and composition order; all three clauses of (2) |
| 3 | 3 / 2 | Continuation defining $l(s)$; explicit expression (3); concatenation and $n(s)$ definitions adjacent to (4), above Lemma 2 |

These three pages supply the definition closure used here. Display (4) was
inspected as notation context; its decomposition formula is not a separate
result imported by this page. The recursion is a definition, so it requires no
source proof import. No source proof was checked, and the external [6] pointer
was not followed. The paper's cycle bounds, Lemma 9, and other prior-art uses
remain outside this statement coverage. No alternate version or erratum
comparison was performed. Exact journal-page mapping remains unverified.
