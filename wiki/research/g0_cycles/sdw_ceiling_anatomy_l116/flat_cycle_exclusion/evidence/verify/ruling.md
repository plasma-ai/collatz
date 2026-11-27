---
name: research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/evidence/verify/ruling
desc: |
  Focused independent implication ruling for FCE(1), with primitive and
  traversed-period readings, conditional numerical exclusion, exact
  consumers, controls, integrality limits and commissioned reading scope.
tags: []
sources: []
created: 2026-10-26T19:44:28Z
updated: 2026-10-26T19:44:28Z
---

# research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/evidence/verify/ruling

**Subject and date.** The examination of 2026-10-26 concerns the mathematical
questions in [the retained subject](../assets/subject.md), against
`wiki/theory/spine_potential/L526_no_nontrivial_t_cycles/_index.md`.
The subject is a proposed restriction and its consumers, not a claimed
solution of the cycle problem. Its precise definitions, deductions and
remaining implications are retained on [the owning page](../../_index.md).

**Independence and scope.** This is a focused referee assessment in a fresh
context, separate from the proposing line and its parent. The supplied
survey assertions and supplementary definitions were the subject to test,
never premises. Clarification preserved the ambiguity of the period and
exponent conventions; it did not supply an argument for strict weakness.
Statements, proofs and relevant research pages were read under that
commission, including their standing text. This was not a blind whole-claim
tier audit. No tier promotion or independent certification of all imported
results follows from this report. The retained subject separates the two
period readings instead of retroactively assigning one to an ambiguous text.

## Verdict by question

| Question | Verdict | Deciding argument or limitation |
| --- | --- | --- |
| Small-m exclusion | Confirmed conditionally, with a sharper crossing | L116(B), re-derived from the named published logarithm estimate, and L4's two explicit hypotheses exclude every m<=243268315. Both computational hypotheses remain. |
| Exact residual window | Corrected | Retain K>137500000000 as well as K>1.7095m, m>=243268316, R<=m, the minimum floor and the actual log2(m) ceiling. A scalar feasible point is not an integral orbit. |
| Primitive-cycle strict weakness | Open; no strictly weaker designation | L526 implies FCE by vacuity. No full-hypothesis model or reverse implication has been established. A restricted control orbit or rational word family does not settle the positive-integer universal statement. |
| Traversal-quantified FCE | Equivalent to L526 | Repeating a cycle increases m without changing R. This implication needs no proved sketch links. |
| S/FCE/G consumer | Confirmed after an exact definition of G | G excludes K<=16 m log2(2K) and R>m. The three regions then exhaust cycles, but their exclusions remain open. |
| FCE/TK consumer | Confirmed for matching exponents | FCE(1) and TK(1) give a direct contradiction on any cycle. The retained unspecified exponent and the all-element ascent bound do not automatically give TK(1). |
| TK and dense words | Confirmed as a scope statement on an exact family | Dense bounded-run rational cycles have spread exponential in sqrt(K); no statistical genericity or integer realization is inferred. |

The primitive-cycle ruling is not a claim of nonimplication. Its exact open
direction is FCE(1) implies L526. Establishing the displayed consumer
identities does not prove that this direction is impossible without those
consumers. No K claim is warranted.

## Arguments checked and attacks performed

The main independent derivation checks the actual weakest numerical link:
the positive integer run inequality, the cycle product, the specialization
of Rhin's height, the rounding allowance, and the monotonicity needed to
turn a comparison at K=F into exclusion of all K>F. An interval comparison
at one K without that monotonicity would not suffice. The two neighboring
integer crossings are independently checked for both F and F+1.

The strongest logical attack is repetition. It settles the traversal
reading exactly and fails to produce a new primitive cycle. The strictness
attack replays all stated controls with their least periods. In particular,
the 3x-1 cycle through 17 has run starts 17 and 41 and violates R<=m,
contrary to a blanket claim that the known controls are flat at c=1.
Nevertheless the same full map has a flat nontrivial cycle through 5.
The 5x+1 cycles through 13 and 17 are flat. Neither full control system
is therefore a separating model for FCE. No completeness of a list of
known cycles is assumed.

