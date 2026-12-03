# Assignment: refutation review of claim L13547

You are the independent reviewer of one mathematical claim. You are not its
author and you had no part in constructing it. This assignment, the contract
beside it and the frozen subject are everything you are given.

## 1. The charge

Refute the claim. Find a real error, a counterexample, an unproved step that
the proof's validity rests on, or a failure from the audit checklist.
Agreement is not the goal. If the claim survives, your report must exhibit
serious attacks and say why each failed.

## 2. The claim, its convention, and the ledger rows it consumes

- The exact claim statement is the `statement:` field, copied whole at the
  head of `subject/statement.md`, followed by the card's Statement section.
- Convention: `[map: C and Syracuse S]`. `C(n) = n/2` for even n and
  `3n + 1` for odd n; on odd n, `S(n) = (3n + 1)/2^(v_2(3n+1))`, where `v_2`
  is the exponent of 2. Logarithms are natural.
- Ledger rows consumed by the frozen statement and proof: **one**, L13549.
  Its `statement:` field and Statement section are copied whole into
  `subject/premises/L13549_statement.md`. Its standing row: proved, tier 0
  (recorded by its author, not reviewed), and conditional on one published
  statement, Theorem 5.1 of J. Vandehey, *Differencing methods for
  Korobov-type exponential sums* (arXiv:1606.07911, version 1), whose proof
  is not verified in the corpus. The proof of L13549 is outside your
  subject: take its two clauses as stated, and check that the proof here
  uses them exactly as stated and nothing more of the page it comes from.
- Published results consumed: the definitions of Section 5.1 and the
  statements of Lemma 5.1, Lemma 5.2 and Lemma 15.7 of K. Lau, *Explicit
  positive lower density for the Collatz Conjecture* (Hexagon preprint
  2610.00249, version 2). They are in
  `subject/premises/lau_first_crossing_statements.md`, as read on the page
  images of the print, with the three page images beside it; the images
  govern. The library holds them at read status "claims checked"; their
  proofs are not verified and are outside your subject. The claim is
  conditional on them as stated. What is in your subject is whether the
  proof applies them exactly as stated, with the same definitions of
  weight, offset, source, degree and mass.
- The proof pages name further sources for the frameworks they follow and
  say that they give the arguments themselves; whether that is so is part of
  your subject. Standard facts used without proof are to be named in your
  report, each with a judgment of whether it is standard and correctly
  stated.
- If you find that the proof rests on anything else outside itself, that is
  a defect of this assignment: disclose it in your report.

## 3. The exact subject

Frozen on 2026-12-03 at 02:44:42Z. By the repository's convention a subject is named by
its paths and the UTC time of the freeze, not by a revision identifier; the
checkout that the hand-off message names stands at the frozen text.
Repository-relative paths, with `R` for
`wiki/research/g2_divergence/positive_density_constant/entropy_route`:

- `wiki/theory/g2_divergence/L13547_entropy_route_all_scale_count/_index.md`:
  its `statement:` field and its Statement section only;
- the proof: `R/s02_offset_law_information.md`,
  `R/s03_real_distribution_bound.md`, `R/s04_adaptive_entropy_tail.md`,
  `R/s05_harmonic_recurrence.md`, `R/s06_continuous_reference.md`,
  `R/s07_inverse_words_transport.md`, `R/s08_fixed_length_prefixes.md`,
  `R/s10_terminal_crossing.md`, `R/s11_hellinger_census.md`,
  `R/s12_clocks.md` and `R/s13_all_scale_bound.md`;
- `R/_index.md`: its Section 1 up to the comparison with other constants,
  its section "How the argument runs" and its list of where each numbered
  item lives;
- `R/evidence/`, whole;
- `wiki/theory/g2_divergence/L13549_common_total_modular_bridge/_index.md`:
  its `statement:` field and its Statement section only;
- pages 14, 15 and 61 of the held print of Lau's preprint.

Read the frozen extraction of these, built for you, in the folder `subject/`
beside this file: `statement.md`, the eleven section pages under their own
names, `route_index_extract.md`, `evidence/`, `premises/L13549_statement.md`
and `premises/lau_first_crossing_statements.md` with its page images.

The claim is Theorem 1.1 of the index extract, whose proof the pages
complete in Section 13. The pages are sections of one derivation whose
other sections (9, 14 and 15) are not supplied: Section 9 is the proof of
L13549, and Sections 14 and 15 prove other statements. Where a supplied page
refers to an unsupplied one, say whether the reference is needed for this
claim.

The card's standing, roadmap and other text, its tier, and the sentences of
the route's pages about their own standing are outside your subject and are
not in the extraction.

## 4. The contract

