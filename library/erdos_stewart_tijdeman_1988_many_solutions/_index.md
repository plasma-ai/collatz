---
name: erdos_stewart_tijdeman_1988_many_solutions
title: "Erdős–Stewart–Tijdeman (1988): equations with many solutions"
desc: |
  Erdős–Stewart–Tijdeman (1988): S-unit and Thue–Mahler equations with
  many solutions. Theorem 4: for s > s_0(ε) there is a set S of s primes
  for which x + y = z has at least exp((4 − ε)(s/log s)^{1/2}) solutions
  in coprime positive integers composed of primes from S -- the rank-side
  lower bound that L611 records through ESS's page 3 and that the
  est_uniform_count_check lead read in print; no statement here is
  imported into a claim.
tags: []
sources: []
license: reserved
created: 2026-09-09T17:55:36Z
updated: 2026-12-04T02:09:50Z
---

# Erdős–Stewart–Tijdeman (1988): equations with many solutions

[[_index|..]]

[[erdos_stewart_tijdeman_1988_many_solutions/theorem_4|theorem_4]]: For ε > 0 and s > s_0(ε), effectively computable in ε, there is a set S of
s prime numbers for which x + y = z has at least exp((4 − ε)(s/log s)^{1/2})
solutions in coprime positive integers x, y, z composed of primes from S
(page 49); a constructive lower bound for a chosen S, not a bound for
every S.

***

## Source and access

P. Erdős, C. L. Stewart and R. Tijdeman, *Some diophantine equations with
many solutions*, Compositio Mathematica **66** (1988), no. 1, 37–56 (Kluwer
Academic Publishers, Dordrecht, per the header of page 37; received 15 May
1987). No DOI is cited: a Crossref bibliographic query returns no record for
the article and the Numdam catalog record carries none.

