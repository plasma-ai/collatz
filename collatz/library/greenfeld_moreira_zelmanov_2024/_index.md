---
name: library/greenfeld_moreira_zelmanov_2024
title: "Greenfeld–Moreira–Zelmanov (2024): complexity of subshifts"
desc: |
  Greenfeld-Moreira-Zelmanov, arXiv:2408.03403 (v1 2024, v2 2025;
  accepted in J. Eur. Math. Soc.): every
  non-decreasing f with f(n) >= n + 1 and f(2n) <= f(n)^2 is
  asymptotically equivalent to the complexity of a recurrent word
  (Theorem 1.1), and Proposition 1.2 realizes every non-decreasing,
  unbounded, submultiplicative f by a minimal subshift with
  f(n) <= p(n) <= n f(n) up to the constants of the asymptotic order.
  Read in both arXiv versions; the journal version is not held.
tags: []
sources: []
license:
  greenfeld_moreira_zelmanov_2024_arxiv_v1.pdf: reserved
  greenfeld_moreira_zelmanov_2024_arxiv_v2.pdf: reserved
created: 2026-09-09T20:49:41Z
updated: 2026-09-09T20:49:41Z
---

# Greenfeld–Moreira–Zelmanov (2024): complexity of subshifts

[[library/_index|..]]

[[library/greenfeld_moreira_zelmanov_2024/greenfeld_moreira_zelmanov_2024_arxiv_v1.pdf|greenfeld_moreira_zelmanov_2024_arxiv_v1.pdf]]: ...

[[library/greenfeld_moreira_zelmanov_2024/greenfeld_moreira_zelmanov_2024_arxiv_v2.pdf|greenfeld_moreira_zelmanov_2024_arxiv_v2.pdf]]: ...

[[library/greenfeld_moreira_zelmanov_2024/proposition_1_2|proposition_1_2]]: Proposition 1.2 (arXiv v2 page 3): for every non-decreasing, unbounded,
submultiplicative f: N -> N there is a minimal subshift X with
f(n) <= p_X(n) <= n f(n) in the asymptotic order f <= g iff
f(n) <= C g(Dn); v1 states it without "unbounded". The proof takes an
alphabet of size f(1).

***

## Source and access

Be'eri Greenfeld, Carlos Gustavo Moreira and Efim Zelmanov, *On the
complexity of subshifts and infinite words*, arXiv:2408.03403
[math.DS]. Two arXiv versions: v1 of 6 August 2024 (19 pages), stamped
"arXiv:2408.03403v1 [math.DS] 6 Aug 2024", and v2 of 23 September 2025
(26 pages), stamped "arXiv:2408.03403v2 [math.DS] 23 Sep 2025"; the
arXiv abstract page (`https://arxiv.org/abs/2408.03403`, seen
2026-09-22) gives the comment "Accepted to the Journal of the European
Mathematical Society". The journal version, J. Eur. Math. Soc.,
published online first 5 January 2026, DOI
[10.4171/JEMS/1753](https://doi.org/10.4171/JEMS/1753) (Crossref record
`10.4171/jems/1753`; the EMS Press page gives submission 30 July 2024
and acceptance 21 September 2025, with no volume or page numbers yet),
is not held and was not inspected; its numbering is unverified here.
Both arXiv versions are held: the inspected v2, the later revision,
whose page numbers are used below, and v1, compared at the consumed
statement. Each is the arXiv PDF of its stamped version, fetched from
`https://arxiv.org/pdf/2408.03403v2` and `https://arxiv.org/pdf/2408.03403v1`;
the copies' retrieval dates were not recorded. Held as
[greenfeld_moreira_zelmanov_2024_arxiv_v2.pdf](greenfeld_moreira_zelmanov_2024_arxiv_v2.pdf):
570,803 bytes, SHA-256
`89e10b88abf70e4f3211ba66d19a881bbc13ed312cf0dc844e2dfbf3104ee8f5`. Held
as
[greenfeld_moreira_zelmanov_2024_arxiv_v1.pdf](greenfeld_moreira_zelmanov_2024_arxiv_v1.pdf):
260,535 bytes, SHA-256
`4b285e9e5b15345d8d6047ad29b8435cdb65235bcc1ddbcf8c59922e48c4108e`. The arXiv
record names arXiv's non-exclusive distribution license for both versions
(arXiv:2408.03403), every other right reserved. The arXiv copies carry no
printed usage notice.

## Digest and reading status

