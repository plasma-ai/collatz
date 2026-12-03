# Assignment: grade the refutation review of claim L13547

You are the grader of one review report. You are not the author of the claim
and not its reviewer, and you had no part in constructing either. This
assignment and the files it names are everything you are given.

## What you grade

A reviewer, in a fresh context, was charged to refute claim L13547 and has
filed a report. In this folder:

- `assignment.md`: the reviewer's assignment, as the reviewer received it.
- `contract.md`: the report contract, the rules for independent routes, the
  grading rules with the verdict words, and the complete audit checklist
  with this repository's addition, copied whole from the repository's
  verification page.
- `independence.md`: the section "Independence and the assignment" of the
  same page, copied whole. It states what an assignment must contain and
  what it must exclude.
- `subject/`: the frozen extraction the reviewer read (frozen on 2026-12-03
  at 02:44:42Z).
- `report.md`: the reviewer's report, complete and unchanged, with the
  programs it relies on in fenced blocks.

The message that hands you this assignment tells you how the reviewer was
handed its own: which checkout it could run in, and with which commands.

## The standing of the consumed claim

The claim consumes one claim of the corpus, L13549, whose `statement:`
field and Statement section are in `subject/premises/`. Two facts, both
needed for your tier ruling and for part (e) of the report:

- **When the subject was frozen and the reviewer worked,** the ledger row
  of L13549 read: proved, tier 0 (recorded by its author, not reviewed),
  conditional on Theorem 5.1 of J. Vandehey (arXiv:1606.07911, version 1),
  whose proof is not verified in the corpus. The reviewer was told this
  and was told to report on the reading that L13549 holds as stated.
- **Since then,** a separate review of L13549, by another fresh-context
  reviewer charged to refute it, returned the verdict refutation-failed,
  and a separate fresh-context grader graded that report pass and
  asserted tier 1 for L13549 as of 2026-12-03. That tier covers the
  implication from Vandehey's Theorem 5.1, as the library's page states
  it, to the statement of L13549. Its conditions are: the `statement:`
  field of L13549 stays as frozen; the library's page matches the paper
  in everything the proof uses; one exposure, ruled immaterial, is
  stated on the record; and the other requirements of the tier law are
  met. That record is not yet filed in the repository: the ledger row
  of L13549 still reads tier 0 until it is.

Neither that review's report nor its grade is in this folder, and you do
not need them: rule on what the record of L13547 warrants under each of
these two standings, and state as a condition whatever your tier
assertion requires of L13549.

## What you do

By the grading rules in `contract.md`:

1. **Check the assignment against `independence.md`.** Does it contain
   every required item? Is the list of consumed ledger rows right (it says
   one, L13549, through which one published theorem enters, and the
   statements of three lemmas of a second published work, supplied in
   `subject/premises/` as they were read on its page images)? Is
   the extraction cut as item 3 requires? Was anything excluded supplied
   to the reviewer, by the assignment or the hand-off message? Name each
   defect and rule on whether it matters.
2. **Check the report against the whole report contract.** Subject block,
   independence section, parts (a) to (e), a verdict for every checklist
   item and named pattern, attacks exhibited, code retained with rerun
   instructions. A missing part makes the report void.
3. **Check the mathematics yourself.** Re-derive the weakest steps in your
   own words. Rerun the reviewer's programs and the frozen evidence. Where
   a finding rests on a computation, check it by a route of your own if you
   can. Do not take the reviewer's word, and do not take the author's.
   The subject is long. Say which steps you derived again, which you read
   and checked line by line, and which you only read.
4. **Rule on every finding** of the report, one by one: accepted or not,
   and why. For each accepted finding that requires a change to the reviewed
   text, give the correction **word for word**: the exact old text and the
   exact new text, with the file it is in. Say for each whether it lies
   outside the `statement:` field. Say plainly which corrections your grade
   depends on and which are optional. If a finding calls for a change to a
   program, say exactly what the changed program must check and what it
   must print, or give the changed lines.
5. **Record the grade:** **pass** or **void** for the claim, and the verdict
   you accept, in full words: **refutation-failed**, **refuted-as-stated**,
   or **proof defective; statement unresolved**.
6. **Tier.** If the grade is pass and the accepted verdict is
   refutation-failed, say whether you assert tier 1 as of the date of your
   grade, with every condition it depends on stated as a condition: on
   the standing of L13549, on the published theorem, and on anything
   else. Say exactly what a tier for such a claim does and does not
   cover. If the record does not warrant tier 1, say what it warrants
   instead. You assert the tier; the author does not.

## What you may read and run

- Read only this folder. Open no other file on this machine and do not
  search the web. If you believe you need something else, stop and say so
  in the grade.
- You may rerun the frozen evidence and the reviewer's programs, and write
  and run programs of your own in a scratch folder of your own, at low
  priority and one at a time, as the hand-off message says. Change nothing
  outside your scratch folder.

## The grade

Your final message is the grade, complete, in Markdown. It is filed
unchanged as `grade.md` beside the report. Write it so that it stands
without this conversation:

- your role and independence facts (a fresh-context grader, not the author
  and not the reviewer, given only this assignment; model Claude Opus 5.5),
  what you read and what you ran;
- the assignment check, the contract check, your own re-derivations and
  checks, the ruling on each finding with its exact correction, the grade,
  the accepted verdict, and the tier assertion with its conditions;
- any program of your own that the grade relies on, in a fenced block under
  a line giving its file name, with the command that reruns it and the
  output you rely on.

Name no person, session or tool, and quote no path that begins outside the
repository: refer to the checkout as "the frozen checkout" and to your
scratch folder as "the grader's scratch folder".
