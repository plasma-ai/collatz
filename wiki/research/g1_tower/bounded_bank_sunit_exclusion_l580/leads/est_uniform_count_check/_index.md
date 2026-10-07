---
name: research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/est_uniform_count_check
desc: |
  Lead: the Erdos-Stewart-Tijdeman many-solutions check and the
  Evertse-1984 fidelity/novelty redo. The EST/EGST lower bounds do
  not contact L611's uniform-count import as used (fixed dimension,
  rank, group; coefficient-uniform). The nine-row printed-vs-card
  comparison meets on every row, the card under-claiming; the
  novelty perimeter stands, with a new contact (the EGST Theorem-1
  proof pattern) and a version-drift correction owed upstream. Both
  primaries carded. Tier 0; facts only.
tags: []
sources:
  - "P. Erdos, C. L. Stewart, R. Tijdeman, Some diophantine equations with many solutions, Compositio Math. 66 (1988), 37-56; fetched; held on the library card erdos_stewart_tijdeman_1988_many_solutions"
  - "J.-H. Evertse, K. Gyory, C. L. Stewart, R. Tijdeman, On S-unit equations in two unknowns, Invent. Math. 92 (1988), 461-477; fetched via GDZ; held on the library card evertse_gyory_stewart_tijdeman_1988_s_unit_equations"
research_state: candidate
review_status: unreviewed
created: 2026-07-31T00:39:57Z
updated: 2026-10-07T20:36:21Z
---

# research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/est_uniform_count_check

[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/_index|..]]

***

**Lead, tier 0 (author-recorded); facts about printed statements.**
Companion to
[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/evertse_primary_pass/_index|evertse_primary_pass]]
(the standing fidelity record, whose Erdős–Stewart–Tijdeman line this
discharges) and to
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]].

## The many-solutions bounds against the imports

The corpus's "EST line" resolves to TWO primaries, both now fetched:
EST 1988 (Compositio 66) and EGST 1988 (Invent. Math. 92). Both are
carded: EST at
[[../library/erdos_stewart_tijdeman_1988_many_solutions/_index|Erdős–Stewart–Tijdeman (1988)]]
with [[../library/erdos_stewart_tijdeman_1988_many_solutions/theorem_4|Theorem 4]]
transcribed, EGST at
[[../library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/_index|Evertse–Győry–Stewart–Tijdeman (1988)]]
with [[../library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/section_5|§5]]
and Theorems 1–3 transcribed; both claims checked on the page images, no
proof verified. As printed:

- EST Theorem 4 (p. 49): for `s > s_0(ε)` there is a set `S` of `s`
  primes for which `x + y = z` has at least
  `exp((4 − ε)(s/log s)^{1/2})` solutions in coprime positive integers
  composed of primes from `S`. In ESS's notation this forces any valid
  uniform count to satisfy `Ã(2, 2s) ≥ exp((4 − ε)(s/log s)^{1/2})`,
  that is `exp((2√2 − ε')(r/log r)^{1/2})` at rank `r = 2s` — a SHAPE
  constraint on bounds uniform in the rank, contacting nothing in
  L611's import, which evaluates the ESS count at one fixed `(n, r)`
  and claims no `r`-uniformity. Caution against the print: the
  general-`n` shape `exp(c(n)(r/log r)^{(n-1)/n})` is ESS 2002's page-3
  remark, not a theorem of EST (EST Theorem 5's exponent is
  `s^{1/l}/(log s)^{(l-1)/l}`, for a Thue–Mahler equation); the
  published multivariate extension appears to be
  Evertse–Moree–Stewart–Tijdeman, Acta Arith. 107 (2003), 103–125 (not
  held); and the printed constant is `4 − ε` (Theorem 4) or `4 + o(1)`
  (p. 48) where the ESS carrier and L611 write an absolute `c`.
- EGST §5 shows no bound independent of the group holds for all
  coefficient tuples outside finitely many equivalence classes at
  `n > 2`. The corpus never quantifies over the group: the lattice is
  the fixed rank-`(2W+1)` `⟨2,3⟩`-monomial word lattice, and the
  endpoint mantissas ride in the coefficients under a
  coefficient-uniform bound at fixed group. The constructions' anatomy
  (one two-term subequation padded with fixed coordinates and a moving
  prime coefficient) has no analog in the fixed normalized hop
  equation.
- EGST Theorems 2/3 are a printed EFFECTIVE complement at `n = 2`
  (Baker's method: at most `s + 1` solutions outside explicitly
  height-bounded triples) — the effective-slice material consumed by
  the sharpening on
  [[research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|bounded_type_hop_ceiling]].

## The Evertse-1984 fidelity redo

Nine printed-vs-card rows, all MEET, the card if anything
under-claiming: the `(1,0,S)`-admissible reading of the four-term and
bridge sums has a published precedent (EGST p. 464 prints exactly this
specialization); the projective-lift bookkeeping, the no-gap-hypothesis
point (licensed by the printed quantifier), the ineffectivity fence
(the successor primary prints "therefore ineffective ... does not
enable one to describe" — the card's counts-not-locates shape), and the
p. 226 letterpress slip ("v ∈ S" for `v ∉ S`) are each confirmed
against the page images. The pairwise-coprime precursors
(Schlickewei; Dubois–Rhin) would NOT suffice for the card's
non-coprime tuples — the Theorem-1 citation is the correct minimal one.

## Novelty perimeter, redone

Fresh index and fetch sweeps (search batteries, a zbMATH Open
intersection query, string-level greps of every surfaced candidate)
did not break the standing finding: no published application of
Evertse-type S-unit finiteness or its counting successors to
Collatz-type hop/return/orbit structures. New contact of record: EGST
Theorem 1's proof pattern — a vanishing S-unit sum built from
hypothetical solutions, an exhaustive proper-subsum census, Evertse
1984 applied face by face, finitely many ratios recovered — the same
instrument and consumption seam as the card's mechanism, on non-orbit
data; any novelty language on the assembly must name it. Correction
owed on the cycle-lineage pass's page: the prior sweep's
"citation-extraction error" line is version drift — arXiv:2603.11066
v1 carries Evertse 1984 as entry [6] with a proximity sentence; v6
carries no Evertse entry; the sweep line should pin the arXiv id AND
version. The one published reverse-citation contact remains
Bell–Lagarias 2015 (Acta Arith. 170), whose sole ESS mention even
echoes the counts-not-locates fence.

## What would sharpen this

The two 1988 primaries are carded (see above), as is
[[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984)]]. The
four-term exponential-Diophantine census named on the hop-ceiling
route's referee list has a concrete starting corpus (the four-term
purely-exponential preprints arXiv:2503.00843 and arXiv:2508.17601,
both 2025 arXiv identifiers; not held).

## Assessment

**A facts-only lead; its value is as reference material.** The
EST/EGST non-contact verdict clears L611's import as used (fixed
dimension, rank, group — the blocked class-uniformity statement is one
the corpus never makes), and the nine-row Evertse comparison leaves
the card under-claiming — the safe direction. The version-drift
correction is owed on the cycle-lineage pass's page, not here.
