---
name: library/sankilampi_vaananen_2007_heine_series_algebraic_points
title: "Sankilampi–Väänänen (2007): values of Heine series at algebraic points"
desc: |
  O. Sankilampi and K. Väänänen (2007), Results Math. 50, 141–153: for a
  number field K, a place v with |q|_v < 1 and the Heine series f (1)
  with P(x) = x^d, the values 1, f^<u>(α_t q^p) of the ϑ-derivatives
  at algebraic α_t are linearly independent over K, with a measure (8)
  of exponent θ = (s/s_v) M/(M − γ(M − 1)) under the window
  γ < M/(M − 1) (5), M from (6)–(7) (Theorem 1, page 142); the SV 2007
  print of L527's vw_measure_dividend route. PDF held; Theorem 1 claims
  checked, proof unread.
tags: []
sources: []
license: reserved
created: 2026-09-22T19:22:22Z
updated: 2026-09-22T19:22:22Z
---

# Sankilampi–Väänänen (2007): values of Heine series at algebraic points

[[library/_index|..]]

[[library/sankilampi_vaananen_2007_heine_series_algebraic_points/sankilampi_vaananen_2007_heine_series_algebraic_points.pdf|sankilampi_vaananen_2007_heine_series_algebraic_points.pdf]]: ...

***

## Source and access

Olli Sankilampi and Keijo Väänänen, *On the values of Heine series at
algebraic points*, Results in Mathematics **50** (2007), 141–153. DOI
[10.1007/s00025-006-0240-2](https://doi.org/10.1007/s00025-006-0240-2).
The first page prints the running head "Result.Math. 50 (2007),
141–153", "© 2007 Birkhäuser Verlag Basel/Switzerland",
"1422-6383/010141-13, published online March 26, 2007", the DOI, the
title, the authors, the abstract, "Mathematics Subject Classification
(2000). Primary 11J72; Secondary 11J82" and the keywords "Heine series,
measure of linear independence"; the last page gives the authors'
address (Department of Mathematical Sciences, University of Oulu). The
held file is the publisher's PDF, Springer's per-article download,
fetched 2026-09-22 through
`https://doi.org/10.1007/s00025-006-0240-2` (the paper is not open
access; the file prints no license notice, and this card claims no
redistribution right). It has 13 PDF pages carrying the printed pages
141–153, the publisher's typeset file (dvips and Acrobat Distiller,
2007) with a text layer that drops the blackboard-bold letters and some
symbols, so displays must be read on the page images; no download stamp
or license notice is printed. Held as
[sankilampi_vaananen_2007_heine_series_algebraic_points.pdf](sankilampi_vaananen_2007_heine_series_algebraic_points.pdf):
185,685 bytes, SHA-256
`42d303d8aeaea372aa5e05a51f99e463ee90a561d9a85bb7d700b0168ee25ffa`.

The paper's reference [12] is the paper carded at
[[library/vaananen_wallisser_1991_jnt/_index|Väänänen–Wallisser (1991)]];
its reference [7], Koivula–Sankilampi–Väänänen, JP J. Algebra Number
Theory Appl. 6 (2006), 85–101, which the paper says treated the
Tschakaloff case Q(x) ≡ 1 in the archimedean and p-adic cases, is a
separate work, not held, as are Katsurada's Math. Ann. 284 (1989) and
Stihl's Math. Ann. 268 (1984) papers whose Padé constructions the proof
generalizes. On the shelf the paper's neighbours are
[[library/vaananen_wallisser_1989_tschakaloff_independence/_index|Väänänen–Wallisser (1989)]],
[[library/amou_matala_aho_vaananen_2007_siegel_shidlovskii_qdifference/_index|Amou–Matala-aho–Väänänen (2007)]],
[[library/rochev_2010_q_hypergeometric_measures/_index|Rochev (2010)]],
whose introduction cites this paper as its reference [4], and
[[library/vaananen_2009_arithmetic_properties_qseries/_index|Väänänen (2009)]].

## Digest and reading status