The consumer attack keeps the quantifiers and thresholds literal. The
floor-growth door uses log2(K), whereas S(16) uses log2(2K); they are not
literal complementary inequalities. The tower-kill door allows an
unspecified fixed exponent, whereas FCE(1) requires confinement to R<=m.
The ascent-control door uses all-element spread and a different sublinear
function. These are useful proposed inputs, but their names cannot replace
the missing numerical implication.

For the dense-word question, [the constructed family](../../dense_family.md)
has odd runs at most two, even runs one, m proportional to K and
log(R) proportional to sqrt(K). The proof uses an exact balanced suffix
and affine circuit recurrences. Its first tested parameter t=64 remains
flat, while t=96 and t=128 are non-flat; the asymptotic assertion is
eventual, not a claim about every small parameter. All three sampled
quotients are verified nonintegral. This analysis answers the formal scope
question without converting a heuristic random bridge into a theorem
about actual integer cycles.

## Input standing and exact reading coverage

Paths below are repository-relative and were read on the examination date.
A proof being read or a statement being inspected does not mean its whole
claim was independently verified. Source computations remain at their
recorded standing.

| Read set | Actual depth and role |
| --- | --- |
| `wiki/theory/spine_potential/L526_no_nontrivial_t_cycles/_index.md` | Exact target and conventions; research/standing context inspected, no Lean compilation. |
| `wiki/theory/g0_cycles/L116_sdw_ceiling_anatomy/_index.md`, `_proof.md`, `evidence/main.py`, `evidence/_index.md` | Full statement, proof and code read. Part B re-derived for this use; its constants and crossing checked independently. Existing full entry point rerun: 33 checks passed. No audit of all Part A/C prose or original source computations is asserted. |
| `wiki/theory/g0_cycles/L4_conditional_cycle_length_floor/_index.md`, `_proof.md`, `evidence/main.py` | Full statement, conditional derivation and code read. Existing full entry point rerun: 10 checks passed, including the toy interval through 100000. This does not certify the 2^71 interval or Corollary 29's computation. |
| `wiki/research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/_index.md`, `doors/floor_growth/_index.md` | Full consumer questions and quantifiers read. |
| `wiki/research/g0_cycles/difference_lattice_autocorrelation_l135/doors/ascent_control/_index.md` | Full door read; distinction between all-element spread and run-start spread retained. |
| `wiki/theory/g0_cycles/L118_joint_local_blindness/_index.md`, `L135_difference_lattice_autocorrelation/_index.md`, `L136_q7_ladder_anatomy/_index.md` | Statement fields and displayed convention/context sections inspected, not their full proofs or evidence. No full-row premise is imported for the ruling. |
| `wiki/theory/g0_cycles/L375_c1_kernel/_index.md`, `_proof.md` | Statement and proof text read, including the reduced-slope and loophole restrictions. No Lean or exhaustive evidence run; scope comparison only. |
| `wiki/theory/g0_cycles/L372_area1_shell/_index.md`, `_proof.md` | Statement and proof text read; exact one-defect/convergent scope and exchange-law limitations inspected. Machine and all-level closure legs were not independently rerun. |
| `wiki/theory/g0_cycles/L576_uniform_area2_exclusion/_index.md` | Statement, imports and open-standing sections inspected; proof dossier and audit records not checked. It is not imported as a theorem. |
| `wiki/theory/g0_cycles/L717_one_defect_uck_exclusion/_index.md`, `_proof.md` | Statement and composition read, especially the hit-to-cycle bridge and inherited source qualifications. The linked Wronskian and uniform-closure proofs were not reverified. |
| `wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound.md` | Statement, conventions and entrance/transfer setup through the beginning of the positive-conductor argument inspected; full proof and independent dossier not reverified. Fixed-defect coverage is not used as a proof of FCE. |
| Same route's `bounded_defect_sketch.md` | Opening target and statement plus headings/consumer searches inspected, not its whole proof. |
| `wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/certificates.md` | Flat-word gap and certificate discussion read for scope: no unbounded spread or unrestricted covering theorem imported. |
| `library/simons_de_weger_2010_mcycles_bounds/_index.md` and its same-name transcription | Card and selected passages: Section 2.1, Lemma 4/Corollary 5, Lemma 8, Lemma 12, Theorem 3 ranges. Canonical page images 10 and 11 inspected at Lemma 12 and its proof, with the adjacent Corollary-11 range visible. Other source proofs not audited. |
| `library/rhin_1987_pade_effective_measures/_index.md`, `proposition.md`, canonical PDF page 160 | Statement and source standing read; Proposition (7), height hypotheses, threshold distinction and printed computation caveat checked on the page image. Original approximation computation not reconstructed. |
| `library/hercher_2023_no_mcycles_91/_index.md` and same-name transcription | Source identity, qualifications, Corollary 24's all-m row and Corollary 29 with its computational proof description read. The journal PDF's Corollary 29 was also read via its text. C++ execution and certifier-defect analysis not independently audited. |
| `library/barina_2025_improved_verification_limit/_index.md`, `section_6.md` | Coverage statement and source limitations read; publisher article Section 6 checked as text. No computation audit. |
| `library/knight_2026_high_cycles/theorem_5_4.md` and selected same-name source transcription | Extracted statement/definitions and boundary caveat read; high-vector definition and theorem heading inspected in transcription. Theorem 5.4's proof and its source dependencies were not read as a proof route or used. |
| `wiki/research/frontiers.md`, G0 section | Read after the principal claims and sources, then relevant repetition/fixed-defect paragraphs revisited after supplementary definitions. Used as failure-log context, not an independent warrant for the new conclusions. |