Setting (§ 1, pages 1–2). Over a finite alphabet Σ, a subshift X is a
closed, non-empty subset of Σ^N carried into itself by the shift; its
complexity function p_X(n) counts the factors of length n of X, and for
the shift orbit closure of a single word w the count is p_w(n). Every
complexity function is (i) non-decreasing, (ii) submultiplicative,
p_X(n + m) ≤ p_X(n)p_X(m), and (iii) either bounded or at least linear,
p_X(n) ≥ n + 1, "by the Morse-Hedlund theorem [20]" (reference [20] is
the 1938 paper, [21] the 1940 sequel). For non-decreasing f, g: N → N,
f ⪯ g means f(n) ≤ Cg(Dn) for some constants C, D > 0, and f ∼ g
(asymptotic equivalence) means f ⪯ g and g ⪯ f (page 2). Theorem 1.1
(page 2): if f: N → N is non-decreasing with f(n) ≥ n + 1 and
f(2n) ≤ f(n)^2 for every n, there exists an infinite word w with
f ∼ p_w, and w can be taken recurrent (v1 prints the typo f ∼ p_X). A
minimal subshift is one containing no proper subshift, and each of its
infinite words is uniformly recurrent, "every finite factor of it
appears within every other sufficiently large factor of it" (page 3).
[[library/greenfeld_moreira_zelmanov_2024/proposition_1_2|Proposition 1.2]]
(page 3): for every non-decreasing, unbounded, submultiplicative
f: N → N there exists a minimal subshift X with f(n) ⪯ p_X(n) ⪯ nf(n).
Section 2 (pages 3–5) relates complexity functions of subshifts to
growth functions of hereditary languages and algebras (Theorem 2.4
reformulates Theorem 1.1); Sections 3–4 (pages 5–18) construct the
word of Theorem 1.1 through "Cantor sets of integers" (Remark 4.5 on
constants); Section 5 (pages 18–24) proves Proposition 1.2 by the
Smoktunowicz–Bartholdi construction W(2^{n+1}) = W(2^n)C(2^n) over an
alphabet X of cardinality b := f(1), assuming f subexponential
(otherwise f is equivalent to the complexity of any positive-entropy
minimal subshift) and 0 not in the range of f, with Lemma 5.1 choosing
the steps µ_n at which uniform recurrence is enforced, and derives
Corollary 5.5 on finitely generated simple algebras with growth
nf(n) ⪯ γ_A(n) ⪯ n²f(n). In v1 the section is § 5, pages 15–18, with
the same construction and alphabet size f(1); v1's Proposition 1.2
omits "unbounded", which v2 adds and its Lemma 5.1 uses as
lim f(n) = ∞. The acknowledgment (v2 page 3) thanks the referee.

**Hooks.** One research page consumes the proposition.
[[research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/_index|strip_zero_entropy_closure]]
discharges the existence of a uniformly recurrent binary word of factor
complexity 2^{Θ(√m)} by citation to Cassaigne's Theorem 3 (DLT 2002),
"seconded (independent method, minimal-subshift form) by
Greenfeld–Moreira–Zelmanov, arXiv:2408.03403, Proposition 1.2 at
f = ⌈2^{√n}⌉ (binary since f(1) = 2, f ≤ p ≤ nf)", carrying the caveat
that both prints deliver only the exponent form log₂ p(n) = Θ(√n). The
reading holds with two adjustments: the print's inequalities are
f(n) ⪯ p_X(n) ⪯ nf(n) with the constants C and D of the asymptotic
order (D inside the argument), not pointwise f ≤ p ≤ nf, which still
gives log₂ p(n) = Θ(√n); and the alphabet size f(1) = 2 is read from
the proof (page 20), the statement itself fixing no alphabet. The
hypotheses hold for f(n) = ⌈2^{√n}⌉, which is non-decreasing, unbounded
and submultiplicative (√(n + m) ≤ √n + √m and ⌈x⌉⌈y⌉ ≥ ⌈xy⌉ for
x, y ≥ 1). Cassaigne's paper, the page's primary citation, is carded at
[[library/cassaigne_2002_intermediate_complexity/_index|Cassaigne (2002)]],
whose publisher's PDF is held and claims checked, Theorem 3 (page 178)
read clause by clause there and the route's statements of it found to
agree with the print. The Morse–Hedlund theorem the paper
cites as [20] is carded at
[[library/morse_hedlund_1938_symbolic_dynamics/_index|Morse–Hedlund (1938)]].

**Read status: claims checked.** The definitions of § 1, the asymptotic
order, Theorem 1.1 and Proposition 1.2 (pages 1–3) were read clause by
clause on the page images of arXiv v2 and compared with v1 pages 1–3;
Section 5's opening (page 18), Lemma 5.1 and the first paragraph of the
proof of Proposition 1.2 (pages 19–20) were read on the text layer to
locate the alphabet size and the standing assumptions, in both
versions. No proof is verified, Sections 2–4 were not read, and the
journal version was not seen.

## Extracted result

- [[library/greenfeld_moreira_zelmanov_2024/proposition_1_2|Proposition 1.2: minimal subshifts with complexity between f and nf]].