The paper proves one theorem, Theorem 1 on page 142, whose setup fills
page 141; both were read clause by clause on the page images. Let K be
an algebraic number field and d, n, N natural numbers with N ≤ n < d.
The print writes N\{0} where it excludes zero (for the β_j and for U),
so its natural numbers include 0 and n = N = 0 is admitted; page 143
reads the same way, presenting the case Q(x) ≡ 1 as a special case of
the theorem. Let q and b_j (j = N + 1, ..., n) lie in K with b_j ≠ q^k
for every k = 0, −1, −2, ... (the ≠ is lost in the text layer), and let
f(z) = Σ_{k≥0} (Π_{j=0}^{k−1} P(q^j) / Π_{j=0}^{k−1} Q(q^j)) z^k (1)
with P(x) = x^d and
Q(x) = (1 − q^{β_1} x) ⋯ (1 − q^{β_N} x)(1 − b_{N+1} x) ⋯ (1 − b_n x)
(2), β_1, ..., β_N nonzero natural numbers. Heights are absolute:
h(α) = Π_w max{1, |α|_w^{s_w/s}} over the places w of K, with
s = [K : Q], s_w = [K_w : Q_w] and the valuations normalized in the
usual way, and for a vector α in K^k the same product with
|α|_w = max_i |α_i|_w (page 141). Fix a place v of K with |q|_v < 1;
then f and its derivatives converge in K_v and satisfy a q-difference
equation (3) of order d in the shift J_z f(z) = f(qz), and the paper
sets γ = γ(q, v) := (s log h(1/q)) / (s_v log |1/q|_v) (4),
ϑ_z = z d/dz and f^<u> = ϑ_z^u f (page 142). Theorem 1: for nonzero
α_1, ..., α_D in K with α_i/α_j ∉ q^Z for all i ≠ j and a positive
integer U, if γ < M/(M − 1) (5), where
M := (d / (2(d − n)²)) {(1 + 2dDU)(d − n) + n² DU − N + √M̃} (6) and
M̃ := (n + n² DU − N − d)² + 4(d − n)(1 + dDU)(n² DU − N) +
4d² D² U² (d − n)² (7), then the dDU + 1 numbers 1 and f^<u>(α_t q^p)
(p = 0, ..., d − 1; t = 1, ..., D; u = 0, ..., U − 1), elements of K_v,
are linearly independent over K; and for every ε > 0 there is a
positive constant H_0 = H_0(v, q, α, d, D, U, f, ε) such that every
nonzero V = (A, B^{(0,1,0)}, ..., B^{(d−1,D,U−1)}) in K^{dDU+1}
satisfies |A + Σ_{p,t,u} B^{(p,t,u)} f^<u>(α_t q^p)|_v >
H^{−θ−ε} · max{1, |V|_v} (8), with H = max{h(V), H_0} and
θ = (s/s_v) · M/(M − γ(M − 1)). Here h(V) and |V|_v are the vector
height and vector absolute value of page 141. The exponent is one
formula at every place; the place enters through s_v, through γ(q, v)
and through the factor max{1, |V|_v}. The abstract (page 141)
announces the results "both in the archimedean and p-adic case".

