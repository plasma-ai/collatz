---
name: library/dupain_sos_1980_one_sided_discrepancy_boundedness
title: "Dupain–Sós (1980): one-sided boundedness of the discrepancy function of {nα}"
desc: |
  Dupain–Sós (1980), Acta Arith. 37, 363–374: when the discrepancy
  function Δ_N([a, b); α) of the sequence {nα}, bounded in N exactly
  for b − a = {kα} with k a nonzero integer by Hecke and Kesten, is
  nevertheless bounded from one side; Theorems A and B (page 364) treat
  Δ_N([0, β); α). The second half of the Kesten/Dupain–Sós machinery
  L527's walled Kesten-timetable door names. Journal scan held (landscape
  pages, no text layer); Theorems A, B and Corollaries I–III claims
  checked, no proof read.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-22T06:37:18Z
updated: 2026-09-22T06:39:09Z
---

# Dupain–Sós (1980): one-sided boundedness of the discrepancy function of {nα}

[[library/_index|..]]

[[library/dupain_sos_1980_one_sided_discrepancy_boundedness/dupain_sos_1980_one_sided_discrepancy_boundedness.pdf|dupain_sos_1980_one_sided_discrepancy_boundedness.pdf]]: ...

***

## Source and access

Y. Dupain and Vera T. Sós, *On the one-sided boundedness of
discrepancy-function of the sequence {nα}*, Acta Arithmetica **37**
(1980), 363–374. DOI
[10.4064/aa-37-1-363-374](https://doi.org/10.4064/aa-37-1-363-374). The
running head reads "ACTA ARITHMETICA XXXVII (1980)"; the authors are
given as Y. Dupain (Bordeaux) and Vera T. Sós (Budapest), with the
addresses Université de Bordeaux I, Talence, and Eötvös Loránd
University, Department of Analysis I, Budapest, on the last page, which
records "Received on 15. 2. 1978". The held file is the scan in the
Polish digital mathematics library,
`https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37133.pdf`, fetched
2026-09-22. It has 7 landscape PDF pages: PDF page 1 carries page 363
alone, PDF pages 2–6 carry pages 364–373 two to a page, and PDF page 7
carries page 374 beside page 375, the first page of the following
article, so the article is complete. The scan is image-only: no page has
a text layer, so everything must be read on the page images; no page prints a
copyright, usage or license notice, and at the card's first filing no
redistribution grant had been verified. Held as
[dupain_sos_1980_one_sided_discrepancy_boundedness.pdf](dupain_sos_1980_one_sided_discrepancy_boundedness.pdf):
403,007 bytes, SHA-256
`afc3a6fc0ca1c250ae75621c4130c866e16159f39f6fbc3bb26cab02c400c5b1`. IMPAN's
article page, read on 2026-10-02, offers the PDF "Free download under CC-BY
license", no version named (https://doi.org/10.4064/aa-37-1-363-374), and that
page grant decides the term.

## Digest and reading status

Page 363 defines, for 0 ≤ a < b < 1, Δ_N([a, b); α) =
Σ_{n=1}^{N} χ_{[a,b)}({nα}) − (b − a)N, with {nα} the fractional part of
nα and χ_{[a,b)} the indicator of [a, b), and sets
R(α) = {β : β = {kα} for some nonzero integer k}. It recalls that
Δ_N([a, b); α) stays bounded in N exactly when b − a lies in R(α),
sufficiency by Hecke [7] and necessity by Kesten [8] — the
characterization carded as
[[library/kesten_1966_bounded_remainder/theorem_4|Kesten's Theorem 4]] —
and asks when Δ_N is bounded on one side although b − a ∉ R(α). The
recalled precedents: Σ_{n≤N} {nα} − N/2 is Ω(log N) (Ostrowski [13]) yet
can be bounded on one side (Sós [15]); Δ_N([a, b); α) unbounded but
bounded on one side was observed by Sós [16], [17] and Monteferrante;
Dupain [3], [4] proved the three results the paper restates on page 364:
if a_{2n−1} = 2 for every n ≥ 1 and Σ 1/a_{2n} converges then
Δ_N([0, 1/2); α) is bounded from below; if α has unbounded partial
quotients there are β ∉ R(α) with Δ_N([0, β)) bounded on one side; for
α = (√5 − 1)/2 no β ∉ R(α) has Δ_N([0, β)) bounded from above.

Conventions (page 365, "Notations and some previous results").
α = [0, a_1, a_2, …], so 0 < α < 1 and the partial quotients are indexed
as usual; the convergents are not: (7) sets p_n/q_n = [0, a_1, …, a_{n−1}]
with q_{n+1} = a_n q_n + q_{n−1}, p_{n+1} = a_n p_n + p_{n−1} and, from
(9), q_0 = 0, so q_1 = 1 and q_2 = a_1 — the paper's q_{n+1} is the q_n of
the usual convention (q_0 = 1, q_1 = a_1) that the neighbouring
Ying–Zheng card uses, and the parity of a convergent index flips between
the two. Further θ_n = q_n α − p_n with θ_{n+1} = a_n θ_n + θ_{n−1} and,
from (8), θ_0 = −1; (8) λ_n = |θ_n| = (−1)^{n+1} θ_n and
Σ_{ν≥0} a_{k+2ν} θ_{k+2ν} = −θ_{k−1} for k ≥ 1; (9)
Σ_{ν=0}^{n} a_{k+2ν} q_{k+2ν} = q_{k+2n+1} − q_{k−1} for k ≥ 1; (10)–(12)
every positive integer N is uniquely N = Σ_{k=1}^{m} d_k q_k with
0 ≤ d_1 ≤ a_1 − 1, 0 ≤ d_k ≤ a_k for k ≥ 2 and d_k = 0 whenever
d_{k+1} = a_{k+1} — the numeration carded at
[[library/ostrowski_1922_hamburg/_index|Ostrowski (1922)]], in the
shifted indexing.

Theorem A (page 364). Let α be irrational with bounded partial
quotients. Δ_N([0, β); α) is bounded above exactly when nonnegative
integers k, n exist with (1) β ≡ {kα} − r{q_{2n+1}α} (mod 1), (2)
0 ≤ k < q_{2n+2}, and (3) 0 ≤ r ≤ 1 with r a_{2ν} a nonnegative integer
for every ν > n (footnote (1): for r = p/q in lowest terms, q divides
a_{2ν} for ν > n). It is bounded below exactly when nonnegative
integers k, n exist with (4) β ≡ {kα} + r{−q_{2n}α}, where
{−q_0 α} is set to 1, (5) 0 ≤ k < q_{2n+1}, and (6) 0 ≤ r ≤ 1 with
r a_{2ν+1} a nonnegative integer for every ν ≥ n; display (4) carries no
printed "mod 1", display (1) does. Theorem B (page 364). For an
arbitrary irrational α, a β given by (1)–(3), resp. (4)–(6), has
Δ_N([0, β); α) bounded from above, resp. from below. The paragraph
introducing the two theorems states their range, quoted because the
wording carries the split: "The 'sufficient' part remains true for
arbitrary irrational α but not the 'necessary' part" (page 364); the
same paragraph says the theorem includes results 1 and 3 above. The
Remark closing the proofs (page 373) asserts, without proof in the
paper, that Lemma 3 holds without bounded partial quotients and Lemma 5
with only (a_{2n}) bounded, so that Theorem A's conclusion holds when
only (a_{2n}) is bounded, for boundedness from above, resp. only
(a_{2n+1}), for boundedness from below.

Corollaries (heading and standing hypothesis at the foot of page 364,
I–III on page 365), for irrational α with partial quotients (a_n).
I. If a_{2n+1} is even for every n ≥ 0 then Δ_N([0, 1/2); α) is bounded
from below; if a_{2n} is even for every n ≥ 1 then Δ_N([0, α/2); α) and
Δ_N([0, 1 − α/2); α) are bounded from above (the paper points back to
result 1). II. If gcd(a_{2n}, a_{2n+2}, …) = 1, resp.
gcd(a_{2n+1}, a_{2n+3}, …) = 1, for n = 1, 2, …, then Δ_N([0, β); α) is
one-sidedly bounded, above resp. below, exactly when it is bounded, that
is exactly when β = {kα} for some integer k (pointing back to result 2).
III. If α has bounded partial quotients, the set of β with one-sidedly
bounded Δ_N([0, β); α) is countable; footnote (3) asserts without proof
that for unbounded partial quotients it can have the cardinality of the
continuum.

Proofs (pages 366–373), read for structure only. Page 366 recalls the
expansion β = Σ_{k≥1} b_k θ_k of every β with −α ≤ β < 1 − α under the
digit conditions (14)–(16) (Descombes [2], Sós [18], Lesca [11], [12]),
lists its properties (17)–(20), and restates (1)–(3), resp. (4)–(6), as
tail conditions (21), resp. (22), on the digits b_ν; page 367 writes
Δ_N(β) for Δ_N([0, β); α) and states the explicit formula (23)–(24) for
it from Sós [17], with consequences (25)–(28) running onto page 368.
Lemmas 1–4 (pages 368–371) give the necessity half of Theorem A for
boundedness from above, concluded on page 372; Lemma 5 (pages 372–373)
gives Theorem B, and the sufficiency half of Theorem A is Theorem B; the
case of boundedness from below is said to run analogously. No proof step
was checked. One printed cross-reference was noticed: the first sentence
of page 367 names (3)–(6) and (6)–(8) as the conditions the proofs
replace by (21) and (22), while the equivalence at the foot of page 366
names (1)–(3) and (4)–(6). The reference list (pages 373–374) has 18
entries: [7] is Hecke (1922), [8] Kesten (1966), [13] Ostrowski (1922),
[3] and [4] Dupain's earlier papers on the same question (the second
printed "to appear"), and [15]–[18] Sós.

**Hooks.**
[[research/spine_potential/g1_tower_kill_l527/doors/kesten_timetable_discrepancy/_index|L527's walled kesten_timetable_discrepancy door]]
names "Kesten/Dupain-Sos bounded-remainder discrepancy machinery" as the
route it priced against the deep-horn timetable and cites this card as
holding the paper as a journal scan, claims checked for Theorems A and B;
it transcribes no statement of the paper, so there is nothing of its
record to set against the print beyond that description, which agrees
with it. What
the machinery supplies, read here, is the two-sided characterization
(bounded remainder exactly for lengths in R(α)) and, for intervals
[0, β) anchored at 0, the one-sided criterion of Theorems A and B in
terms of k, r and the parity classes of the partial quotients; the door
is walled by a cofinality-vs-rate mismatch it records independently of
these statements, so no proof path consumes them, as the door says. The Kesten
half of the machinery is
[[library/kesten_1966_bounded_remainder/_index|Kesten (1966)]], the
paper's reference [8], whose Theorem 4 is the characterization page 363
recalls; reference [13] is the Ostrowski paper carded at
[[library/ostrowski_1922_hamburg/_index|Ostrowski (1922)]], whose
Allouche–Shallit note names a Dupain (1979) paper among applications of
the numeration to discrepancy — whether that is reference [4] here,
printed "to appear", was not checked;
[[library/grepstad_lev_2014_bounded_discrepancy_rotation/_index|Grepstad–Lev (2014)]]
treats bounded remainder sets for rotations on the same shelf; and
[[library/ying_zheng_2022_bounded_remainder/_index|Ying–Zheng (2022)]]
treats the same one-sided question for rational β = h/k and every
irrational α in the usual convergent indexing; the two criteria have not
been compared here. The shelf guide
[[library/dynamics_symbolic|dynamics_symbolic]] lists this card with its
read status. No claim consumes the paper.

**Read status: claims checked** for the definition of Δ_N and R(α) with
the Hecke–Kesten characterization (page 363), the recalled results 1–3
and the range paragraph (page 364), Theorems A and B with displays
(1)–(6) and footnote (1) (page 364), Corollaries I–III with footnotes
(2) and (3), the conventions (7)–(9) and the representation (10)–(12)
(page 365), and the Remark (page 373), each read clause by clause on
the page images, the scan having no text layer. Pages 366–373 were read
for structure only: no proof is verified, Lemmas 1–5 are not consumed,
and the assertions of the Remark and of footnote (3) are recorded as the
paper's, not established here. No consumer transcribes a statement, so
no consumer transcription was compared with the print. No result page
is extracted.
