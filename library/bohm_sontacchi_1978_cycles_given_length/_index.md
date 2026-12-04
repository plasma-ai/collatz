---
name: bohm_sontacchi_1978_cycles_given_length
title: "Böhm–Sontacchi (1978): cycles of given length"
desc: |
  Böhm–Sontacchi (1978): the rational cycle formula for the shortcut map and
  the effective test for integer cycles of a given length.
tags: []
sources: []
license: reserved
created: 2026-09-09T14:08:18Z
updated: 2026-12-04T02:09:50Z
---

# Böhm–Sontacchi (1978): cycles of given length

[[_index|..]]

[[bohm_sontacchi_1978_cycles_given_length/proposition_5|proposition_5]]: Printed criterion: an integer returns to itself after n shortcut steps
(a cycle of length dividing n) iff it is the rational
(sum 3^{m-k-1} 2^{v_k}) / (2^n - 3^m) for exponents with v_{i-1} < v_i for
1 <= i < m and v_m = n; the bare reading also needs v_{m-1} < n (x = 4
otherwise), as Proposition 4's exponents always satisfy.

***

## Source and access

Corrado Böhm and Giovanna Sontacchi, *On the existence of cycles of given
length in integer sequences like x_{n+1} = x_n/2 if x_n even, and
x_{n+1} = 3x_n + 1 otherwise*, Atti della Accademia Nazionale dei Lincei,
Rendiconti, Classe di Scienze Fisiche, Matematiche e Naturali, Serie 8,
**64** (1978), no. 3, 260–264. Presented at the session of 11 March 1978
by B. de Finetti. No DOI is recorded.

The inspected copy is the bdim digitization (five article pages plus the
repository cover), reached from the
[catalog record](https://www.bdim.eu/item?id=RLINA_1978_8_64_3_260_0)
through its PDF link
(`https://www.bdim.eu/item?fmt=pdf&id=RLINA_1978_8_64_3_260_0`). The copy read
was `bohm_sontacchi_1978_cycles_given_length.pdf`
(373,523 bytes). Its cover carries this notice, quoted verbatim: "L’utilizzo e
la stampa di questo documento digitale è consentito liberamente per motivi di
ricerca e studio. Non è consentito l’utilizzo dello stesso per motivi
commerciali. Tutte le copie di questo documento devono riportare questo
avvertimento." (Use and printing of this digital document are freely permitted
for purposes of research and study. Its use for commercial purposes is not
permitted. All copies of this document must carry this notice.) A printed
usage notice makes the term reserved under the holding policy, so the term
comes from this notice; it grants no open license. The article pages print no
copyright line, and the publisher's page was not found.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

The note splits the conjecture into two parts, that the only positive
cycle is 1, 4, 2, 1, ... (I) and that every sequence is bounded (II), and
studies rational sequences x_{n+1} = ax_n + b when a recursive predicate
holds and cx_n + d otherwise. Propositions 1–3 (page 262) give the iterate
formula for a fixed pattern of the two branches, the statement that each of
the 2^n patterns of length n fixes exactly one rational (printed with the
unique-existence quantifier, whence at most 2^n rationals with
l^n(x) = x; the printed clause carries no hypothesis on the composed slope,
which in the Collatz specialization is 3^m / 2^n and never 1), and bounds
on such fixed points.

Section 2 (pages 263–264) specializes to the map u on the integers with
u(x) = x/2 for even x and u(x) = (3x + 1)/2 for odd x, the shortcut map T
of this corpus; the map convention is pinned from the primary text.
Proposition 4 is the closed form of u^n(x) for a pattern of n steps with
m odd steps, the sequence v_i = i + n_0 + ... + n_i recording the step
count at each odd step, so that v_0 < ... < v_m = n.
[[bohm_sontacchi_1978_cycles_given_length/proposition_5|Proposition 5]]
is the cycle criterion as printed: an integer x returns to itself after
some number n of steps (a return time, not necessarily the least period)
if and only if it equals (sum_{k=0}^{m-1} 3^{m-k-1} 2^{v_k}) / (2^n - 3^m)
for natural numbers with v_{i-1} < v_i for 1 <= i < m and v_m = n. Read
as a bare condition on natural numbers, the criterion also needs
v_{m-1} < n (the result page gives x = 4 as the failure otherwise), which
every exponent sequence of Proposition 4 satisfies; with that reading the
authors bring the search for integers returning after n steps back to the
rationals of the 2^n step patterns of length n.
Proposition 6 bounds every integer with u^n(x) = x by |x| < 3^n, and
Proposition 7 gives the analogous formula
(2^{v_m} - sum 3^{m-k-1} 2^{v_k}) / 3^m for the integers whose orbit
reaches 1. The authors also record the negative cycles through -1, -5 and
-17 and propose the conjecture's extension to all integers.

The corpus consumes the criterion as the classical source shape, not as a
proof: [[../wiki/theory/g0_cycles/L184_cycle_subsum_nondegeneracy/_index|L184's
odd-map cycle equation]] names its rearrangement x_0 (2^n - 3^k) = rho_n
the Böhm–Sontacchi form, and the g0 chapter calls the numerator sum the
Böhm–Sontacchi numerator rho, as in
[[../wiki/theory/g0_cycles/L375_c1_kernel/_index|L375's kernel]] and
[[../wiki/theory/g0_cycles/L337_necklace_gcd_package/_index|L337's necklace gcd
package]]; [[../wiki/theory/g0_cycles/L372_area1_shell/_index|L372's area-1
shell]] uses the criterion in its necessary direction only, inline in its
proof, and calls the pairs (rho(w), D(w)) of its gcd upper-bound door
Böhm–Sontacchi pairs; its proof applies that direction to both twins
x -> (3x ± 1)/2^e, while the print treats only the 3x + 1 map u, the
3x − 1 sequence appearing on page 261 as motivation alone. [[../wiki/research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/lagarias_1990_cor21b/_index|The
Lagarias 1990 lead]] records Lagarias's credit of that paper's Theorem 2.1 to this
note, and the
[[../wiki/research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning/_index|prior-art
door of L172]] traces the periodic-point formula to it. The sufficiency
leads
[[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/anchor_coordinate_sufficiency/_index|anchor_coordinate_sufficiency]]
and
[[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency/_index|integrality_floor_sufficiency]]
compare their integrality conditions with this criterion and claim no
novelty for the classical shape.

**Misprints in the print.** Read once against the PDF and not checked again.
Each item gives the page, what the print has and the intended reading.

- Proposition 7, in Section 2 (pages 263–264): the print quantifies the
  tuple ⟨v_0, …, v_m⟩ over `N^{m−1}`. The tuple has m + 1 entries, and the
  intended reading is `N^{m+1}`.

**Read status: claims checked.** The map definition and Propositions 4–7
were read clause by clause on the page images of pages 263–264;
Propositions 1–3 on page 262. The short printed proofs of Propositions 5
and 6 were read but are not independently verified; the corpus proofs
that use the form are their own (L184). The bound of Proposition 6 and the
reaching-1 formula of Proposition 7 have no corpus consumer.

## Extracted result

- [[bohm_sontacchi_1978_cycles_given_length/proposition_5|Proposition 5: the integer cycle criterion]].
