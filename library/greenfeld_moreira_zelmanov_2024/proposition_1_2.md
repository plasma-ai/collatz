---
name: greenfeld_moreira_zelmanov_2024/proposition_1_2
title: "Proposition 1.2: minimal subshifts with complexity between f and nf"
desc: |
  Proposition 1.2 (arXiv v2 page 3): for every non-decreasing, unbounded,
  submultiplicative f: N -> N there is a minimal subshift X with
  f(n) <= p_X(n) <= n f(n) in the asymptotic order f <= g iff
  f(n) <= C g(Dn); v1 states it without "unbounded". The proof takes an
  alphabet of size f(1).
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-10-07T09:40:35Z
---

# Proposition 1.2: minimal subshifts with complexity between f and nf

[[greenfeld_moreira_zelmanov_2024/_index|Source digest]]

***

## Statement

Definitions (arXiv v2 pages 1–3). Σ is a finite alphabet and a subshift
X ⊆ Σ^N is non-empty, closed and shift-invariant; its complexity
function is p_X(n) = #{u ∈ Σ^n | ∃w ∈ X such that u occurs in w}. A
function f: N → N is submultiplicative if f(n + m) ≤ f(n)f(m) for all
n, m (property (ii) of complexity functions, page 1). For
non-decreasing f, g: N → N, the paper writes "f ⪯ g if f(n) ≤ Cg(Dn) for
some constants C, D > 0, and f ∼ g (asymptotically equivalent) if both
f ⪯ g and g ⪯ f" (page 2). A subshift is minimal when it contains no
proper subshift; each infinite word of a minimal subshift has a
shift-orbit dense in the subshift and is uniformly recurrent, in the
paper's words "every finite factor of it appears within every other
sufficiently large factor of it" (page 3).

**Proposition 1.2** (page 3). For every non-decreasing, unbounded,
submultiplicative f: N → N there is a minimal subshift X whose
complexity is sandwiched between f and nf in the asymptotic order:
f(n) ⪯ p_X(n) ⪯ nf(n).

Version note. v1 (page 3) reads "Let f: N → N be a non-decreasing
submultiplicative function. Then there exists a minimal subshift X such
that f(n) ⪯ p_X(n) ⪯ nf(n)", without "unbounded"; v1's § 5
(pages 15–16) remarks that, since Proposition 1.2 does not assume the
Morse–Hedlund dichotomy, "it is best possible in its form brought
above". v2's Lemma 5.1 assumes lim_{n→∞} f(n) = ∞, and its proof of the
proposition begins "Let f: N → N be a non-decreasing function satisfying
lim_{n→∞} f(n) = ∞ and f(2n) ≤ f(n)^2 for every n ∈ N" (page 20).

## Proof and use

**Read status: claims checked; proof not read.** The proposition, its
definitions and the asymptotic order were read on the page images of
arXiv v2 pages 1–3 and compared with v1 pages 1–3. Of the proof
(v2 § 5, pages 18–25; v1 § 5, pages 15–18) only the opening paragraphs
and the first lines of the proof were read, on the text layer, to
record that the construction takes "a set X of cardinality b := f(1)"
as alphabet (v2 page 20, v1 page 16), assumes f subexponential
("for otherwise it is equivalent to the complexity function of any
minimal subshift of positive entropy") and 0 outside the range of f,
and builds the subshift as the shift closure of the words
W(1)C(1)C(2)C(2²)⋯ of Smoktunowicz–Bartholdi type, enforcing uniform
recurrence at steps µ_n chosen by Lemma 5.1. The journal version was
not inspected.

Use.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/_index|strip_zero_entropy_closure]]
cites the proposition at f = ⌈2^{√n}⌉, binary because the construction
uses an alphabet of size f(1) = 2 and with f ⪯ p_X ⪯ nf up to the
constants of the asymptotic order, as a second, independent source for
a uniformly recurrent binary word with log₂ p(n) = Θ(√n), beside
Cassaigne's Theorem 3 (carded at
[[cassaigne_2002_intermediate_complexity/_index|Cassaigne (2002)]]),
and carries the caveat that neither source gives p(n) ≍ 2^{√n} with the
constants outside the exponent. Checks made here: f(n) = ⌈2^{√n}⌉ is
non-decreasing, unbounded and submultiplicative, since
2^{√(n+m)} ≤ 2^{√n}2^{√m} and ⌈x⌉⌈y⌉ ≥ ⌈xy⌉ for x, y ≥ 1, so both
versions apply; the alphabet has f(1) = 2 letters by the proof's
construction, not by the statement, as the page says; and the
conclusion is f(n) ≤ C p_X(Dn) and p_X(n) ≤ C′ (D′n) f(D′n), which
yields log₂ p_X(n) = Θ(√n) and no pointwise f ≤ p ≤ nf. Every word of
the minimal subshift is uniformly recurrent (page 3), so the
minimal-subshift form does deliver a uniformly recurrent word with the
subshift's factor set.
