---
name: theory/g2_divergence/L393_exact_factorization/evidence/verify
desc: 'Independent verify lane for L393: the adopted independent harness verify_l393_ab.py, structurally disjoint from evidence/main.py -- exhaustive Boolean cell-model enumeration over all 16 occupancy masks, raw one-step-T orbit prefixes from its own seed stream, Fraction-only atanh log enclosures with a proved tail bound, and a prose-bytes leg reading the claim card and proof page from the tree; assets/ holds the readable copies of the two (a)+(b) reports of record.'
tags: []
sources: []
created: 2026-07-30T15:29:00Z
updated: 2026-09-17T09:33:17Z
---

# theory/g2_divergence/L393_exact_factorization/evidence/verify

[[theory/g2_divergence/L393_exact_factorization/evidence/_index|..]]

[[theory/g2_divergence/L393_exact_factorization/evidence/verify/staged_record/_index|staged_record/]]: The kernel author's staged L393(a)+(b) statement-correspondence
package, kept in the claim's verify lane as the object of the open
re-audit: the staging README (the modules at filing, the
auditor's reading list, the disclosed safe-direction rendering
choices) and the sentence-by-sentence correspondence note.

[[theory/g2_divergence/L393_exact_factorization/evidence/verify/verify_l393_ab.py|verify_l393_ab.py]]: ...

***

The independent verify lane for L393(a)+(b): a single adversarial
harness, structurally disjoint from the claim's own evidence — it
attacks the factorization by exhaustive Boolean cell-model
enumeration, builds orbit prefixes by raw one-step T iteration from
its own seed set, and encloses every logarithm in exact rational
arithmetic with a proved tail bound. It reads the claim card and
proof page from the tree. Beside it,
staged_record/ keeps the staged statement-correspondence package —
the object of the fragment's open non-author re-audit.

**Statement rewording.** The card's `statement:` field was reworded after
both audits, on top of revision e5da114b8, to remove a predecessor identifier
from its dependency-cone rider (the sentence naming L535); clauses (a)+(b),
the object audited at pins 97dee8c3ceefca73a2079e4a4250a6d240d02449 and
363fde285d4b853069cfe1c820ea5d7b50278498, are untouched, and the reworded
statement is mathematically identical to the audited text, so the audits'
object is unchanged. The kernel modules under
`lean/Collatz/G2Divergence/L393_ExactFactorization/` and the staged record are
untouched.

The complete rerun invocation, from the repository root (every bound
parameter is required by the harness and recorded here so the run is
self-contained; exit 0 = green):

```sh
python3 collatz/theory/g2_divergence/L393_exact_factorization/evidence/verify/verify_l393_ab.py \
  --root . \
  --seed-count 48 --seed-max 1000001 --seed-state 20260730 \
  --anchor-seed 31 --odd-cap 96 --t-step-cap 8192 --w-max 12 \
  --log-sample-cap 256 --log-terms-cap 512 \
  --log-target-denominator 1000000000000000000000000 \
  --dip-constant 3
```

Expected terminal line: `ALL INSTRUMENT CHECKS PASS` (its trailing
verdict-carrier sentence concerns the pre-repair pin and is historical
provenance). Named failing inputs: `--mutation partition_overlap`,
`--mutation wrong_kill_fd`, `--mutation assert_b_required`,
`--dip-constant 100`, or `--log-terms-cap 1`.

**Preserved reports of record (`assets/`).** The two independent
verifications of the repaired clauses (a)+(b) that the card's
verification record cites filed their reports inside the verification
vehicles' runtime directories, which commit
`c38df5acb4c6030d2f47bd8c6b657f8bbabbbcb2` (2026-09-04) removed from
the tree; neither report ever had a home in the corpus proper (theory,
research, library), which is why readable copies are filed here. Each
copy keeps every subject's restatement, checklist, weakest steps, strongest
attack, dependency check and verdict, the harness index with its rerun
commands and printed results, and the subject revision, paths, scope,
dates and verdict as written; the differences from the original are
mechanical and listed below. In both copies a SHA-256 that the report's
prose gives as the identity of a repository file is omitted, keeping the
sentence it supported (a byte match, or a read by commit and path);
digests inside a program's own printed output are kept as that program's
record of what it ran with. In both copies the original's batch
vocabulary is written in the corpus's terms (subject, batch report,
assignment), and the path of
the review contract the verifiers read, `wiki/nodes/verify.md`, carries
a one-line gloss naming its surviving law, `wiki/verification.md`.

