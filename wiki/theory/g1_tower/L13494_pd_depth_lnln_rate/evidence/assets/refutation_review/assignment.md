# Assignment: refutation review of claim L13494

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
  logarithm to base 2, and `ln` and `exp` are the natural logarithm and
  exponential.
- Ledger rows consumed by the frozen statement and proof: **one**, L13493,
  the window count. This list was derived from the frozen text: the proof
  page says that it uses one claim, L13493, and that everything it uses
  about present-dominated times is proved in its section 2. L13493's exact
  `statement:` field and its row of the standing table are in
  `subject/premises/L13493.md`. It stands at tier 1 as a theorem conditional
  on Theorem 3.1 of Evertse and Ferretti (2013) as published, whose own
  proof the library has not verified. So this claim is conditional on that
  theorem too, and its statement says so. L13493's own proof is outside your
  subject; what is in your subject is whether this proof uses L13493 exactly
  as that field states it, with its hypotheses met.
- Section 7 of the proof page proves a second, weaker rate, conditional on a
  different published theorem, Theorem 20.1 of Evertse and Schlickewei
  (2002). The page says that this section is not part of the claim. It is
  part of the frozen text, so it is in your subject as text that asserts
  something: check it on its own, and keep its verdict apart from the
  verdict on the claim. The library's page that states that theorem is
  copied whole into `subject/premises/theorem_20_1.md`; the library holds it
  at read status "claims checked in the author preprint; proof not
  verified". Section 7 reuses the notation and sections 1 to 7, 9 and 10 of
  L13493's proof page, which is therefore given, whole, as
  `subject/context/L13493_proof.md.txt`. That page has its own filed review
  and is not your subject: read it for what section 7 takes from it, and
  report anything you find wrong in what is taken.
- The Statement section names one other claim, L527, as the source of the
  quantity `D3`. It is not a premise. If you find that the proof rests on
  it, or on anything else outside itself, that is a defect of this
  assignment: disclose it in your report.

## 3. The exact subject

Frozen on 2026-11-29 at 12:30:33Z. By the repository's convention a subject
is named by its paths and the UTC time of the freeze, not by a revision
identifier; the checkout that the hand-off message names stands at the
frozen text. Repository-relative paths:

- `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_index.md`:
  its `statement:` field and its Statement section only;
- `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_proof.md`;
- `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/_index.md`;
- `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/main.py`.

Read the frozen extraction of these, built for you, in the folder `subject/`
beside this file:

- `subject/statement.md`
- `subject/_proof.md`
- `subject/evidence/_index.md`
- `subject/evidence/main.py`
- `subject/premises/L13493.md`, the `statement:` field of
  `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_index.md` and
  that claim's row of `wiki/standing.md`.
- `subject/premises/theorem_20_1.md`, the library's page
  `library/evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_20_1.md`,
  whole. Lines of it that name the claims consuming the theorem are not
  evidence for anything.
- `subject/context/L13493_proof.md.txt`, the page
  `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_proof.md`,
  whole, with `.txt` added to its name.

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
`wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/`.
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

The proof consumes one claim, L13493, whose standing row is supplied: tier 1,
as a theorem conditional on one published theorem. Part (e) of the report is
the check that L13493 is the only thing outside itself that the proof of the
claim rests on, that it is used as stated, and what section 7 rests on. If
you find another consumed premise, name it and say that its standing was not
supplied.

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
including the definition of a present-dominated time, the quantity whose
liminf is taken and where it is defined, and the sentence that pd times
occur after every time; the two step facts and the score; (P1) to (P5), each
on its own: that the future maximum is attained, that a pd time in a run
makes its anchor pd, that pd anchors occur after every time and what that
needs, the exit rule `2G < 3d'` with every case of its proof, including
other runs between the exit and the next pd anchor, and the height ratio 16;
the passage from the hypothesis on the liminf to H1 and to the thresholds,
with the monotonicity of `u / ln ln u` and its domain; the window at a
height scale: that it exists, that its anchors are consecutive pd anchors,
the hop bounds (7) with the range of U they need, and admissibility in
exactly the sense of L13493's statement field, clause by clause, including
which integer the window follows and what its hops and gaps are when other
runs lie between two pd anchors; the order of the choices in section 5 and
whether the bound of L13493 may be applied to windows chosen after k;
whether the hops increase in the sense L13493 requires, strictly and for
each index; the count of scales against `e^(1000 k)`, every inequality and
its direction, with its arithmetic at `k = 3` as well as at large k; the
Reading paragraph of the Statement section; section 6 on the constant;
section 7 on its own, as said above, with the application of the 2002
theorem item by item against `subject/premises/theorem_20_1.md` and every
number of its count; the controls of section 8 and the sentences of
section 9, each on its own; whether the evidence checks what it says it
checks and could fail; and whether the finite checks are anywhere presented
as more than they are. Try to build a counterexample or a contradiction: a
sequence of depths and heights that satisfies everything the proof derives
for a divergent orbit with the liminf above `10^7` (the step facts, the
exit rule, the height ratio) and at which a step of the count fails; or a
parameter at which a stated numerical inequality is false. Say plainly what
a finite computation can and cannot test here, since no divergent orbit is
known.
