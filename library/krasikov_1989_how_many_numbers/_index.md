---
name: krasikov_1989_how_many_numbers
title: "Krasikov (1989): How many numbers satisfy the 3x+1 conjecture?"
desc: |
  Ilia Krasikov, *How many numbers satisfy the 3x+1 conjecture?*, Internat. J.
  Math. Math. Sci. 12 (1989) 791-796 (doi 10.1155/S0161171289000979). The
  publisher's PDF is held; claims checked: Theorem 1 (theta(x) > c x^{3/7}
  under the shortcut map), the mod-9 split of the inverse map with U_1-U_4,
  Lemmas 1-4 and the system (2.4)-(2.5); proofs unread. Ancestor of the
  Applegate-Lagarias II and Krasikov-Lagarias 2003 inequalities. Hooks:
  Wirsching (1996), L563's re-base route, L40, L52 and L149.
tags: []
sources: []
license: CC-BY-3.0
created: 2026-07-23T19:53:05Z
updated: 2026-12-04T03:28:21Z
---

# Krasikov (1989): How many numbers satisfy the 3x+1 conjecture?

[[_index|..]]

[[krasikov_1989_how_many_numbers/krasikov_1989_how_many_numbers.pdf|krasikov_1989_how_many_numbers.pdf]]: ...

***

## Source

