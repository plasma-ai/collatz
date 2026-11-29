# Assignment: refutation review of claim L13487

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
  head of `subject/statement.md`.
- Convention: `[map: T]`, the shortcut map `T(x) = x/2` for even x and
  `T(x) = (3x+1)/2` for odd x, on the positive integers. `log2` is the
  logarithm to base 2.
- Ledger rows consumed by the frozen statement and proof: **one**, L13486,
  the two-convergent criterion. This list was derived from the frozen text:
  the proof page says that its one input is L13486, clauses (i) to (iv), and
  that no published result is used. L13486's exact `statement:` field and its
  row of the standing table are in `subject/premises/L13486.md`. It stands at
  tier 1. Its own proof is outside your subject; what is in your subject is
  whether this proof uses each clause exactly as that field states it, with
  that clause's own hypotheses met.
- The Statement section names, as context, one other claim, L824, the family
  whose plateaus have this form. It is not a premise of the claim; the
  paragraph on seeds says what it takes from that family. If you find that
  the proof rests on it, or on anything else outside itself, that is a defect
  of this assignment: disclose it in your report.
- The folder `subject/context/` holds six research pages of the corpus that
  treat the same plateaus by other means. They are given on the
  commissioner's order, as text to read the claim against. They are not
  premises, not part of the claim, and not evidence for it. Say whether
  anything they establish contradicts the claim, and whether any family of
  words or orbits they construct is a counterexample to it.

## 3. The exact subject

Frozen on 2026-11-29 at 12:16:19Z. By the repository's convention a subject
is named by its paths and the UTC time of the freeze, not by a revision
identifier; the checkout that the hand-off message names stands at the
frozen text. Repository-relative paths:

- `wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index.md`:
  its `statement:` field and its Statement section only;
- `wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_proof.md`;
- `wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/_index.md`;
- `wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/main.py`.

Read the frozen extraction of these, built for you, in the folder `subject/`
beside this file:

- `subject/statement.md`
- `subject/_proof.md`
- `subject/evidence/_index.md`
- `subject/evidence/main.py`
- `subject/premises/L13486.md`, the `statement:` field of
  `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/_index.md`
  and that claim's row of `wiki/standing.md`.
- `subject/context/`, six research pages, whole, with `.txt` added to their
  names; their repository paths are listed in `subject/context/PATHS.txt`.

The card's standing, significance and roadmap text and its tier are outside
your subject and are not in the extraction.

## 4. The contract

`contract.md`, beside this file, holds the report contract, the rules for
independent routes, the grading rules with the verdict words, and the
complete audit checklist with this repository's addition, copied whole from
the repository's verification page. Your report must meet the report
contract in every part, or it is void. Give a verdict for every checklist
item and named pattern, marking the inapplicable ones explicitly.

## 5. Where your work is kept

The claim's durable verification home is
`wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/`.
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

The proof consumes one claim, L13486, whose standing row is supplied: tier 1.
Part (e) of the report is the check that L13486 is the only thing outside
itself that the frozen proof rests on, and that each of its clauses is used
as stated. If you find another consumed premise, name it and say that its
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
  assignment names a checkout that stands at the frozen revision. In it,
  run the command line of `subject/evidence/_index.md`, with and without
  `--quick`, without opening the checkout's files.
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

Attack, among whatever else you find: the statement on its own, and whether
the `statement:` field and the Statement section say the same thing,
including the definitions of `beta_j`, admissibility, J and p, the
inequality (F) and the range `2^(B-1) <= y < 2^B`; each use of L13486:
which clause, on which window, with which slope, spread, degree and N, and
whether that clause's own hypotheses (`y >= 2^8`, one slope and spread for
all clauses, `2m'+1 <= n`, an admissible N) are met there; the lemma that an
admissible window forces a shadow of low degree, with its case analysis and
why it needs the inequality at two degrees; the lemma that the shadows of
consecutive admissible windows cohere, with its degree bounds and what
happens at the last admissible window; the lemma that a forced shadow has a
bounded orbit, with the lower bound for `|Q(q)|` from integrality and every
inequality and its direction; the last step, from (F): the growth of an
integer orbit per block against that bound, with every constant; the claim
of section 6 that the simpler thresholds agree under its stated condition
on the spread, and that they need not agree otherwise; the paragraph "Size
of the condition" with its table, every number of it, and the sentences on
spread 4 and on spread `M/4`; the paragraph on seeds of 1000 and of `10^6`
bits with its two lists of depths, and the bound on the entering height
behind it; section 8 of the proof and every sentence of the Statement
section that says what follows or what does not, each on its own; whether
the evidence checks what it says it checks and could fail; and whether the
finite checks are anywhere presented as more than they are. Try to build a
counterexample: a depth, a plateau word of spread at most `Delta`, a height
B at which the hypotheses hold, and an integer of B bits that follows the
plateau. Search small parameters exhaustively where the hypotheses can hold,
and say so plainly where they cannot hold at any parameter you can reach.
