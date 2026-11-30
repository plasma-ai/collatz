# Assignment: grade the refutation review of claim L13504

You are the grader of one review report. You are not the author of the claim
and not its reviewer, and you had no part in constructing either. This
assignment and the files it names are everything you are given.

## What you grade

A reviewer, in a fresh context, was charged to refute claim L13504 and has
filed a report. In this folder:

- `assignment.md`: the reviewer's assignment, as the reviewer received it.
- `contract.md`: the report contract, the rules for independent routes, the
  grading rules with the verdict words, and the complete audit checklist
  with this repository's addition, copied whole from the repository's
  verification page.
- `independence.md`: the section "Independence and the assignment" of the
  same page, copied whole. It states what an assignment must contain and
  what it must exclude.
- `subject/`: the frozen extraction the reviewer read (frozen on 2026-11-30
  at 02:41:32Z). Beside the claim's four files it holds
  `subject/premises/subspace_theorem.md`, the library's statement and read
  status of the one published theorem, and `subject/evidence/harness.py`,
  the helper that the frozen program imports.
- `report.md`: the reviewer's report, complete and unchanged, with the
  programs it relies on in fenced blocks.

The message that hands you this assignment tells you how the reviewer was
handed its own: which checkout it could run in, and with which commands.

## What you do

By the grading rules in `contract.md`:

1. **Check the assignment against `independence.md`.** Does it contain
   every required item? Is the list of consumed ledger rows right (it says
   none, and names one published theorem and one finite computation)? Is
   the extraction cut as item 3 requires? Was anything excluded supplied to
   the reviewer, by the assignment, the extraction or the hand-off message?
   Name each defect and rule on whether it matters.
2. **Check the report against the whole report contract.** Subject block,
   independence section, parts (a) to (e), a verdict for every checklist
   item and named pattern, attacks exhibited, code retained with rerun
   instructions. A missing part makes the report void.
3. **Check the mathematics yourself.** Re-derive the weakest steps in your
   own words. Rerun the reviewer's programs and the frozen evidence. Where
   a finding rests on a computation, check it by a route of your own if you
   can. The proof rests on one finite computation, the certificate of its
   section 4: say whether the reviewer's recomputation of it is independent
   of the frozen program, and whether it covers every case. Do not take the
   reviewer's word, and do not take the author's.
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
   refutation-failed, assert tier 1 as of the date of your grade, with every
   condition it depends on stated as a condition. If not, say what the
   record warrants instead. You assert the tier; the author does not.

## What you may read and run

- Read only this folder. Open no other file on this machine and do not
  search the web. If you believe you need something else, stop and say so
  in the grade.
- You may rerun the frozen evidence and the reviewer's programs, and write
  and run programs of your own in a scratch folder of your own, at low
  priority and one at a time, as the hand-off message says. Change nothing
  outside your scratch folder.

## The grade

Your final message is the grade, complete, in Markdown. Its first line is
its title, a line that begins with `# `, with nothing above it. It is filed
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