`contract.md`, beside this file, holds the report contract, the rules for
independent routes, the grading rules with the verdict words, and the
complete audit checklist with this repository's addition, copied whole from
the repository's verification page. Your report must meet the report
contract in every part, or it is void. Give a verdict for every checklist
item and named pattern, marking the inapplicable ones explicitly.

## 5. Where your work is kept

The claim's durable verification home is
`wiki/theory/g2_divergence/L13547_entropy_route_all_scale_count/evidence/verify/refutation_review/`.
You cannot write there. Instead:

- Your final message is the report, complete, in Markdown. It is filed
  unchanged as `report.md`.
- If your verdict relies on any computation, put the final code in the
  report, each program in its own fenced block under a line giving its file
  name, with the exact command that reruns it and the output you rely on. It
  is filed unchanged beside the report. Use exact arithmetic where the claim
  needs it.
- Keep temporary work in a scratch folder of your own. Nothing there is
  kept.

## 6. Dependencies at verdict filing

The proof consumes one claim, L13549, at tier 0 and conditional as said
above. A review of L13549 is commissioned separately and its verdict is not
known to you. Report your verdict on the reading that L13549 and the
statements of Lau's preprint hold as stated, and say in part (e) exactly
which clause of L13549 and which item of each lemma the proof uses, and
where. If you find another consumed premise, name it and say that its
standing was not supplied.

## 7. Batch and cycle

This is a single claim, and the first review cycle of it.

## What you may read and run

- Read only this folder: this file, `contract.md` and `subject/`.
- Open no other file on this machine: not the repository, not any other
  folder beside or above this one, not any other claim. Do not search the
  web. If you believe you need something else, stop and say so in the
  report.
- You may rerun the frozen evidence. The message that hands you this
  assignment names a checkout that stands at the frozen text. In it, run the
  command line of `subject/evidence/_index.md`, with and without `--quick`,
  without opening the checkout's files.
- You may write and run programs of your own, in your scratch folder, with
  that checkout's interpreter, as the same message says. Run them at low
  priority, one at a time.
- Change nothing outside your scratch folder.

## The report

Open with the subject block and the independence section that the contract
requires. In them, state your role as: a fresh-context reviewer, not the
author, given only this assignment; model Claude Opus 5.5. Record what you
read, what you ran, and whether anything outside the allowed material
reached you.

Then give parts (a) to (e) of the contract under identifiable headings,
your findings numbered F1, F2, ... with their exact witnesses or arguments,
and your verdict in full words, one of: **refutation-failed**,
**refuted-as-stated**, or **proof defective; statement unresolved**.

The subject is long, about 1,900 lines of proof. Read all of it. Give your
effort to the steps on which the constant and the two clocks rest, and say
in the report which parts you derived again in your own words, which you
read and checked line by line, and which you only read.

Attack, among whatever else you find: whether the `statement:` field, the
Statement section and Theorem 1.1 of the index extract say the same thing,
with every constant (K, D_all, the exponent 21/10, the two clock constants,
the floors), for every real X > 0 and every positive t prime to 3 including
even t, and whether "reach t" and "reach the odd part of t" are used
consistently; the information rules of Section 2; the subsolution of
Section 3; the recurrence of Section 4 and its finitely many comparisons;
the harmonic inequality of Section 5 with its enclosures and its induction
beyond the computed range; the reference law of Section 6; the transfer
lemma of Section 7; in Section 8 the selected blocks, the packing bound,
the propagation of square roots, the initial mass, and the conclusion that
one cylinder of depth q has its floor on every lift at every generation; in
Section 10 the definitions taken from Lau's preprint against
`subject/premises/lau_first_crossing_statements.md` and its page images,
displays (46), (47) and (48) against Lemma 5.1, display (5.2) and Lemma 5.2
item by item, the omission bound against Lemma 15.7 with its range of the
shift, the hypothesis on the size of the input in (48), the global source
heights, the overlap of windows and the terminal transfer with its floor;
in Section 11 the square-root comparison, the clipped density that the page
proves for itself, and the passage from a weighted density to a count of
distinct sources, with every exponent; in Section 12 the two clocks, each
inequality with its reserve, and whether the bounds hold for every counted
source; in Section 13 the use of L13549, clause by clause, the claim that
the sources of distinct routing words are distinct, the choice of a seed
that is not periodic, the bounds on the seed, the reserve conditions, the
onset X >= D_all t and the case below it, and the final comparisons
D_all < 2^(2^(2^19)). Ask of every program whether it checks what the page
says it checks and could fail, and whether any finite check is presented as
more than it is. Test in a model you can compute: first-crossing families
at small scale against the stated bounds, the count of sources of a small
target below a small X, the clocks on actual orbits. Say exactly which step
of the proof fails if the claim fails, and say what a finite failure does
and does not show for the stated constants.