The inspected copy is the Numdam digitization (21 PDF pages: the repository
cover and journal pages 37–56), reached from the [catalog
record](https://www.numdam.org/item/CM_1988__66_1_37_0/) through its PDF link
(`https://www.numdam.org/item/CM_1988__66_1_37_0.pdf`). The copy read was
`erdos_stewart_tijdeman_1988_many_solutions.pdf`
(1,446,513 bytes). It is the copy the est_uniform_count_check lead read. The
cover sheet and the catalog record spell the second author "C. L. Steward"; the
article's own title page (page 37) and running heads print "C.L. Stewart". The
cover carries this notice, quoted verbatim: "© Foundation Compositio
Mathematica, 1988, tous droits réservés. L'accès aux archives de la revue «
Compositio Mathematica » (http://http://www.compositio.nl/) implique l'accord
avec les conditions générales d'utilisation (http://www.numdam.org/conditions).
Toute utilisation commerciale ou impression systématique est constitutive d'une
infraction pénale. Toute copie ou impression de ce fichier doit contenir la
présente mention de copyright." (© Foundation Compositio Mathematica, 1988, all
rights reserved. Access to the archives of the journal "Compositio Mathematica"
implies agreement with the general conditions of use. Any commercial use or
systematic printing constitutes a criminal offence. Every copy or printout of
this file must carry this copyright notice.) The card records the notice as
printed. The text layer is an OCR of the scan that garbles the displays, so the
statements below were read on the page images.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

The paper shows that several Diophantine equations have "surprisingly many
solutions", so that known upper bounds are not far from best possible
(§0, pages 37–38). The introduction recalls Evertse's bound exp(n³(4s + 7))
for the coprime solutions of a Thue–Mahler equation whose values are composed
of the primes of S = {p_1, ..., p_s}, Evertse's bound exp(4s + 6) for the
S-unit equation x + y = z in coprime positive integers composed of primes
from S, and the Győry–Stewart–Tijdeman theorem that some a + b (a in A, b in
B, |A| = k ≥ |B| = l ≥ 2) has greatest prime factor exceeding
C log k loglog k. §1 (pages 38–48) treats the Erdős–Turán problem: Theorem 1
(page 39), which for 0 < ε < 1, f with f(x) → ∞ and f(x)/log x monotone
non-increasing, k large and 2 ≤ l ≤ (log k)/f(k) gives distinct positive
integers a_1, ..., a_k and distinct non-negative integers b_1, ..., b_l with
P(∏_{i,j} (a_i + b_j)) < ((1 + ε)((log k)/l) log((log k)/l))^l, from which
page 39 deduces that for l = 2 the bound C log k loglog k cannot be
replaced by ((1/4) + ε)(log k loglog k)² for any ε > 0, and Theorem 2
(page 43), which for 0 < ε, θ < 1 and 2 ≤ l ≤ θ log k bounds the same
P(∏_{i,j} (a_i + b_j)) by k^{h(θ)+ε},
h(θ) = min_{u ≥ 1} (1 − θ log ρ(u))/u with ρ the Dickman function; both rest
on Lemma 1 (page 39), a combinatorial result the paper calls fundamental for
all its results, on Lemma 2 (page 40), the Canfield–Erdős–Pomerance lower
bound for the count ψ(x, y) of integers up to x free of prime divisors
larger than y, and on Lemma 3 (page 40), which for constants c ≥ 1 and
0 < δ < 1, f as in Theorem 1, N large and 2 ≤ l ≤ (log N)/f(N) produces m
distinct integers a_1, ..., a_m in {1, ..., N} and integers
0 = b_1 < b_2 < ... < b_l < N with P(∏_{i,j} (a_i + b_j)) ≤ t, where
m = ⌈exp{(1 − δ)((log N)/log((log N)/l))(1 + (log c)/l)}⌉ and
t = ⌊c((log N)/l)^l⌋. §2 (pages 48–51) turns to S-unit equations over Q:
with S = {p_1, ..., p_s} a set of prime numbers and a, b, c non-zero
integers, (11) ax + by = cz in integers composed of primes from S; the
section recalls Mahler's finiteness, Evertse's bound 3 × 7^{2s+3} for coprime
solutions, and the Evertse–Győry–Stewart–Tijdeman theorem that outside
finitely many equivalence classes the equation has at most two coprime
positive solutions, carded on
[[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/_index|its own card]].
Theorem 3 (page 49): with 2 = p_1, p_2, ... the primes and ε > 0, for
s > s_0(ε), effectively computable in terms of ε, there are positive integers
k_1 < exp(2(s log s)^{1/2}) and k_2 < exp((s log s)^{1/2}) such that
x − y = k_1 has at least exp((4 − ε)(s/log s)^{1/2}) solutions in positive
integers x, y with P(xy) ≤ p_s, and x − y = k_2 has at least
exp((2 − ε)(s/log s)^{1/2}) solutions in coprime positive integers with
P(xy) ≤ p_s.
[[erdos_stewart_tijdeman_1988_many_solutions/theorem_4|Theorem 4]]
(page 49): for s > s_0(ε) there is a set S of s primes for which x + y = z
has at least exp((4 − ε)(s/log s)^{1/2}) solutions in coprime positive
integers composed of primes from S; its proof (page 51) takes the primes up
to p_{s_1} together with the prime divisors of Theorem 3's k_1. Page 49 also
conjectures that for S the first s primes the count is at least
exp(s^{2/3 − ε}) for s > C_1(ε), while for any S of s primes it is at most
exp(s^{2/3 + ε}) for s > C_2(ε). §3 (pages 51–54) treats Thue–Mahler
equations: the Corollary (page 52) turns Theorem 4 into a set S of s
primes, for s > s_0(ε), with exp((4 − ε)(s/log s)^{1/2}) solutions of
xy(x + y) = p_1^{z_1} ··· p_s^{z_s} in non-negative integers with
gcd(x, y) = 1, and Theorem 5 (page 53) gives, for ε > 0, l ≥ 2 and
2 = p_1, p_2, ... the sequence of primes, for every s ≥ s_0(ε, l) a monic
F(X) ∈ Z[X] of degree l with distinct roots, depending on s, for which
F(x) = p_1^{z_1} ··· p_s^{z_s} has at least
exp{(l² − ε) s^{1/l}/(log s)^{(l−1)/l}} solutions in non-negative integers
x, z_1, ..., z_s, so
Evertse's exp(n³(4s + 7)) cannot be replaced by exp(n² s^{1/n}/log s); the
Remark (page 54) notes that this F has only rational integer zeros and that
the irreducible case remains open. Every count in the paper is a lower
bound obtained by construction, with thresholds (on k in §1, s_0 in §§2–3)
effectively computable in the stated parameters and never given
numerically.

The corpus consumes Theorem 4 as a fence on how uniform a solution count can
be, never as an input to a claim.
[[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611's
uniform-count import row]] records it in its novelty embargo through page 3 of
the ESS primary, carded on
[[evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|the
Evertse–Schlickewei–Schmidt card]], as the Erdős–Stewart–Tijdeman
construction giving Ã(2, r) ≥ exp(c(r/log r)^{1/2}), extended to
Ã(n, r) ≥ exp(c(n)(r/log r)^{(n−1)/n}): the dependence on the rank cannot
be removed, which does not touch the coefficient-uniform bound at fixed
(n, r) that the row imports. The
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/est_uniform_count_check/_index|est_uniform_count_check
lead]] read Theorem 4 in this copy and records the same non-contact verdict as a
shape constraint on bounds; the
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/evertse_primary_pass/_index|evertse_primary_pass
lead]] names the Erdős–Stewart–Tijdeman line as blocking only
coefficient-class uniformity claims, not the fixed-group use, and points to
L611 for the recorded bound; and the
[[../wiki/research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate
door]]'s route note reports superpolynomial-in-s lower-bound families for
the two-term equation under this lineage, with its primary-source check
still owed there. Theorem 4 is that printed statement: with S of s primes
the coprime positive solutions of x + y = z correspond one to one to the
solutions of x' + y' = 1 in positive S-units (x' = x/z, y' = y/z), and the
pairs (x', y') lie in (U_S^+)², a subgroup of (Q*)² of rank 2s (U_S^+ has
rank s; ESS page 4: for Γ' ⊂ K* of rank r', (Γ')^n has rank n r' in
(K*)^n, so A'(n, r) ≤ A(n, nr)), so in
ESS's notation the theorem gives Ã(2, 2s) ≥ exp((4 − ε)(s/log s)^{1/2}),
that is exp((2√2 − ε')(r/log r)^{1/2}) at rank r = 2s.

Against the print, two readings need care. The general-n shape
Ã(n, r) ≥ exp(c(n)(r/log r)^{(n−1)/n}) is not a theorem of this paper: page
3 of the ESS primary states the n = 2 bound as this paper's example and adds
"This example may be extended to give" the general shape, and the paper's
own many-variable result, Theorem 5, has the different exponent
s^{1/l}/(log s)^{(l−1)/l} for a Thue–Mahler equation. L611's sentence
attributes the extension to the carrier's page, while the
est_uniform_count_check lead's bullet attaches both shapes to "EST
Theorem 4" and then cautions that the general-n shape is the ESS remark. And
the printed constant is 4 − ε (Theorem 4) or 4 + o(1) (page 48), where the
carrier and the corpus write an absolute c. The example in §5 of the
Inventiones paper builds on Theorem 3 here, not on Theorem 4. This paper is
distinct from the [[stewart_1975_greatest_prime_factor/_index|Stewart (1975)]],
[[stewart_1980_two_bases/_index|Stewart (1980)]] and
[[tijdeman_wang_1988_sums_products_prime_powers/_index|Tijdeman–Wang
(1988)]] cards, none of which the consumers above relate to it.

**Misprints in the print.** Read once against the PDF and not checked again.
Each item gives the page, what the print has and the intended reading.

- Page 42: the print has `(1 + )(log k)(log w)`. The intended reading is
  `(1 + ε)(log k)(log w)`.
- Page 42: the print sets the quotient
  `(1 + ε/2) log w/((1 + ε/2) log w)` on the line after k, as a factor, in
  a bound that ends `= k`. The intended reading has the quotient as the
  exponent of k.
- Page 50: the print has `P(x_i, y_i) ≤ p_s`. The intended reading is
  `P(x_i y_i) ≤ p_s`.

**Read status: claims checked.** §0 (pages 37–38), the opening of §2 with
Theorems 3 and 4 (pages 48–49), the proof of Theorem 4 (page 51), the
Corollary (page 52), Theorem 5 (page 53) and the Remark (page 54) were read
clause by clause on the page images of the Numdam copy, as were the
statements of Theorems 1–2 and Lemmas 1–3 of §1 (pages 39–43), whose proofs
were not read. No proof is verified, and no threshold s_0 was evaluated.

## Extracted result

- [[erdos_stewart_tijdeman_1988_many_solutions/theorem_4|Theorem 4: x + y = z with exp((4 − ε)(s/log s)^{1/2}) S-unit solutions]].
