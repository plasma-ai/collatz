---
name: library/erdos_mauduit_sarkozy_1998_missing_digits_residue_classes
title: "Erdős–Mauduit–Sárközy (1998): integers with missing digits I, distribution in residue classes"
desc: |
  P. Erdős, C. Mauduit and A. Sárközy (1998), J. Number Theory 70,
  99–120: the integers up to N whose base-g digits all lie in a
  t-element set D are well distributed in the residue classes modulo m
  for ((g − 1)g, m) = 1 and m < exp(c_1 (log N)^{1/2}) (Theorem 1,
  page 102), meet every class modulo some large prime (Theorem 2) and
  can miss a class modulo a small m (Theorem 3); the foundational
  missing-digit result L568's digit_fiber_count_estimate lead names.
  PDF held; Theorems 1–5 claims checked.
tags: []
sources: []
created: 2026-09-22T11:41:29Z
updated: 2026-09-22T11:41:29Z
---

# Erdős–Mauduit–Sárközy (1998): integers with missing digits I, distribution in residue classes

[[library/_index|..]]

[[library/erdos_mauduit_sarkozy_1998_missing_digits_residue_classes/erdos_mauduit_sarkozy_1998_missing_digits_residue_classes.pdf|erdos_mauduit_sarkozy_1998_missing_digits_residue_classes.pdf]]: ...

***

## Source and access