Repository instructions, mathematical authoring/evidence guidance and tool
contracts were read for filing. Broad initial path/text searches incidentally
returned unrelated titles and snippets; no mathematical premise or strictness
verdict is taken from those results. Supplementary survey material concerning
other pillars was not used. This disclosure and the stated focused scope
prevent this record from being mistaken for a fresh blind tier examination.

The source pages supporting the two computational hypotheses remain
[Hercher's Corollary 29](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf)
and [Barina's published coverage](https://link.springer.com/article/10.1007/s11227-025-07337-0).
They support the stated inputs, not an independent computational certification.

## Verification and limits

The new [entry point](../main.py) passed its full 60 checks. It is independent
of L116's logarithm implementation and uses a separately written rational
atanh enclosure. Its exact inputs are the six encoded control cycles and
the dense-family construction at t=64,96,128. Rerun from the repository root
with the command in [the evidence index](../_index.md); cached output carries
no warrant. A bare finite check proves none of the unrestricted exclusions.

No mathematical standing of L4, L116, the lineage claims, or L526 is changed.
The useful corrections are the period distinction, the restored lower bound
in the window, the exponent match, the non-flat 17-cycle control, and the
reduced-fraction limitation on the convergent observation. The generic-word
probability claim and primitive strictness remain unresolved.

## Remaining question and first deciding test

The unresolved mathematical implication is whether every nontrivial primitive
positive integer cycle forces a flat primitive positive integer cycle. The
first candidate supplier, word repetition, has been tested and does not
change the primitive cycle. The first control candidates have been tested
and fail universal FCE because of their flat cycles. A further strictness
claim needs a complete model satisfying the same quantified hypotheses,
not only one non-flat orbit or a size restriction.

For the existing consumer, the exact missing statements are TK(1), or both
S(16) and G(16,1). None is discharged by this assessment. The first
structural test for using the bounded-defect results was also run: the flat
t=64 rational fixture has more than seventeen exceptions to every base
circuit and a prefix discrepancy greater than three, excluding every
two-unit-seam balanced shell. Thus those purely formal implications fail.
An implication using positive integer closure remains open. These are exact
obligations, not a claimed obstruction to every possible repair.
