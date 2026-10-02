---
name: library/lagarias_1985_generalizations
title: "The 3x+1 Problem and Its Generalizations"
desc: |
  Lagarias survey; original 1985 publication distinguished from the revised 1996 HTML text.
tags: []
sources: []
license: unstated
created: 2026-09-05T00:00:00Z
updated: 2026-09-22T05:58:46Z
---

# The 3x+1 Problem and Its Generalizations

[[library/_index|..]]

[[library/lagarias_1985_generalizations/lagarias_1985_generalizations.pdf|lagarias_1985_generalizations.pdf]]: ...

***

Jeffrey C. Lagarias, *The 3x+1 Problem and Its Generalizations*, American
Mathematical Monthly **92**(1) (1985), 3–23,
[DOI 10.2307/2322189](https://doi.org/10.2307/2322189).

The public [CECM full text](https://www.cecm.sfu.ca/organics/papers/lagarias/paper/html/paper.html)
is dated January 16, 1996. Its revision is not interchangeable with the original
journal pagination or historical cutoff. The [author's bibliography](https://websites.umich.edu/~lagarias/3x%2B1.html)
identifies the later reprint in CMS Conference Proceedings **20** (1997), 305–331.
The journal print is held as JSTOR's PDF of the article, downloaded on
2026-09-22 (UTC) from the stable URL `https://www.jstor.org/stable/2322189`
(the article is not open access): the file opens with JSTOR's cover page,
which carries its terms-of-use notice and the download stamp, followed by
21 PDF pages carrying the printed pages 3–23, with a text layer. This card
claims no redistribution right. Held as
[lagarias_1985_generalizations.pdf](lagarias_1985_generalizations.pdf):
1,008,519 bytes, SHA-256
`6b5ebf4f6a2cdbe0054cf699a3ec397524c3f3ff16339781bf5569d473136995`. The article
pages print no notice (the cover's terms are JSTOR's platform terms), the
Crossref record carries no license field, and the publisher's page could not be
read on 2026-10-02 (DOIs 10.2307/2322189 and 10.1080/00029890.1985.11971528);
the term is unstated.

**Read status: claims checked** for the statements the corpus consumes,
unread for the rest of the survey. Read clause by clause on the page images
of the held print (printed page p is file page p − 1): the map (2.1), the
three trajectory types and the stopping time (pages 4–5); the parity
sequence (2.2), the parity vector (2.3) with the affine formula
(2.4)–(2.6), the coefficient stopping time and Theorem B (pages 6–7); the
class S(v), its least element n_0(v), admissibility and the constant
θ = (log_2 3)^{-1} of (2.11) (page 8); the Coefficient Stopping Time
Conjecture and Theorem E (page 11); the Divergent Trajectories Conjecture
with (2.30), the count N*(k) and relation (2.31) (pages 15–16); the 2-adic
setup, the extension of T to Z_2, the parity variables, Q_∞ in (2.33),
Theorem L and the Third form of the 3x+1 Conjecture (pages 16–17); Q_2, the
Periodicity Conjecture and the two consequences stated with it (page 18).
No proof was verified: Theorem E's proof sketch and Theorem L's proof were
looked at only to see what they rest on. Before this reading, only the
revised HTML text had been inspected for orientation. There are no
extracted result pages; the paragraphs below are the card's record of the
checked statements.

**Shape of the survey.** Twenty-one printed pages: an introduction with the
problem's history (pages 3–4); Section 2 on the 3x+1 problem itself, in
eight subsections with lettered Theorems A–M and named conjectures
(pages 4–18); Section 3 on generalizations, from Conway's undecidability
result to the fractional parts of (3/2)^k (pages 18–20); a short Section 4
conclusion (pages 20–21); and an annotated bibliography (pages 21–23). The
introduction lists six theorems, B, D, E, F, M and N, whose proofs it gives
in full or in outline on the ground that each is new or sharper than what
had been printed before; the other lettered theorems are attributed to
their authors (Terras, Crandall, Steiner, Matthews–Watts, Conway, Heppner).
Two facts about the print: Theorem L (page 17) carries no author in its
label and is printed with a complete proof, although the introduction's
list omits it; and no Theorem N is printed, the lettering running A–M in
Section 2 and then O, P, Q in Section 3 (pages 18–19), although the
introduction names N.

**Conventions (pages 4–8).** The map is the shortcut map T of (2.1),
T(n) = (3n+1)/2 for odd n and n/2 for even n, defined on all integers and
later extended to Z_2 by the same two cases. The trajectory of n is
(n, T(n), T^(2)(n), ...); for n > 0 it is convergent (some iterate is 1),
non-trivially cyclic (eventually periodic, never reaching 1) or divergent
(T^(k)(n) → ∞). The stopping time σ(n) is the least k ≥ 1 with
T^(k)(n) < n, and the total stopping time σ_∞(n) is the least k ≥ 1 with
T^(k)(n) = 1, each ∞ when no such k exists. The parity sequence is
x_i(n) ≡ T^(i)(n) (mod 2), the parity vector v_k(n) is its first k terms,
and (2.4)–(2.6) write T^(k)(n) = λ_k(n) n + ρ_k(n) with
λ_k = 3^h/2^k, h the number of ones in v_k(n), and ρ_k ≥ 0 a sum determined
by the parity vector alone. The coefficient stopping time ω(n), after
Terras, is the least k with λ_k(n) < 1, and +∞ when no such k exists, so
ω(n) ≤ σ(n) (2.8). Theorem B (page 7): Q_k(n) = Σ x_i(n) 2^i over i < k is
periodic with period 2^k and induces a permutation of Z/2^kZ whose order
is a power of 2; hence every 0-1 vector v of length k is the parity vector of
exactly one class S(v) mod 2^k, whose least element n_0(v) lies in
[0, 2^k) (page 8). A vector v of length k is
admissible when its ones count h satisfies h ln 3 < k ln 2 while every
proper prefix of length i + 1 has a ones count whose product with ln 3
exceeds (i + 1) ln 2; then h = [kθ] with θ = ln 2/ln 3 = (log_2 3)^{-1},
printed as ≈ .63093 (2.11).

**Theorem E (page 11).** Section 2.3 poses the Coefficient Stopping Time
Conjecture, σ(n) = ω(n) for all n ≥ 2, credited to Terras and Garner, and
notes that it would exclude non-trivial cycles. Theorem E, one of the
results whose proof the survey includes as new or sharpened, says there is
an effectively computable k_0 such that for every admissible v of length
k ≥ k_0, every element of S(v) has stopping time exactly k "except
possibly" (page 11) the least element n_0(v). No value of k_0 is given;
the proof sketch rests on the Baker–Feldman lower bound for
|k log 2 − l log 3| and on the fact that every element of S(v) other than
n_0(v) exceeds 2^k. Consumer:
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/class_minimum_inversion/_index|the L528 class_minimum_inversion lead's design law]]
cites Theorem E as the one published per-class cap that spares the class
minimum, and pairs it with the observation that a fixed integer is the
least element of its own prefix class once the modulus exceeds it. The
print agrees on both points (the exception is exactly n_0(v), the least
element of S(v) in [0, 2^k)); the lead's paraphrase leaves the k ≥ k_0
threshold and the sketch-level proof implicit, and it reads the stopping
time conclusion as a cap, which is the lead's own gloss.

**Relation (2.31) (pages 15–16).** Section 2.7 states the Divergent
Trajectories Conjecture for T on all of Z: no integer n_0 has
|T^(k)(n_0)| → ∞ (2.30). For a trajectory satisfying (2.30), with N*(k)
the number of indices j ≤ k with T^(j)(n_0) odd, the survey states (2.31):
the lower limit of N*(k)/k as k → ∞ is at least (log_2 3)^{-1}. Two facts
about the print: (2.31) is introduced with the words "it can be proved
that" (page 15) and no proof or reference follows; and page 16 prints the
approximation .63097 for (log_2 3)^{-1}, where page 8 prints .63093 for the
same constant and the value is 0.6309..., so the page-16 decimal is a
misprint and the exact bound is unaffected. The survey then bounds, via
Theorem F, the count below x of the trajectory's elements all of whose
later iterates exceed them (the print's set U_D, on which σ = ∞) by a
constant times x^{1−η}, η ≈ .05004 (2.32); Theorem F itself (page 12) is
not checked here. Consumers:
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/published_frontier_baseline/_index|the L528 published_frontier_baseline lead's ones-ratio row]]
and
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import/_index|the lopez_stoll_criticality_import route's published lower-bound carrier]]
transcribe (2.31) as lim inf h/ℓ ≥ log₃2 for a divergent integer
trajectory, h the number of ones among the first ℓ parity letters. That
agrees with the print: log₃2 = (log_2 3)^{-1}, and the print's count over
indices 0 ≤ j ≤ k divided by k has the same lower limit. The print's
statement covers negative integers as well. The route calls this row
published at survey level; the print supplies the statement without a
proof.
[[library/lopez_stoll_2021_divergent_rational_orbits/_index|The López–Stoll card]]
points here for (2.31) without asserting extraction; this card now checks
the statement and extracts no separate page.

**Theorem L and the 2-adic form (pages 16–17).** Section 2.8 sets up the
2-adic integers Z_2 (digits, congruences mod 2^k, the valuation, the discs
B_k(α) of measure 2^{-k}) and extends T to Z_2. Theorem K, a special case
of a Matthews–Watts result, is given as ergodic context and is unread here
beyond its statement. For α in Z_2 the parity variables x_i are defined by
T^(i)(α) ≡ x_i (mod 2), and Q_∞(α) = Σ x_i 2^i (2.33). Theorem L: Q_∞ is a
"continuous, one-one, onto, and measure-preserving" (page 17) map of Z_2 to
itself. The proof, from Theorem B, ends by noting that Q_∞^{-1} is
continuous, so the map is a homeomorphism, although the statement does not
use the word. The survey attributes the observation to several people,
Terras and Pomerance among them, and says it had not been stated explicitly
before. The Third form of the 3x+1 Conjecture reads Q_∞(N^+) ⊆ (1/3)Z,
indeed ⊆ (1/3)Z − Z. Consumers:
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/padic_depth_wall|the L526 padic_depth_wall door's novelty scope]]
names the 2-adic homeomorphism form of the parity-vector theorem, which is
Theorem L with its inverse-continuity sentence;
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/lagarias_1990_cor21b/_index|the L172 lagarias_1990_cor21b lead]]
reports that the 1990 paper cites this survey for injectivity of the
parity-sequence map on all of Z_2, which is Theorem L's one-one clause;
[[research/spine_potential/g1_tower_kill_l527/leads/tape_continuant_bridge/_index|the L527 tape_continuant_bridge lead]]
and
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_a_mod8_branch_criterion/_index|the L528 gap_a_mod8_branch_criterion route]]
cite the survey in general terms for the parity-vector conjugacy and the
affine periodic-vector core, which are Theorem B, (2.4)–(2.6) and
Theorem L. All four agree with the print.

