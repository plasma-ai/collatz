---
name: problems/diophantine/mahler_three_halves_problem
title: "Mahler's 3/2 problem: do Z-numbers exist?"
desc: |
  Mahler (1968): does a Z-number exist, a positive real x with the fractional
  part of x (3/2)^n in [0, 1/2) for every n ≥ 0? Open; Mahler's (24) bounds
  their number eventually. L14479 gives a translated interval bound.
tags:
- diophantine
- diophantine_rational_approximation
- dynamics_symbolic
status: open
claim: none
created: 2026-10-07T04:31:28Z
updated: 2026-12-23T06:31:56Z
---

# Mahler's 3/2 problem: do Z-numbers exist?

[[problems/diophantine/_index|..]]

[[problems/diophantine/mahler_three_halves_problem/claims/_index|claims/]]: The 1 claim page of Mahler's 3/2 problem, for the one result claimed from
outside the project: Mahler's own eventual bound (24) on the number of
Z-numbers, a partial claim on an open problem.

***

**Statement.** A Z-number is a positive real number x such that for every
integer n ≥ 0 the fractional part of x (3/2)^n lies in [0, 1/2) (Mahler 1968,
definition (1), page 313 of the paper). Mahler's problem asks whether any
Z-number exists; the expected answer is that none does, a conjecture that
Flatto, Lagarias and Pollington (1995, page 126) attribute to Mahler. Their
generalized Z-numbers, the sets Z_{p/q}(s, s + t) of ξ > 0 with every
{ξ(p/q)^n} in [s, s + t), are a family of variants set aside here: Mahler's
problem is the one case Z_{3/2}(0, 1/2), and a result on another base, window
or union of windows answers a variant and settles no instance of the problem.
The problem is stated in Lean, unproved, as `Mahler32.mahler_conjecture` in
Google DeepMind's formal-conjectures repository (the file
`FormalConjectures/Wikipedia/Mahler32.lean`, read on its main branch on
2026-11-25), beside two variants also left unproved: that Ω(3/2) > 1/2 would
imply it, Ω(α) being the infimum over θ > 0 of the spread between the upper
and lower limits of {θα^n}, and the Flatto–Lagarias–Pollington bound
Ω(p/q) ≥ 1/p. The predicate `IsZNumber` that it uses, defined in
`FormalConjecturesForMathlib/NumberTheory/DiophantineApproximation/ZNumber.lean`
of the same repository, asks for the condition at every n ≥ 1, not every
n ≥ 0; the existence questions agree, since ξ meets it for n ≥ 1 exactly when
(3/2)ξ meets Mahler's condition.