P. Erdős, C. Mauduit and A. Sárközy, *On arithmetic properties of
integers with missing digits I: distribution in residue classes*,
Journal of Number Theory **70** (1998), 99–120. DOI
[10.1006/jnth.1998.2229](https://doi.org/10.1006/jnth.1998.2229). The
running head reads "Journal of Number Theory 70, 99–120 (1998)" with
"Article No. NT982229"; the first page gives the authors' affiliations
as the Mathematical Institute of the Hungarian Academy of Science,
Budapest (Erdős), the Institut de Mathématiques de Luminy, Marseille
(Mauduit) and the Department of Algebra and Number Theory, Eötvös
Loránd University, Budapest (Sárközy), and records "Communicated by
Alan C. Woods" and "Received July 18, 1996". The held file is the
publisher's PDF, fetched 2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/S0022314X98922296/pdf`
(the article's open-archive PDF link on ScienceDirect, whose per-request
query string is not recorded), served without charge. It has 22 PDF
pages carrying the printed pages 99–120, the publisher's 1998 typeset
file with a text layer that drops the diacritics and renders many
symbols wrongly (ε, ≤, ⊂, − and the script letters), so displays must
be read on the page images; the first page prints "Copyright © 1998 by
Academic Press. All rights of reproduction in any form reserved." and
no license notice. Held as
[erdos_mauduit_sarkozy_1998_missing_digits_residue_classes.pdf](erdos_mauduit_sarkozy_1998_missing_digits_residue_classes.pdf):
261,795 bytes, SHA-256
`4e38a162e4614e664dedd546af505174b085ab6dca953121603bff164064350d`.

## Digest and reading status

Printed page p is PDF page p − 98 throughout (page 99 is the first file
page); every statement below was read on the page images, the text layer
serving only to locate headings. The paper asks how the integers whose
base-g digits all come from one prescribed digit set are spread over the
residue classes of a modulus, and answers it for moduli coprime to
(g − 1)g and not too large against N. Section 1 (pages 99–101) fixes the
notation — ℕ is the positive integers, e(α) = e^{2πiα}, ‖α‖ is the
distance from α to the nearest integer, and O and ≪ carry as subscripts
the parameters their constants depend on — and recalls without proof, as
RU 1 and RU 2 (Gelfond, [GEL]) and RV 1 and RV 2 (the second and third
authors, [MS2]), the corresponding distribution and z-free results for
the integers with a prescribed digit-sum residue and with a prescribed
digit sum; the abstract calls the moduli in question "not very large"
(page 99). Section 2 (pages 101–105) sets the standing hypotheses and
states the five theorems. Throughout, (2.1) requires g ≥ 3 and
2 ≤ t ≤ g − 1, and (2.2) takes D ⊂ {0, 1, …, g − 1} with 0 ∈ D and
|D| = t; for such g and D, W_D(N) is the set of integers n with
0 ≤ n ≤ N whose base-g digits a_0, …, a_ν all lie in D, where ν is fixed
by g^ν ≤ N < g^{ν+1} ((2.3), (2.4)). Every n is thus written with
exactly ν + 1 digits, leading zeros included, so 0 ∈ D is what admits
the n below g^ν; the paper remarks that this assumption only simplifies
the exposition and that the general case reduces to it.

**Theorem 1 (page 102).** Assume (2.1) and (2.2), write D = {d_1, …,
d_t} with d_1 = 0, and assume the nonzero digits have no common factor,
(d_2, …, d_t) = 1 (2.5). Then there are positive constants c_1, c_2, c_3
depending only on g and t such that for every N ∈ ℕ, every modulus m ≥ 2
with ((g − 1)g, m) = 1 and m < exp(c_1 (log N)^{1/2}) (2.6), and every
h ∈ ℤ, the number of n ∈ W_D(N) with n ≡ h (mod m) differs from
|W_D(N)|/m by less than c_2 m^{−1} |W_D(N)| exp(−c_3 (log N)/(log m))
(2.7). The paper notes that (2.5) cannot be dropped, since a common
factor of d_2, …, d_t divides every element of W_D(N), and draws the
consequence that W_D(N) meets every residue class modulo such an m. The
constants are not made explicit: the proof (Section 4) closes by
choosing c_1 small enough for (2.7) to follow from its estimates (page
112).

**Theorem 2 (page 103).** Under (2.1), with D ⊂ {0, …, g − 1} of size t
(the statement restates the digit-set hypothesis without 0 ∈ D or
(2.5)), there is an effectively computable N_0 = N_0(g, t) such that for
N > N_0 some prime p > N^{(log t)/(2k log g)}, where k = [2 log g / log
t] + 1 (the bracket read here as the integer part), has W_D(N) meeting
every residue class modulo p. **Theorem 3 (page 103).** For every ε > 0
there is g_0(ε) such that for g > g_0 and D = {0, 1}, infinitely many N
admit a modulus m with gcd(m, g) = 1 and m < |W_D(N)|^ε (2.8) modulo
which W_D(N) misses a residue class; the paper adds that it in fact
meets only few classes. Its proof (Section 6, pages 114–115) takes N =
g^{(g−2)k} − 1 and m = g^k − 1 and bounds the classes met by (g − 1)^k;
that count was located, not checked.

**Theorem 4 (pages 103–104).** With g, t, D as in Theorem 1 and an
integer z > log g / log t (2.9), there are effectively computable N_0
and c_4 depending on g, t and z such that for N > N_0 the number T_z(N)
of n ∈ W_D(N) not divisible by p^z for any prime p coprime to (g − 1)g
equals |W_D(N)| times the density (ζ(z) ∏_{p | (g−1)g} (1 −
p^{−z}))^{−1}, up to a relative error O_{g,t,z}(exp(−c_4 (log N)^{1/2}
(log t / log g − 1/z))) (2.10). The print's glyph for the zeta value
reads as ξ; the Euler product beside it identifies it as ζ(z), and this
digest reads it so. Problem 1 (page 104) asks whether, for g ≥ 6,
infinitely many squarefree integers have all base-g digits in {0, 1};
the paper credits g = 3, 4, 5 to Filaseta–Konyagin [FK] and notes that g
= 3 also follows from Theorem 4. **Theorem 5 (page 104).** Under (2.1)
and (2.2), for a positive integer z < (2(1 − log t / log g))^{−1} (2.11)
there are effectively computable N_0 and c_5 depending on g, t and z
such that every N > N_0 admits a positive integer n ∈ W_D(N) and a prime
p > c_5 (N^{(log t)/(2 log g)} / log N)^{1/(2z−1)} with p^z | n; the
paper remarks that log t / log g > 3/4 thus yields elements with a large
prime square factor. Problem 2 (pages 104–105) asks, for fixed g ≥ 3,
whether a constant c = c(g) exists for which infinitely many n with all
base-g digits in {0, 1} have a prime p > n^c with p^2 | n.

The proofs occupy Sections 3–8 (pages 105–120) and were not read beyond
locating them and reading the lemma statements. Section 3 (pages
105–108) gives the three lemmas behind Theorem 1. Lemma 1 (page 105):
for g, t, D as in Theorem 1 and real α, some d_j with 2 ≤ j ≤ t has ‖d_j
α‖ ≥ ‖α‖ / (2(g − 1)^2) (3.1). Lemma 2 (page 107): for the same g, t, D
and real α, the normalized digit-set exponential sum U(α) = t^{−1}
Σ_{k≤t} e(d_k α) satisfies |U(α)| ≤ 1 − ‖α‖^2 / (g − 1)^5. Lemma 3 (page
108): for g ≥ 2, m ≥ 2 with ((g − 1)g, m) = 1, 1 ≤ j ≤ m − 1, ρ ≥ 2 log
m / log g + 8 (3.13) and real β, the sum over 0 ≤ u < ρ of ‖β + g^u
j/m‖^2 is at least (g − 1)^2 ρ / (128 g^4 log m). Lemma 3 alone among
the three carries the coprimality hypothesis, and the paper imports it
without proof, writing only "This is Lemma 2 in [MS2]" (page 108);
Section 4 applies it on page 111, with the print's v_l in place of ρ.
Section 4 (pages 108–112) proves Theorem 1 from the generating function
Σ_{n∈W_D(N)} e(nα) and its orthogonality identity (4.2). Section 5
(pages 112–114) proves Theorem 2 with the Cauchy–Davenport inequality
(Lemma 4, [DAV1], [DAV2]) and Gallagher's larger sieve (Lemma 5, [GAL]).
Section 7 (pages 115–118) proves Theorem 4 after Lemma 6 (pages
115–116): under (2.1), for any D ⊂ {0, …, g − 1} of size t, positive
integers m ≤ N (7.1) and every h ∈ ℤ, the number of n ∈ W_D(N) with n ≡
h (mod m) is less than 2g |W_D(N)| m^{−(log t)/(log g)} — an upper bound
for one residue class with no coprimality hypothesis on m; the print
sets ∈ for ⊂ in the digit-set hypothesis and a lower-case n for the N of
(7.1), two slips read past here. Section 8 (pages 118–120) proves
Theorem 5 from a prime-power-moduli form of the large sieve (Lemma 7,
[SAR]); the sentence opening the argument after Lemma 7 names Theorem 3
where Theorem 5 is meant. The references (page 120) are [COQ1]–[COQ3],
[DAV1], [DAV2], [FIN], [FK], [GAL], [GEL], [MAU], [MS1], [MS2] and
[SAR].

**Hooks.**
[[research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fiber_count_estimate/_index|L568's
digit_fiber_count_estimate lead]] names the paper, by title, as the
foundational missing-digit equidistribution result of the literature
home its fiber count sits in, cites Theorem 1 on page 102 (correct), and
reads the paper as requiring a coprimality condition against g(g − 1), a
global restricted alphabet and a digits → ∞ error term, all dead at the
lead's base-power moduli. Checked against the print: Theorem 1's
condition ((g − 1)g, m) = 1 constrains the modulus m, which is the
reading the lead's parenthetical gives it, though the lead writes the
condition as gcd(a, g(g − 1)) = 1 with a letter that on the lead's own
page denotes a digit-restricted integer, not a modulus; D is one set for
every digit position, and (2.1) admits no base below 3, so base 2 is
excluded outright rather than left with one symbol; the error factor
is exp(−c_3 (log N)/(log m)) under m < exp(c_1 (log N)^{1/2}),
and log N / log g is within one of the digit count by (2.4), so the
lead's gloss is fair. The print also carries the hypothesis (2.5) on the
digit set, which the lead does not mention, and Lemma 6, a residue-class
upper bound with no coprimality hypothesis; whether either bears on the
lead's fiber count is not assessed here. The lead's "unread there"
describes this card before this digest. On
[[library/number_theory_exponential_sums|the exponential-sums shelf]]
the row for this card summarizes Theorems 1–3 in agreement with the
print and describes Theorems 4–5 as z-free counts; Theorem 4 is one,
while Theorem 5 goes the other way, producing an element of W_D(N) with
a large z-th power divisor — a fact about the two records, the shelf row
unchanged; its "(unread; publisher's PDF held)" note likewise predates
this digest. The shelf places the paper beside
[[library/maynard_2016_primes_restricted_digits/_index|Maynard (2016)]],
whose restricted-digit primes the lead treats as the same mechanism.
Prospective: no page consumes any statement of this paper.

**Read status: claims checked** for the Section 1 notation, the
definitions (2.1)–(2.4), Theorems 1–5 with displays (2.5)–(2.11),
Problems 1 and 2, and the statements of Lemmas 1, 2, 3 and 6, all read
clause by clause on the page images of printed pages 99–105, 107, 108,
115 and 116 (pages 109, 111, 112, 114, 118 and 120 were viewed only to
locate proofs, the use of Lemma 3, witnesses and references); **unread**
for every proof (Sections 3–8), for Lemmas 4, 5 and 7 beyond their
identification, and for the recalled results RU 1, RU 2, RV 1 and RV 2
of Section 1, which are facts about [GEL] and [MS2] this card does not
check. No proof grade is claimed, and no result page is extracted.
