# Assignment: refutation review of claim L13548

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
  is the exponent of 2. Logarithms are natural. The lower density of a set A
  of positive integers is the liminf of `#{n < X : n in A}/X`.
- Ledger rows consumed by the frozen statement and proof: **one**, L13549.
  Its `statement:` field and Statement section are copied whole into
  `subject/premises/L13549_statement.md`. Its standing row: proved, tier 0
  (recorded by its author, not reviewed), and conditional on one published
  statement, Theorem 5.1 of J. Vandehey, *Differencing methods for
  Korobov-type exponential sums* (arXiv:1606.07911, version 1), whose proof
  is not verified in the corpus. The proof of L13549 is outside your
  subject: take its two clauses as stated, and check that the proof here
  uses them exactly as stated and nothing more of the page it comes from.
- Published results consumed directly: the proof pages name sources for the
  frameworks they follow and say that they give the arguments themselves.
  Whether that is so is part of your subject. Standard facts used without
  proof (for example Stirling's formula, Hadamard-type or entropy
  inequalities, the equidistribution of an irrational rotation) are to be
  named in your report, each with a judgment of whether it is standard and
  correctly stated.
- If you find that the proof rests on anything else outside itself, that is
  a defect of this assignment: disclose it in your report.

## 3. The exact subject

Frozen on 2026-12-03 at 02:44:42Z. By the repository's convention a subject is named by
its paths and the UTC time of the freeze, not by a revision identifier; the
checkout that the hand-off message names stands at the frozen text.
Repository-relative paths, with `R` for
`wiki/research/g2_divergence/positive_density_constant/entropy_route`:

- `wiki/theory/g2_divergence/L13548_entropy_route_density_constant/_index.md`:
  its `statement:` field and its Statement section only;
- the proof: `R/s02_offset_law_information.md`,
  `R/s03_real_distribution_bound.md`, `R/s04_adaptive_entropy_tail.md`,
  `R/s05_harmonic_recurrence.md`, `R/s06_continuous_reference.md`,
  `R/s07_inverse_words_transport.md`, `R/s08_fixed_length_prefixes.md` and
  `R/s14_joint_information_density.md`;
- `R/_index.md`: its Section 1 up to the comparison with other constants,
  its section "How the argument runs" and its list of where each numbered
  item lives;
- `R/evidence/`, whole;
- `wiki/theory/g2_divergence/L13549_common_total_modular_bridge/_index.md`:
  its `statement:` field and its Statement section only.

Read the frozen extraction of these, built for you, in the folder `subject/`
beside this file: `statement.md`, the eight section pages under their own
names, `route_index_extract.md`, `evidence/` and
`premises/L13549_statement.md`.

The claim is Theorem 1.2 of the index extract, which the pages prove as
Theorem 14.1 and Corollary 14.2. Corollary 14.3 and Section 14.8 are not
part of the claim. The pages are sections of one derivation whose other
sections (9 to 13 and 15) are not supplied: Section 9 is the proof of
L13549, and Sections 10 to 13 and 15 prove other statements. Where a
supplied page refers to an unsupplied one, say whether the reference is
needed for this claim.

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
`wiki/theory/g2_divergence/L13548_entropy_route_density_constant/evidence/verify/refutation_review/`.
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
known to you. Report your verdict on the reading that L13549 holds as
stated, and say in part (e) exactly which of its clauses the proof uses and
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

The subject is long, about 2,000 lines of proof. Read all of it. Give your
effort to the steps on which the constant and the limit rest, and say in the
report which parts you derived again in your own words, which you read and
checked line by line, and which you only read.

Attack, among whatever else you find: whether the `statement:` field, the
Statement section, Theorem 1.2 of the index extract and Theorem 14.1 with
Corollary 14.2 say the same thing, with every constant (q, N, Lambda, K, L,
Delta, the factor 450), every deadline and each factor 1/2 and 1/4, and
whether "lower density" is the same notion throughout; the information
rules of Section 2, each on its own, and where independence or stationarity
is used; the subsolution and the maximum principle of Section 3; the
recurrence of Section 4 and whether its finitely many comparisons are the
ones the proof needs; the harmonic inequality of Section 5, the enclosures
it takes from the programs, and the induction beyond the computed range;
the reference law of Section 6 and the claim that it cancels the rounding
cost exactly; the transfer lemma of Section 7 with its constant; in Section
8 the selected blocks, the packing bound with its constant 97/128, the
propagation of square roots, the initial mass from the enumeration of
22-letter words, and above all the conclusion that one cylinder of depth q
has the floor 1/30 on every lift, for every generation; in Section 14 the
joint information bound of 14.1, the independent-tail identity, the
telescoping of 14.3 with the summability of its errors and the uniformity
of the floor (83) in the residue and in the central total, the use of
L13549 in 14.4 and whether more is used than its clause (a), the first-hit
property in 14.5 and whether distinct selected words of different lengths
have distinct sources, the exact count (87), the local limit with the order
of the limits in M, W, kappa and X, the equidistribution step, the value of
the integral of g, the passage from odd sources to all integers by dyadic
dilations, the two clock inequalities and the discarded small sources, and
the critical deadline of Corollary 14.2 with its factor 1/2; the numerical
comparisons that end 14.6. Ask of every limit whether an onset is silently
assumed uniform where it is not. Ask of every program whether it checks
what the page says it checks and could fail, and whether any finite check
is presented as more than it is. Test in a model you can compute: the
offset law and its digit informations at small depth, the transport
identities at small precision, the count of first-hit words below a small
X. Say exactly which step of the proof fails if the claim fails, and say
what a finite failure does and does not show for a statement about a limit.