The remarks of pages 142–143 that the consumers lean on: the theorem
generalizes Katsurada [6] and Stihl [10], who worked over K = Q or an
imaginary quadratic field with the archimedean metric; for
q = r_1/s_1 in Q at the infinite place,
γ = log|s_1| / (log|s_1| − log|r_1|) = 1/(1 − γ_1) with
γ_1 := log|r_1| / log|s_1|, and in that special case (q rational, v the
infinite place) the print says its measure and Katsurada's [6] bound
coincide; the theorem also generalizes Theorem 1 of [7]
(Koivula–Sankilampi–Väänänen 2006), the Tschakaloff case Q(x) ≡ 1 at
archimedean and p-adic places; n < d excludes the q-exponential case
P(x) = x, Q(x) = 1 − qx; γ ≥ 1 always, and γ = 1 when K = Q or
imaginary quadratic, v is infinite and q^{−1} is an integer of K, when
K = Q, v = p and q = p^l with l a positive integer, and when K = Q(q)
with q^{−1} a PV-number, so (5) holds in those cases; at γ = 1 the
exponent grows like c(d) D, against c_1(d) D³ in [11] and c_2(d) D² in
[13]; and since ϑ_z^u is an integer combination of the z^k (d/dz)^k
with leading coefficient 1, the theorem holds with the ordinary
derivatives f^{(u)}(α_t q^p) in place of the ϑ-derivatives. The proof
generalizes [7]: Section 2, "Padé approximations" (pages 143–148),
builds on the second-kind Padé approximations of Katsurada [6] and
states four lemmas (Lemma 1, page 143; Lemma 2, page 144; Lemmas 3–4,
page 147), taking Lemma 1 and Lemma 4 from [6], proving Lemma 2 itself
(pages 145–146), and for Lemma 3 citing [6] at the infinite place and
arguing along [7] and [12] at a finite place; Section 3, "Proof of
Theorem 1" (pages 148–152), uses absolute heights along [4] and [11];
its last display (page 152) bounds (s_v/s) log|L|_v below by
−((1 − γ(1 − Γ))^{−1} + c_16 ε) log H + (s_v/s) log_+ |V|_v for the
parameter Γ that (40) on page 151 defines as 1/M, with M from (6),
which is where the shape of θ comes from. The references (page 152)
are thirteen items; [12] is the paper carded at
[[library/vaananen_wallisser_1991_jnt/_index|Väänänen–Wallisser (1991)]].

**The specialization the consumers cite, checked against (6)–(7).** At
d = 1, n = N = 0 (Q ≡ 1, so f is the Tschakaloff series
Σ_{k≥0} q^{k(k−1)/2} z^k) and U = 1, the print gives M̃ = 1 + 4D² and
M = (1 + 2D + √(1 + 4D²))/2. At D = 1 this is M = φ² = (3 + √5)/2
≈ 2.618 with window M/(M − 1) = φ ≈ 1.618; at D = 2 it is M̃ = 17,
M = (5 + √17)/2 ≈ 4.562 and M/(M − 1) = (√17 + 1)/4 ≈ 1.2808. With
Γ(D, 0) = (2D + 1 − √(1 + 4D²))/(2D), the window the
[[library/vaananen_wallisser_1991_jnt/_index|Väänänen–Wallisser (1991)]]
card records, M = 1/Γ(D, 0) exactly. That d = 1 is admitted rests on
the reading of the print's natural numbers above.

**The exponent in the consumers' variable.** Put g := 1 − 1/γ. For
K = Q this is 1 + log|q|_v / log H(q), H(q) = max{|r_1|, |s_1|} for
q = r_1/s_1 in lowest terms (the absolute height of page 141 over Q):
at v = ∞ it is the print's γ_1, and at a finite place it is the γ of
the Väänänen–Wallisser (1991) card. In g the window (5) reads
g < 1/M, and at s = s_v the exponent reads
θ = M(1 − g)/(1 − Mg) = 1 + (M − 1)/(1 − Mg). For a nonzero integer
coefficient vector V over K = Q, h(V) = max_i |V_i|, so
H = max_i |V_i| once that exceeds H_0; the factor max{1, |V|_v} is 1 at
a finite place and max_i |V_i| = H at the infinite place. Read against
max_i |V_i|, the printed bound (8) therefore has exponent
θ = 1 + (M − 1)/(1 − Mg) at a finite place and θ − 1 = (M − 1)/(1 − Mg)
at the infinite place. At d = 1, n = N = 0, U = 1 the finite-place
exponent is 1 + (2D − 1 + √(1 + 4D²)) / (2 − g(2D + 1 + √(1 + 4D²))),
the θ(γ, D) the Väänänen–Wallisser (1991) card records from its print.
These are this card's readings of the printed display (8) and of the
page-141 definitions, not the print's wording, and no consumer was
changed on their account.