`assets/batch_report.md` is the five-claim batch fresh-context
verification report whose Subject 1 is the repaired (a)+(b) statement at
pin `97dee8c3ceefca73a2079e4a4250a6d240d02449` (verdict
refutation-failed) and whose Subject 5 audits L582's verification record.
It is recovered from commit `2ea1eea7f176339bb547703b3d2d7b8c6d70a538`
(2026-07-30), where it was the verifier's tracked `REPORT.md`; the
original is 2069 lines. The copy writes the vehicle's name and
runtime directory `<verifier>` (the placeholder the corpus's other
adopted batch reports use), the author branch `<author-branch>`, the
earlier batch verification's runtime directory that Subject 5 audits
`<audited-verifier>` (in the header, the Harness index and the two
Subject 5 sentences that named that vehicle, original lines 1832 and
1947), and the first (a)+(b) cycle's runtime directory
`<first-verifier>`; writes "the vehicle's own state file and
isolation record" for the two state files in the Subject 5 read list
(original line 46); resolves the four dependency-check ledger reads
written against the author branch to the parent tip the Independence
section records at every verdict,
`0745ba5658eb08bd22e338986502a5f69ae29144`, so each replays from the
repository history; reduces the Independence section (original lines
66–139) to its facts — the isolation checks without step names or
command transcripts, the subscription and inbox facts without the
messaging command names and counts, and the sentences that every
extraction matched `git show` byte for byte kept while the SHA-256
values are omitted; omits the SHA-256 of the regenerated L582 table at
both places it is written (original lines 438 and 2016), keeping the
byte-match sentences, and the SHA-256 of the saved ledger snapshot in
Subject 5's dependency check (original lines 2044–2045), keeping the read
by commit and path; and writes "the verifier's venv" for the vehicle's
venv (original line 358).

`assets/regrade_report.md` is the report of the separate
fresh-context verification of the repaired (a)+(b) statement at pin
`363fde285d4b853069cfe1c820ea5d7b50278498` (verdict
refutation-failed; disjoint harness; blind to the first cycle),
recovered from commit `6b3e19e1837a082cfebd1ced6a144a59dbf70ec3`
(2026-07-30), where it was the verifier's tracked `REPORT.md`; the
original is 495 lines. The copy writes the vehicle `<verifier>`
and the author branch `<author-branch>`; resolves the dependency-check
ledger read to the parent head the report records,
`77fe4b8304f45bb94eb23b21da2a21d18b096cc3`; replaces the header's two
lists of station instruction pages and of the vehicle's own state files
(original lines 28–52) by the verification contract, the corpus law
pages the report actually read, and the verifier's two harness files,
and writes "no other verification vehicle's directory" in the
no-contaminated-reads line that follows (original line 53); writes "a
prior verifier's report" for the earlier report in finding 13
(original line 174) and "first isolation baseline" and "first
baseline" for the step-named baseline in the Independence section
(original lines 458 and 466); and in the Independence section omits
two abbreviated file hashes (keeping the sentence that the pinned claim
and proof reproduced byte for byte) and reduces the communications item
to its facts. The verifier's disjoint harness, `harness/README.md` and
`harness/verify_l393_repaired.py` beside the report at that commit, is
not adopted here; it is read from that commit's tree at the same
directory.

On 2026-10-02 the harness was converted to read the two pages from the tree
by path, and its `--pin` flag, which only named a commit, is gone; it exited
0 on that tree with the invocation above, and the conversion is not a rerun
of the verification. The running check is the claim's
`collatz/theory/g2_divergence/L393_exact_factorization/evidence/main.py`,
which passes.