The publisher's PDF is held: fetched from
`https://onlinelibrary.wiley.com/doi/pdfdirect/10.1155/S0161171289000979?download=true`,
the open-access journal's file as served by Wiley. The printed pages 792–796
carry Wiley's download stamp in the right margin, quoted as printed: "6396,
1989, 4, Downloaded from
https://onlinelibrary.wiley.com/doi/10.1155/S0161171289000979, Wiley Online
Library on [21/09/2026]. See the Terms and Conditions
(https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library
for rules of use; OA articles are governed by the applicable Creative Commons
License"; page 791 carries no stamp. It has 6 PDF pages carrying the printed
pages 791–796, with a text layer; the first page records "Received March 25,
1988 and in revised form December 12, 1988". Held as
[krasikov_1989_how_many_numbers.pdf](krasikov_1989_how_many_numbers.pdf).
The stamp names no specific Creative Commons license; the
publisher's Crossref record for the version of record, read on 2026-10-02, names
the Creative Commons Attribution 3.0 license
(http://creativecommons.org/licenses/by/3.0/;
https://api.crossref.org/works/10.1155/S0161171289000979), and that record
decides the term.

## Digest and reading status

Ilia Krasikov, *How many numbers satisfy the 3x+1 conjecture?*,
Internat. J. Math. Math. Sci. 12 (1989) 791-796
(doi 10.1155/S0161171289000979). The held file's six PDF pages carry the
printed pages 791–796 (file page = printed page − 790); page numbers below
are printed ones. The text layer drops subscripts, superscripts and the
relation signs, so every statement below was read from page images
rendered from the held file.

**What the paper proves.** The map is the shortcut map T of display (1.1)
on page 791: T(a) = (3a + 1)/2 for odd a and a/2 for even a on the positive
integers, with the conjecture that every trajectory reaches the cycle
(1, 2). On page 792 θ(x) is the number of u ≤ x whose trajectory reaches 1,
and Crandall's earlier bound θ(x) > c x^r is recalled with r about 0.05.
Theorem 1 (page 795) states θ(x) > c_2 x^{3/7} for a constant c_2 the
statement does not describe: it names no range of x and no value or sign
of c_2. The introduction (page 792) says the proof gives more: for every
v ≡ 1 or 2 (mod 3) that lies on no cycle and every x ≥ 1, the number of
n ≤ vx that reach v at some step k ≥ 1 (v itself is not counted, whereas
θ's definition allows k = 0) is at least c_0 x^{3/7}, with c_0 a positive
constant independent of v. As printed the bound fails for x near 1, because
v itself is not counted: for v = 7 the least n that reaches 7 at a step
k ≥ 1 is 9, so no n ≤ 7x does when x < 9/7. The proof (page 795) records
the exponent
log_2 λ ≈ 0.436, λ ≈ 1.3534 being the greatest root of the equation
1 = λ^{−6} + λ^{α−5} + λ^{α−4} in which α = log_2 3, and weakens it to the
round 3/7 ≈ 0.4286; the root and its logarithm recompute as printed, which
checks two printed numbers and not the induction that produces them.

**Objects and conventions (pages 792–793).** G is the directed graph on the
positive integers with an edge from T(v) to v; G(v, x) is the set of n whose
trajectory hits v while staying ≤ x at every step (empty when x < v), and
G(v) = G(v, ∞), a tree when v lies on no cycle. The inverse map U of
display (2.1) sends a to 2a when a ≡ 0 or 1 (mod 3) and to the pair
{2a, (2a − 1)/3} when a ≡ 2 (mod 3); only the class 2 (mod 3) has two
preimages, so the paper works modulo 9. For a complete residue system S_n
modulo 3^n, R_n^i is its part ≡ i (mod 3) and R_n^2 splits by residue
modulo 9 into Q_n^2, Q_n^5 and Q_n^8. U maps R_n^0 onto itself and R_n^1
onto R_n^2, both bijectively; on R_n^2 its action is the four operators
U_1(a) = 4a on R_n^2, U_2(a) = (2a − 1)/3 from Q_n^5 to R_{n−1}^0,
U_3(a) = (4a − 2)/3 from Q_n^2 to R_{n−1}^2, and U_4(a) = (2a − 1)/3 from
Q_n^8 to R_{n−1}^2. Lemma 1 (page 793): U_1 is a bijection of R_n^2 with
itself under which every class has least period 3^{n−1}; U_3 is a bijection
of Q_n^2 with R_{n−1}^2 and U_4 one of Q_n^8 with R_{n−1}^2. Lemma 2
(page 793) is the sentence "If v ∈ R_n^0 then G(v) is a chain." — the
preceding line gives the reason, that the only U-image of a multiple of 3 is
its double, so the predecessors of v ≡ 0 (mod 3) are v, 2v, 4v, … and
nothing else.

**The difference inequalities (pages 793–794).** For v ≡ m (mod 3^n) the
paper writes f_n^m(v, x) = |G(v, x)|; for v ≤ x, display (2.2) gives
f = 1 + ⌊log_2(x/v)⌋ when m ≡ 0 (mod 3) and (2.3) gives
f_n^m(v, x) = 1 + f_n^{2m}(2v, x) when m ≡ 1 (mod 3). With W the vertices on
no cycle, φ_n^m(y) is the infimum of f_n^m(v, 2^y v) over v ∈ W with
v ≡ m (mod 3^n); the paper notes that for m ≡ 2 (mod 3) a tree G(u) always
contains some v ≡ m (mod 3^n), since the doublings of a vertex stay in the
tree and 2 is a primitive root modulo 3^n. Lemma 3: φ_n^m is nondecreasing
in y. Lemma 4 (page 794) is the system (2.4), for y ≥ 0 and
α = log_2 3 ≈ 1.585:
φ_n^m(y) ≥ φ_n^{4m}(y − 2) + φ_{n−1}^{(4m−2)/3}(y + α − 2) for m ∈ Q_n^2;
φ_n^m(y) ≥ φ_n^{4m}(y − 2) + φ_{n−1}^{(2m−1)/3}(y + α − 1) for m ∈ Q_n^8;
φ_n^m(y) ≥ φ_n^{4m}(y − 2) + ⌊y + α⌋ for m ∈ Q_n^5; together with (2.5),
which sets φ_{n−1}^m(y) to the minimum of φ_n over the three lifts m,
m + 3^{n−1}, m + 2·3^{n−1}. Two print details: the Q_n^8 line of (2.4)
prints its superscript with the letter v, (2v − 1)/3, where the class
variable m stands elsewhere in the display (the proof on page 795 uses
(2v − 1)/3 for the integer v ≡ m), and the reference list on page 796 dates
Crandall's Math. Comp. 32 paper 1972 where the held descendants print 1978.
Theorem 1 is the n = 2 case (classes modulo 9) of the system solved by
hand; the proof of Lemma 4 on pages 794–795 treats the Q_n^5 and Q_n^8
lines and omits the Q_n^2 line as similar. The closing remark (pages 795–796)
averages over the classes modulo 3^{n−1}, F_n(y) = 3^{−n+1} Σ φ_n^m(y) over
m ∈ R_n^2, derives F_n(y) ≥ F_n(y − 2) + (1/3) F_{n−1}(y + α − 2) +
(1/3) F_{n−1}(y + α − 1), notes that the limit equation
1 = λ^{−2} + (1/3)(λ^{α−2} + λ^{α−1}) has λ = 2 as its least positive
root, and expects, without proof, exponents r_n → 1 as n → ∞.

**Descendants.** What follows was located in the held descendants' text
layers and, apart from Part II's page-434 sentence on the splitting rule,
not read on their page images here. Each lists this paper among its
references — reference 5 of
[[applegate_lagarias_1995_density_bounds_1/_index|Applegate–Lagarias
I]], reference 3 of
[[applegate_lagarias_1995_density_bounds_2/_index|Applegate–Lagarias
II]] and reference [4] of
[[krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov–Lagarias
2003]]. Part II builds its level-k systems on Lemma 4's inequalities, says
that its k = 2 splitting rule, which reproduces λ = 1.3534, agrees with the
rule this paper implicitly used (its page 434), and names the page-796
expectation Krasikov's conjecture; the 2003 paper restates the system as
its Proposition 2.1, and its card records the x^0.84 bound. Only those
descendants enter the proof chain, at
[[../wiki/theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83's asymptotic
size floor]]; no claim card consumes this paper.

**Hooks.**
[[wirsching_1996_predecessor_sets_combinatorial_structure/_index|The
Wirsching (1996) card]] transcribes Wirsching's page-276 remark that for
a ≡ 0 (mod 3) the predecessor set is {2^n a}, which Wirsching calls exactly
Lemma 2 of Wirsching's reference [4], this paper. The print agrees: Lemma 2 states
that G(v) is a chain for v ≡ 0 (mod 3), the line before it identifies the
chain as the doubling orbit, and both papers use the same shortcut map;
the set form is Wirsching's rendering of a lemma stated about the graph.
That card consumes no statement of this paper.
[[../wiki/research/wall/wallk/mirror_calculus_package_l563/routes/published_rebase_imports/_index|L563's
published_rebase_imports route]] (tier-0 research) names "Krasikov's mod-9
trichotomy" as the published home of its forced peel's letter-forcing law
and cites display (2.1) of this paper, beside Wirsching's DCDS display
(1.3), as the published local rule behind L564(1)'s duality. Both agree
with the print: the trichotomy is the split R_n^2 = Q_n^2 ∪ Q_n^5 ∪ Q_n^8
with U_2, U_3, U_4 and Lemma 1 on page 793, and the local rule of the
inverse map is display (2.1) on page 792, refined into the unnumbered
operators U_1–U_4 on page 793 (the print numbers its displays (1.1) and
(2.1)–(2.5) only).
[[../wiki/theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40's
prior-art paragraph]] compares its explicit root-uniform floor with the
page-792 general-target statement, read with v counted as the counts
|G(v, x)| count it and transferred to the charter map through
Pred_T(m) ⊂ Pred_C(m).
[[../wiki/theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52's
significance and honesty paragraphs]] credit the counts |G(v, x)|, the
functions φ_n^m with Lemma 3's monotonicity, and Lemma 4's system (2.4)
with the three-lift minimum (2.5) as the shortcut-map originals of the
k = 2 class system L52 re-derives on the charter map C, and compare
L52's exponent 27/64 and its threshold linear in the root with the
page-792 general-target statement, read with v counted.
[[../wiki/theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149's
dependency-shape paragraph]] credits the counts |G(v, x)|, the functions
φ_n^m, Lemma 4's system (2.4) with (2.5), and Lemma 1(i) at n = 4 as the
shortcut-map originals of its C-native class system and of Lemma D4(ii)
with the residue sweep in D4(iii). All three are comparison or credit,
not consumption, and all three disclose this card's claims-checked
status. On
[[collatz_analytic|the analytic shelf]] the card carries a digest
row. The
[[erdos_1964_arithmetical_tauberian_theorems/_index|Erdős–Ingham (1964)
card, as context for the dilation inequalities]] and
[[../wiki/problems/collatz/collatz_conjecture/claims/1988_12_12_krasikov|the
conjecture's claim page for this paper's bound]] also name it.

**Read status: claims checked** for the statements consumed or framed
above — display (1.1) and the definition of θ (pages 791–792), the graph G,
G(v, x) and display (2.1) (page 792), the residue split with U_1–U_4,
Lemma 1, Lemma 2, the definition of f_n^m and displays (2.2)–(2.3)
(page 793), the definition of φ_n^m, Lemma 3 and Lemma 4 with (2.4)–(2.5)
(page 794), Theorem 1's statement (page 795) and the page-792 statement for
a general target v — each read clause by clause on the page images.
**Unread:** every proof (the proof of Lemma 4, which omits the Q_n^2 case;
the proof of Theorem 1, whose induction and initial condition were not
followed; the derivation in the closing remark), so no proof grade applies;
the constants λ ≈ 1.3534 and log_2 λ ≈ 0.436 are recorded as printed with
the arithmetic recomputation noted above. Proofs not verified.