**Hooks.** No theory page consumes a statement of this paper; the
research pages below use it at their own standing, and this reading
changed none of them.
[[research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|L527's vw_measure_dividend route]]
pins the paper as "SV 2007", the print that states general K and
general place with the measure included — as printed (K any algebraic
number field, v any place with |q|_v < 1, the measure (8)); names it as
its one-read confirmation target for its surcharge question, whether
the finite-place exponent is one more than the archimedean one; and
anchors its triangulation on the zbMATH review's M-formula,
M = 1/Γ(D, 0) with the minimal case M = φ² and window φ, and M̃ = 17
with M/(M − 1) = (√17 + 1)/4, all of which (6)–(7) reproduce at d = 1,
n = N = 0, U = 1 as computed above. Its lane identity
θ = (M − 1)/(1 − Mγ) is Rochev's (1.4), carded at
[[library/rochev_2010_q_hypergeometric_measures/_index|Rochev (2010)]],
not this print's; in the variable g the printed exponent at s = s_v is
that expression plus one, and the printed display (8) puts the plus one
at the finite places and not at the infinite place for integer
coefficient vectors, the shape the route's own derivation-audit answer
(μ = 1 + θ at finite places) asserts. Whether the route's γ at its
corridor flagship is this g, and its numerical enclosures, were not
checked here.
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|L527's tschakaloff_ramp_seed_irrationality lead]]
lists the paper among its primary trails as held and claims checked;
cites the
window constant M̃ = 17 with threshold (√17 + 1)/4, the D = 2
specialization above, whose value 1.28077640… lies in the lead's
enclosure (1.280776250, 1.280776500); and in its shelf list places
Theorem 1 with its window (5) on page 142 (as printed), gives the
window γ < M/(M − 1) (as printed) and says the window covers log₂3
"iff M = 2 in the minimal case" with M unpinned: the print pins the
minimal case (d = D = U = 1, n = N = 0) at M = φ², whose window
φ ≈ 1.618 exceeds log₂3 ≈ 1.585, and (5) admits γ = log₂3 for every
M < log₂3/(log₂3 − 1) ≈ 2.71, so the lead's condition is the one for
the window to equal 2, not the one for it to cover log₂3. Its
"window ladder-only" description of the shelf matches the print's
points α_t q^p.
[[research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window/_index|The cyclotomic_hankel_2adic_window route]]
lists the paper in its three-print wall with the same D = 2
specialization (M̃ = 17, threshold (√17 + 1)/4) as terminating on the
strip's lower boundary — the ramp lead names that boundary
Γ(2, 0) = (5 − √17)/4, which is 1/M at D = 2 by the computation above,
so in this card's variable the window there reads g < 1/M — and files
the paper on the archimedean side of its survey; Theorem 1 is stated
at every place v of K with |q|_v < 1, the p-adic places included, with
the same window (5), so the print itself is not archimedean-only — a
fact about the two records, the route's survey line not changed here.
[[library/rochev_2010_q_hypergeometric_measures/_index|Rochev (2010)]]
and its
[[library/rochev_2010_q_hypergeometric_measures/theorem_1|Theorem 1 page]]
relay Rochev's introduction, which cites this paper as its [4] beside
Katsurada's larger M for non-monomial P, a bibliographic remark; this
print keeps P(x) = x^d.
[[library/vaananen_2009_arithmetic_properties_qseries/_index|Väänänen (2009)]]
and the ramp lead's literature audit name the 2006
Koivula–Sankilampi–Väänänen paper, a different work.

**Read status: claims checked** for Theorem 1 (page 142) with its
hypotheses (5)–(7), its measure (8) and θ; for the setup of page 141
(the series (1), the polynomials (2), the condition on the b_j, the
height conventions and s, s_w); for the definitions (3)–(4) and f^<u>
on page 142; and for the remarks of pages 142–143 (the rational-q
identity for γ, the generalization and exclusion remarks, γ ≥ 1 and the
γ = 1 cases, the ϑ-to-ordinary-derivative remark), all read clause by
clause on the page images of pages 141–143. The reference list and the
closing display were read on the page image of page 152 to locate the
proof's end; the lemma headings of pages 144–147, the sentences that
attribute Lemmas 1, 3 and 4 to their sources and the end of Lemma 2's
proof on page 146 were read on those page images, as was the
definition (40) of Γ on page 151; the section start on page 148 was
located in the text layer only. Unread: the proof, Sections 2–3
(pages 143–152) beyond those headings, attributions and that
definition — the statements of Lemmas 1–4 and the parameters (9)–(39)
are unchecked, and (40) is read only as a definition, not derived — so
the theorem is consumed as a published statement and no proof grade is
claimed; no result page is extracted.
