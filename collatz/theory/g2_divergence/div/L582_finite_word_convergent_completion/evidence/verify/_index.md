---
name: theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify
desc: |
  The corpus-local adoption bundle for L582's verification record:
  the batch fresh-context verification's independent keeper leg (verify_l582.py,
  residue-first cylinders + BSGS discrete logs + closed-form D3
  tail; verdict refutation-failed over all 2,036 nonzero words
  through length 10) with its exact witness table
  (completion_table.jsonl) and a self-contained in-repo rerun
  recipe, plus the 4.11 record-audit leg (audit_record.py). Exact
  integer arithmetic; standard library only; exit 0 = green.
tags: []
sources: []
created: 2026-07-30T22:04:54Z
updated: 2026-09-17T09:33:17Z
---

# theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/_index|..]]

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/README|README]]: Rerun and sensitivity recipe for the batch verification's keeper harness verify_l582.py and its completion table kept in this directory.

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/audit_l582.py|audit_l582.py]]: ...

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/audit_record.py|audit_record.py]]: ...

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/completion_table.jsonl|completion_table.jsonl]]: ...

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/fidelity_report|fidelity_report]]: Non-author whole-statement fidelity audit of L582 at its pinned commit, verdict fidelity-confirmed -- Collatz.L582.claim renders the ledger statement's four clauses without a dropped quantifier, hypothesis, fence, map convention, or certificate clause, with every out-of-domain total definition fenced. The correspondence half of the tier-2 gate only; it does not audit the Lean proofs, re-prove L582, or move the tier.

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/verify_l582.py|verify_l582.py]]: ...

***

The adopted keeper legs of L582's verification record. Both legs are
frozen verification records, maintained never re-derived, per the
evidence law; both are exact integer arithmetic, standard library
only, deterministic, exit 0 = green. Every rerun below uses only
committed bytes — `tmp/` paths are git-excluded scratch outputs.

**Leg 1 — `verify_l582.py` (the batch verification harness).**
Author: the batch fresh-context verification's independent verifier,
charged to refute L582 frozen at
pin `dc7eab8c759a9aad567565a1301e03056373abae`; verdict
**refutation-failed** on the whole statement. Structurally disjoint
from `evidence/main.py`: it composes the affine branches for the
carry, enumerates residues mod 2^N to rebuild the parity cylinders
(rather than words first), solves the power-of-two congruence by
baby-step/giant-step (rather than brute force), and evaluates the
infinite 0^{E-N}(10)^inf tail by an exact closed-form D3 maximum —
covering all 2,036 nonzero words through length 10, including the
clause (iv) D3/pd surface `main.py` leaves unexercised. The leg
checks the FROZEN card bytes (tier 0, pre-adoption), so it runs
against a reconstruction of its original pin, from the repo root:

```sh
mkdir -p tmp/l582_frozen
git archive dc7eab8c759a9aad567565a1301e03056373abae | tar -xf - -C tmp/l582_frozen
python3 collatz/theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/verify_l582.py \
  --root tmp/l582_frozen \
  --max-length 10 \
  --jsonl tmp/completion_table_regenerated.jsonl
```

Green = 9/9 grouped checks over 2,036 words; the regenerated table is
byte-identical to the committed `completion_table.jsonl`.
Tooth: the same command with `--max-length 6 --negative-control` must
exit nonzero at an injected carry mismatch. The committed
`completion_table.jsonl` is the record's exact witness table: one
deterministic row per nonzero word — the integer inputs of
n_E = (2^E − carry)/3^O plus the independently enumerated residue,
endpoint exponent, finite-prefix D3 values, pd positions, and largest
post-cutoff score.

**Leg 2 — `audit_record.py` (the record audit).** Author: the
independent verifier of a later batch fresh-context verification,
charged against the L582 verification RECORD frozen at pin
`97dee8c3ceefca73a2079e4a4250a6d240d02449` — not against the row's
mathematics. That verification's report of record, filed at commit
`2ea1eea7`, is retained as a readable copy,
`theory/g2_divergence/L393_exact_factorization/evidence/verify/assets/batch_report.md`,
under
[[theory/g2_divergence/L393_exact_factorization/evidence/verify/_index|L393's
verification home, its first subject's claim, whose index records the
provenance and the copy's substitutions]]; this record audit is its
Subject 5. A third route: it resolves the record's cited references
as Git objects at the pin, reconstructs every completion
last-letter-first from its power-of-two endpoint, directly replays
all 2,036 integer prefixes against the committed table, and audits
the claim tree against the grading contract. At the pin the batch
harness, its README, the completion table and the batch report were
tracked in the batch verification vehicle's runtime directory, not
beside the claim; the audit locates that directory inside the
`git archive` extraction of the pin by pattern, reads them there, and
compares the durable `verify_l582.py` and `completion_table.jsonl`
beside it byte for byte with those pinned files. The batch report of
record itself is retained as a readable copy, edited in place under
convention 9, at
`theory/g2_divergence/L565_ks_mass_closing_composite/evidence/verify/report.md`
under
[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/verify/_index|L565's
verification home, its first subject's claim]]; L582 is its Subject 5. From
the repo root:

```sh
mkdir -p tmp/l582_record_frozen
git archive 97dee8c3ceefca73a2079e4a4250a6d240d02449 | tar -xf - -C tmp/l582_record_frozen
python3 collatz/theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/audit_record.py \
  --repo-root . \
  --root tmp/l582_record_frozen \
  --commit 97dee8c3ceefca73a2079e4a4250a6d240d02449
```

Green = 2,036/2,036 certificates, exactly the three frozen-record
findings (`missing_corpus_local_adoption_bundle`,
`unnamed_second_grader`, `unreproducible_literal_recipe`),
`EXPECTED_FINDINGS=3`, and `L582_RECORD_AUDIT_PASS` — the audit is
pinned to the pre-repair record, so its findings stand as a frozen
record even now that the bundle exists. Teeth (each must exit
nonzero): `--tooth corrupt_first_E`, `--tooth ignore_adoption_gap`,
`--tooth ignore_recipe_gap`, `--tooth ignore_grader_gap`.

The fidelity report is the fidelity reviewer's document, edited in place
under convention 9: its vehicle and freeze lines name the reviewer and
the author branch by role, and its dependency-check command is written
against the parent commit it read; the pinned commit, read surface,
findings and verdict are unchanged.

**Statement rewording after the audit.** The claim's `statement:` field
was reworded once after the fidelity audit: the map bracket's citation
gloss "L260(T1), tier 2" now reads "L260(T1)", dropping the cited
premise's stale tier. The audited text is the statement at the fidelity
report's pinned commit `5b452fa9fb5e61463189df82519fdd0ab2ec0603`,
identical to the statement at revision
`bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`, the last before the
rewording; the reworded statement is mathematically identical to it —
no hypothesis, conclusion, quantifier, convention or constant changed —
so the audit's object is unchanged, and the Lean statement
`Collatz.L582.claim` is untouched.

On 2026-10-02 `audit_l582.py`, the statement-surface audit, was converted to
read the card, ledger, Lean statement files and manifest from the tree by
path, and its `--pin` flag and commit check are gone; it exited 0 on that
tree, and the conversion is not a rerun of the audit. The running check is
the claim's
`collatz/theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/main.py`,
which passes. `audit_record.py` audits the record as it stood on 2026-07-30;
it is declared historical and is not rerun.