**The Periodicity Conjecture (page 18).** Q_2 denotes the rationals with
odd denominators, a subset of Z_2 described as exactly the 2-adic integers
whose expansion is finite or eventually periodic. The survey states an
equivalence between the Finite Cycles Conjecture and an inclusion
Q_∞(Z) ⊆ (1/M)Z for some odd M (not checked here), then poses,
"as a hypothesis for further work" (page 18), the Periodicity Conjecture
Q_∞(Q_2) = Q_2, with the worked values Q_∞(10) = −26/3,
Q_∞(−26/3) = −54 and Q_∞(−54) = −82/7. Two further sentences state,
without proof, that an integer with a divergent trajectory cannot have an
eventually periodic parity sequence, and hence that the Periodicity
Conjecture implies the Divergent Trajectories Conjecture. Theorem M (a
fixed point of the k-th iterate of Q_∞ fixed by no earlier iterate forces
k to be a power of 2) follows and is unread beyond its statement.
Consumers:
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/_index|the L528 gap_b_parity_bit_event route's literature coordinates]]
write the conjecture as Φ^{-1}(Q ∩ Z_2) = Q ∩ Z_2 with Φ the
Bernstein–Lagarias conjugacy; its inverse, recorded as display (1.5) on
[[library/bernstein_lagarias_1996_conjugacy_map/_index|the Bernstein–Lagarias card]]
as Φ^{-1}(x) = Σ (T^i(x) mod 2) 2^i, is Q_∞ by (2.33), so the
transcription is the print's equality; the route then singles out the
inclusion Q_∞(Q_2) ⊆ Q_2 (no rational has an aperiodic parity vector) as
the open one and says the conjecture's truth excludes all divergent
trajectories, whereas the print does not separate the two inclusions and
states the consequence for integer trajectories only.
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning/_index|The L172 prior_art_positioning door]]
names the conjecture as context.
[[research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/_index|The L527 eventually_periodic_tif lead's classical-contact embargo]]
cites the survey, with Bernstein (1994) and Bernstein–Lagarias (1996), as
classical ground for the implication from eventually periodic parity
vectors to rational 2-adic points and for a sign argument that the
divergent regime yields a negative fixed point. The 1985 print states the
first only as one inclusion of the conjecture it poses, not as a proved
statement, and the integer statement behind it on page 18 (a divergent
integer has no eventually periodic parity sequence) is asserted without
proof; the pages read carry no negative-fixed-point sign argument. Whether
the two later sources carry those steps is not checked by this card. The
same page-18 assertion is the integer case of the statement the L172 lead
finds proved as Corollary 2.1b of the 1990 paper, there for T on the
odd-denominator rationals; the survey states the integer case earlier,
without proof.

**Unread.** Theorems A, C, D, F–K and M and the Section 3 theorems are
unread for consumption (no consumer uses them); the proofs of every
theorem, including Theorem E's proof sketch and Theorem L's proof; the
tables; the heuristic of Section 2.1, the counting of Section 2.4, the
total stopping time material of Section 2.5, the cycle Diophantine
equations of Section 2.6 and all of Sections 3 and 4 beyond the
statements named above; the annotated bibliography. No proof grade is
claimed for any statement.

The survey organizes the problem around stopping times, total stopping times,
cycles, divergent trajectories, ergodic theory, and generalized arithmetic maps.
This organization is useful when classifying a proposed advance: descent below
the starting value, arrival at the trivial cycle, and exclusion of divergent
orbits are distinct objectives. Its dedicated discussion of coefficient stopping
also points readers toward the distinction between multiplicative contraction
and the affine additive term in a finite iterate.

For corpus use this is a historical and conceptual entry point, especially for
checking terminology and locating original papers. Numerical records and lists
of open questions belong to the edition's period. A result needed in a proof
should be recovered from its original source, with the actual map and density
convention retained, rather than inherited from the survey's narrative.