**Standing.** Open, `status: open`, `claim: none`: the one claim page is
partial and derives nothing:
[[problems/diophantine/mahler_three_halves_problem/claims/1968_05_01_mahler|the
claim page of Mahler's own result (24), accepted as refereed, which says that
for every sufficiently large positive integer N at most N^0.7 Z-numbers lie in
[0, N], a bound on how many there can be that settles neither existence nor
nonexistence]]. Without a claim page: Flatto, Lagarias and Pollington (1995),
whose spread bound on the fractional parts of ξ (3/2)^n holds for every real
ξ > 0 and is context that settles no instance of the question. Answering the
generalized-window variant, Stephan's two 2026 preprints on block
certificates, unrefereed, with Lean developments registered on Palomar:
[[../library/stephan_2026_confinement_certificates/_index|the first states
Z_{3/2}(1/6, 13/24) = ∅ and other windows and unions at the base 3/2, and its
Remark 5.5 leaves Mahler's window open]], and
[[../library/stephan_2026_confinement_schemas/_index|the second states
Z_{3/2}(2/7, 5/7) = ∅ and a closed-form criterion for windows of length 1/p
at every base]]; their nearest-integer corollaries follow from the limit
points that
[[../library/dubickas_2006_distance_rational_power_nearest_integer/_index|Dubickas
(2006)]] gives for ‖ξ(3/2)^n‖. Two reductions to stronger open statements:
[[../library/andrieu_eliahou_vivion_2026_rational_base_normality/_index|Andrieu,
Eliahou and Vivion's Theorem 1.5 (Mathematics of Computation 2026, refereed;
read in arXiv v2), by which normality of the minimal words in a rational base
p/q with p < q² would imply that no Z_{p/q}-number exists, Mahler's case
included]]; and Vasilyev's preprint arXiv:2611.20344 (v2, 18 November 2026,
unrefereed; Section 5.5 and Question 7.11 read), whose Proposition 5.13 shows
that the integer parts of a Z-number follow x ↦ ⌈3x/2⌉ and are never ≡ 3
(mod 4), so that by Corollary 5.14 (page 27) no Z-number exists if the map
taking x to ⌈3x/2⌉ off the class 3 mod 4 and to ⌈x/2⌉ on it has no increasing
orbit, a premise the paper leaves open. At the base 3/2, the proof of
Theorem 1.5 needs only one consequence of normality. Every orbit of
x ↦ ⌈3x/2⌉ from a positive integer must contain two consecutive odd terms.
This condition is equivalent to Vasilyev's premise. An odd g has ⌈3g/2⌉
odd exactly when g ≡ 3 (mod 4), so the second map increases strictly until
it encounters this residue and then decreases at that step. Mahler's
recurrence (2) rules out consecutive odd integer parts for a Z-number.
Strauch (Uniform Distribution Theory 16 (2021), 49–70, refereed) states as
Theorem 12 (page 70) that for a Z-number ξ, if one exists, the averages of
{ξ(3/2)^n} over n ≤ N tend to 0, and derives it from his Theorem 9 (page 66);
Higham's note on Zenodo of 22 November 2026 (unrefereed; its abstract,
Sections 1–3 and 8–10 read) disproves Theorem 9 as printed with the
equal-weight measure on 4/19, 6/19 and 9/19, all below 1/2, which doubling
and tripling modulo one both carry to 8/19, 12/19 and 18/19, as checked here
against Strauch's definition of the pushed-forward distribution functions, so
the printed proof of Theorem 12 fails while Theorem 12 itself is neither
refuted nor otherwise proved; neither paper settles whether a Z-number
exists. Context on the orbit of 1 and on the candidates, settling no
instance:
[[../library/stephan_2026_steering_word_complexity/_index|Stephan's
unrefereed preprint stating that the nearest-integer coding of the orbit of 1
under multiplication by 3/2 has superlinear complexity]] and
[[../library/stephan_2026_exponent_half_complexity/_index|its quantitative
sequel, with exponent 1/2]];
[[../library/stephan_2026_minimal_word_transcendence/_index|Stephan's
unrefereed transcendence criteria for the constants K = lim x_n(2/3)^n of the
orbits of x ↦ ⌈3x/2⌉]], which by Mahler's recurrence (2) are the only
possible Z-numbers, without any bound on their fractional parts; and Stephan's
Hexagon note hexagon:2610.00234 (14 October 2026, unrefereed, read in full),
whose Theorem 1.1 states that for every real ξ ≠ 0 infinitely many of the
nearest integers to ξ(3/2)^n are divisible by 2 or by 5. And L527's
mahler_sparse_decoupling lead, a project lead that uses Mahler's recurrence
(2) as an instrument and makes no claim on the problem.

## Project claims and leads

[[theory/models_computation/L14479_mahler_three_halves_count/_index|L14479]]
bounds the count in translated intervals of length $X$ by
$O(X^{0.498914})$ under the finite-place Subspace Theorem.
This leaves existence open.
[[research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/_index|L527's
mahler_sparse_decoupling lead reads the tower horn's size recursion as
Mahler's decoupled Z-number integer-part map and quarries the published
Z-number counting for a sparse-confinement instrument, a finitization currency
and never the kill]]; the relation runs from this problem's methods to the
Collatz divergence problem, not back.
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/z_number_bridge|The
research page on the Z-number bridge reports one route from the open claim
L528 to this problem and where it stops: its first lemma, that every Z-number
$\lambda$ has within a bounded wait a phase $s$ with
$\|\lambda(3/2)^s(9/8)^j\|\le1/9$ for all large $j$, is equivalent to the
nonexistence of Z-numbers]]; the report is not derived by the corpus, no
second reader has read it, and it gives no implication in either direction.

## Sources

[[../library/mahler_1968_powers_three_halves/_index|Mahler 1968, with a verified statement record]] and its
[[../library/mahler_1968_powers_three_halves/statement_24|result (24)]];
[[../library/flatto_lagarias_pollington_1995_fractional_parts/_index|Flatto–Lagarias–Pollington
1995]] on the fractional parts of ξ (3/2)^n;
[[../library/dubickas_2006_distance_rational_power_nearest_integer/_index|Dubickas
2006]] on the limit points of ‖ξ(3/2)^n‖; Stephan's
[[../library/stephan_2026_confinement_certificates/_index|confinement
certificates]] and
[[../library/stephan_2026_confinement_schemas/_index|confinement schemas]] on
generalized windows;
[[../library/andrieu_eliahou_vivion_2026_rational_base_normality/_index|Andrieu–Eliahou–Vivion
2026]] for the reduction to normality of minimal words; Stephan's
[[../library/stephan_2026_steering_word_complexity/_index|steering-word]],
[[../library/stephan_2026_exponent_half_complexity/_index|exponent-1/2]] and
[[../library/stephan_2026_minimal_word_transcendence/_index|minimal-word]]
papers on the orbit of 1 and on the ceiling map; the
[[../library/diophantine_rational_approximation|rational-approximation shelf]]
for the surrounding literature.
