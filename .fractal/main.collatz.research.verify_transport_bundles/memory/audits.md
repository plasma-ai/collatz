---
name: audits
desc: |
  The attached AUDIT seat's verdict ledger: one entry per iteration on the
  iteration's central product, with the audited-state fingerprint.
tags: []
sources: []
created: 2026-07-30T14:44:20Z
updated: 2026-07-30T14:44:20Z
---

# audits

## Claude (Fable 5), attached AUDIT seat — Thu Jul 30 14:43:31 UTC 2026 — 51.1

**Central product:** the three-lot verification report `memory/report.md`
(candidate verdicts: LOSSLAW refuted-as-stated; BARRIER refuted-as-stated;
STEPCL refuted-as-stated) with the four-program harness under
`memory/harness/`.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from fresh artifacts: (1) the mandated thirteen-heading skeleton is
byte-exact and every contract part is present per claim — (a) restatement,
(b) all sixteen checklist items plus the two pointed-elsewhere disciplines,
(c) three re-derivations, (d) an exhibited strongest attack, (e) the live
parent-ledger dependency check with the L580/L337 dual readings; verdict
words are spelled in full throughout. (2) I re-ran all four harness programs
fresh in `tmp/audit/` from the report's stated commands: all normal runs
print substantive PASS detail and the four `--inject-fault` controls each
print a named failure and exit 1. (3) I independently confirmed every
decisive literal finding against the `git archive` bytes at the pin with my
own greps: the BARRIER page carries both "for five" (desc) and "For seven of
the nine" (section 2a) / "unachievable for seven" (section 5(6));
the LOSSLAW page's 36-cell re-entry sentence has no matching check or
definition in the lot A evidence scripts; no frozen script in either pointed
evidence home performs the claimed prime-by-prime cofactor order-minimality
checks; STEPCL's `main.py` contains only the 2593/6791 witnesses against the
page's "C1/C2 refutation witnesses" coverage note. (4) I re-verified the (e)
tier pins against `git show main.collatz.research:math/lemmas.md`: all
carrying rows stand at the tiers the report states, zero stale marks.
(5) The three disjoint reproduction legs are genuinely different routes
(descending modular halving with Fraction drift for A; forward greedy rays
with induced-map enumeration for B; target-directed ancestor certificates
with BSGS and divisor-first sweeps for C), each with a named failing input.

Non-blocking observations, for the grading chain: (i) the five/seven cells
inside `verify_barrier.py` are transcription checks (hardcoded row sets);
the byte-reading exhibit for that finding is `frozen_surface_audit.py`,
which the report correctly credits — no verdict rides a decoration-only
leg. (ii) The BARRIER direction-law finding (the unproved necessity
direction of the "exactly when" biconditional, shown by a countermodel
schema) is filed under the "circular use" checklist bucket; the substance
is sound and separately carried in the per-part findings — the bucket label
is a classification quibble, not a defect. (iii) The package-level verdict
word (refuted-as-stated on a package whose named parts partially survived)
follows the docket's "claim verdict on the package as filed" instruction,
with the surviving parts explicitly enumerated per lot — the commissioning
chain has what it needs to classify.

No tracked corpus file carries any label this verdict contradicts (the
corpus surface is untouched); no correction extension is needed.

**Audited-state fingerprint:** token
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-surface hash: the
tracked project diff and untracked project files, memory wiki and node tree
excluded, are empty), recorded beside the exact command text:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_transport_bundles/.fractal/main.collatz.research.verify_transport_bundles/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_transport_bundles/.fractal/main.collatz.research.verify_transport_bundles/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
