---
name: flatto_1992_z_numbers_beta_transformations
title: "Flatto (1992): Z-numbers and β-transformations"
desc: |
  Leopold Flatto (1992), Contemp. Math. 135, 181–201: Mahler's Z-numbers
  through the β-transformation f(r) = {3r/2}; Proposition P (page 185)
  decouples a Z-number into an integer-part orbit and an f-orbit with the
  same digits, and Theorem 6.1 (page 196) improves Mahler's count to
  |Z(x)| = O(x^{log₂(3/2)}). The carry-decoupling seed count L527's
  mahler_sparse_decoupling lead adapts. PDF read; claims checked, proofs
  not verified.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:01:11Z
updated: 2026-10-19T07:38:05Z
---

# Flatto (1992): Z-numbers and β-transformations

[[_index|..]]

***

## Source and access

Leopold Flatto, *Z-numbers and β-transformations*, in *Symbolic Dynamics
and its Applications* (the AMS Conference held in honor of Roy Adler, Yale
University, New Haven, July 28–August 2, 1991), Peter Walters (ed.),
Contemporary Mathematics **135**, American Mathematical Society,
Providence, RI, 1992, pp. 181–201. DOI
[10.1090/conm/135/1185087](https://doi.org/10.1090/conm/135/1185087);
MR 1185087. The paper ends on printed page 201 with its references and the
author's address (AT&T Bell Laboratories, Murray Hill); a range 181–202 is
a miscitation.

The file read is the publisher's PDF, the AMS eBook chapter cut from the
scanned volume, fetched through `https://doi.org/10.1090/conm/135/1185087`.
It has 23 PDF pages: the volume's title page (file page 1), its copyright
page (file page 2: editorial board, conference note, Library of Congress
data, ISBN 0-8218-5146-2), and printed pages 181–201 (file pages 3–23),
bilevel page images of the print. Every page carries a stamp at its foot,
which includes the line "Copyright 1992 American Mathematical Society.
Duplication prohibited."

Terms: the copyright page prints "Copyright ©1992 by the American
Mathematical Society. All rights reserved.", with a "Copying and
reprinting" paragraph that allows fair use and brief quotation and
requires a license from the Society for "Republication, systematic
copying, or multiple reproduction"; the article's first page prints
"© 1992 American Mathematical Society" with the fee code "0271-4132/92
$1.00 + $.25 per page". The publisher's page at the DOI's target,
`https://www.ams.org/conm/135`, could not be read on 2026-10-18: it
answered with a connection-verification page. The term is `reserved`,
from the printed notices.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Printed pages 181–201 are file pages 3–23 (printed page p is file page
p − 178); every page number below is a printed page. All twenty-one
printed pages were read on the page images.

**Z-numbers and Mahler's theorems (pages 181–183).** Following Mahler,
α > 0 is a Z-number when {α(3/2)^n} < 1/2 for every integer n ≥ 0 (page
181). Flatto restates Mahler's two theorems (page 182): every interval
[g, g + 1), g ≥ 0 an integer, holds at most one Z-number (in fact in
[g, g + 1/2)), and the number |Z(x)| of Z-numbers ≤ x is O(x^δ) with
δ = log₂((1 + √5)/2) = .70…. Display (1.1) (page 183) announces the
improvement |Z(x)| = O(x^δ) with δ = log₂(3/2) = .59….

**The decoupling (pages 184–185).** Write α(3/2)^n = g_n + r_n/2 with g_n
an integer and 0 ≤ r_n < 1. With T(g) = 3g/2 for even g and (3g + 1)/2
for odd g on the nonnegative integers, and the β-transformation
f(r) = {3r/2} on [0, 1) (β = 3/2), Proposition P (page 185) states that
α = g_0 + r_0/2 is a Z-number exactly when the T-expansion of g_0 (the
digit ε_n is 0 or 1 as T^n(g_0) is even or odd) equals the β-expansion of
r_0 (the digit δ_n is 0 or 1 as f^n(r_0) lies in [0, 2/3) or [2/3, 1));
then g_n = T^n(g_0) and r_n = f^n(r_0) (2.11). Since r_0 is determined by
its expansion (2.13), Mahler's first theorem follows.

**Admissible strings and their count (pages 185–192).** For r = p/q with
coprime p > q ≥ 2, T_r(g) = (pg + i)/q on the residue class
pg + i ≡ 0 (mod q). Theorem 3.1 (page 186): every digit string of length
n + 1 is T-admissible, and the integers realizing it form an arithmetic
progression with difference q^{n+1}. Theorem 3.2 (pages 187–188, Parry's
criterion, stated without proof) describes the f-admissible strings; for
β = 3/2 those of length at most 4 are exactly the strings avoiding the
block 11 (page 188). Theorem 3.3 (page 188) describes the nth stage
intervals. With N_n the number of f-admissible strings of length n and
F_{nk} the number of nth stage intervals of type k, Theorem 4.1 (page
190) gives F_{nk} = F_{n−k,0} and F_{n0} ≤ β^n, and pages 190 and 192
record N_n = Σ_k F_{nk} = Σ_k F_{n−k,0}; Theorem 4.3 (page 191) gives
N_n = β(1 − β^{−N})/(σ(β − 1)) · β^n + O(δ^n), display (4.10), for some
unspecified 0 < δ < β, through the analytic continuation of Theorem 4.2
(page 190).

**Periodic points (pages 192–195).** Theorem 5.1 (page 192): nth stage
intervals of each type become uniformly distributed. Theorem 5.2 (page
193): the number of points of period n of f in [a, b) is asymptotic to
(∫_a^b h)/σ · β^n, with Corollary (5.15) (page 194) P_n ~ β^n; Theorem 5.3
(page 195) rederives Parry's invariant measure.

**The counts (pages 195–196).** Lemma 6.1 (page 195): the 0-1 strings of
length n avoiding 11 are counted by the Fibonacci numbers. Flatto's proof
of Mahler's second theorem (page 196) takes 2^{n−1} ≤ x < 2^n: a Z-number
in [g_0, g_0 + 1) forces the T-expansion of g_0 to avoid 11, and
g_0 ↦ (first n T-digits of g_0) is one-to-one on 0 ≤ g_0 < 2^n
(Theorem 3.1), so |Z(x)| is at most the Fibonacci count. Theorem 6.1
(page 196) states |Z(x)| = O(x^δ) with δ = log₂(3/2); its proof is the
same count with "avoids 11" replaced by "is f-admissible", bounded by
N_n = O((3/2)^n) from (4.10). In the displays (6.2) and (6.3) the
exponent of (1 + √5)/2 and of 3/2 is printed x where the count needs n;
with n the chain closes, since 2^{n−1} ≤ x gives (3/2)^n ≤ (3/2)·x^δ.
Theorem 6.1 states no implied constant, and (4.10) carries Theorem 4.3's
unspecified δ. Theorem 4.1 and the identity for N_n alone bound
N_n < β^{n+1}/(β − 1) = 3·(3/2)^n, which with the count above would give
|Z(x)| ≤ 4.5·x^{log₂(3/2)} for every x ≥ 1; that constant is this card's
reading of the printed statements, not a statement of the paper.

**Generalized Z-numbers (pages 197–200).** For 0 < t < 1 and θ > 1,
Z_{t,θ} = {α > 0 : {αθ^n} < t for all n ≥ 0}. Theorem 7.1 (page 197):
Z_{t,θ} is at most countable or has the cardinality of the continuum.
Theorem 7.2 (page 197), for θ = p/q with coprime p > q ≥ 2: if
t ≤ min(1/q, 1/θ), each [g, g + 1) holds at most one member; if moreover
p < q² and t ≤ 1/q, |Z(x)| = O(x^δ) with δ = log_q(p/q). Proposition P′
(page 198) is the decoupling in that generality and rederives Pollington's
nonexistence for t = 1/p. Theorems 7.3 (Tijdeman's existence, page 199),
7.4 (exactly one member per unit interval, page 199) and 7.5 (continuum
many per unit interval for θ > 3 and 2/(θ − 1) < t < 1, pages 199–200)
follow. Page 198 cites "Theorem 7.3" for countability where Theorem 7.2 i)
is meant, and reference [6] dates Mahler's paper 1969 where the journal
issue is 1968 ([[mahler_1968_powers_three_halves/_index|Mahler
(1968)]]).

**How the consumers use it.** The
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/_index|mahler_sparse_decoupling
lead]] names "Flatto 1992 (γ = log₂(3/2))" in the carry-decoupling
seed-counting class it adapts to L527's tower horn, beside Mahler's
x^{0.7} read as the golden-mean subshift entropy of admissible carry
words. Both readings match the print: Theorem 6.1's exponent is
log₂(3/2), and Flatto's proof of Mahler's theorem counts T-digit prefixes
avoiding 11 by Fibonacci numbers. Both counts are counts of integer seeds
g_0 < 2^n by their digit prefixes, as the lead says of the class, and the
decoupling the lead reads from Flatto–Lagarias–Pollington (pages 127–128)
appears here for 3/2 as Proposition P. The lead's effectivity sentence
(no threshold or implied constant displayed; effectivity expected, not
checked) holds for this print, and the constant above answers it at this
card's reading.
[[flatto_lagarias_pollington_1995_fractional_parts/_index|The
Flatto–Lagarias–Pollington card]] reports from that paper's page 126
Flatto's 1992 improvement to γ = log₂(3/2) ≅ .59, which matches
Theorem 6.1 and (1.1); the
[[../wiki/problems/diophantine/mahler_three_halves_problem/claims/1968_05_01_mahler|claim
page for Mahler's 1968 theorem]] names that sharper exponent, through the
same card, as a later result it does not claim. Prospective: no page
consumes a statement of this paper at a claim row.

**Read status: claims checked** — the definition of Z-numbers (page
181), Mahler's two theorems as restated (page 182), (1.1) (page 183),
Proposition P with (2.8)–(2.13) (page 185), Theorem 3.1 (page 186),
Theorem 4.1 and the identity N_n = Σ_k F_{n−k,0} (pages 190, 192),
Theorem 4.3 (page 191), Lemma 6.1 (page 195), and Theorem 6.1 with the
proofs of Mahler's second theorem and of Theorem 6.1 (page 196), read
clause by clause on the page images; Theorem 7.2 (page 197) was read as a
statement. No proof is verified: the deduction of Theorem 6.1 from
Proposition P, Theorem 3.1 and (4.10) was followed, and its exponent
misprint recorded above, but (4.10) rests on Theorems 4.2–4.3, whose
proofs (pages 190–192) were read as exposition, as were Sections 5 and 7.
This card extracts no result page.
