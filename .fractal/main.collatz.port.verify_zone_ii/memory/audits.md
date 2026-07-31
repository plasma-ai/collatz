---
name: audits
desc: |
  Audit-seat verdict ledger for this node's iteration products.
tags: []
sources: []
created: 2026-07-31T01:15:06Z
updated: 2026-07-31T01:15:06Z
---

# audits

## Claude (Fable 5, claude-fable-5) — 2026-07-31T01:15:06Z — 76.1

**Central product:** the verdict-bearing verify report
`.fractal/main.collatz.port.verify_zone_ii/memory/report.md` (with the
preserved harness `.fractal/main.collatz.port.verify_zone_ii/harness/` and
root `RECORD.md` pointing at it), carrying seven per-component verdicts:
C1/C2/C3/C6/C7 refutation-failed, C4/C5 refuted-as-stated on the frozen
evidence tree's false exit-gating claims.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from my own re-derivations (all fresh, in `tmp/audit/`):

- **Contract complete.** All 38 mandated H2 headings present and exact
  (grep; independent rerun of `harness/check_report.py` printed
  `PASS (38 exact H2 headings, 112 checklist verdicts, 7 final verdicts)`);
  (a)–(e) filed per component with 16 item-by-item checklist verdicts each,
  not-applicable filed as verdicts; the two pointed-elsewhere disciplines
  handled as pointers, never (b) line items; header block carries vehicle,
  branch, pin, rooted paths; independence section carries the four
  isolation facts, the empty-subscription check, and inbox UUIDs `[]`;
  verdict words spelled in full; no tier asserted anywhere.
- **The refutation target exists in the frozen bytes.** The pinned
  evidence `_index.md` states verbatim: "`main.py` runs the five probes
  under `util/` and exits 0 only if every one does," and says
  `rung5_exact_deep.py` "decides both the posed bound and its repair."
- **The static defect is real** (read by me from the frozen files):
  `s2_refutation.py` computes `verdict` in `check_rung` and `main()` never
  propagates any result to the exit code (bare `main()`, no `sys.exit`);
  `rung5_exact_deep.py` contains no assert, raise, or exit path at all.
- **The dynamic attack reproduces from scratch.** A fresh `git archive`
  extraction of the pin with the single mutation `WITNESS[5]: 7 -> 1`
  printed `CERTIFICATE VALID: False`, then `== probe s2_refutation: PASS`,
  then `ALL PROBES PASS`, and exited 0
  (`tmp/audit/mutation_run.log`, `exit_status=0`). The exit-gating claim
  falls; C4/C5 `refuted-as-stated` is warranted on that pinned claim
  surface, with the mathematics expressly recorded as corroborated.
- **The corroboration legs re-ran green and are not decoration.** The
  whole preserved harness re-run by its stated command printed the final
  line `ZONE-II VERIFIER HARNESS: PASS (15 corroborations, 1 reproduced refutation)`
  with exit 0, byte-identical to the preserved log
  (`tmp/audit/independent_rerun.log`, `diff` = IDENTICAL). Failing-input
  hunt: mutating the pole exponent 370→371 in a scratch copy of
  `c6_census_pole.py` fails loudly (AssertionError, exit 1,
  `tmp/audit/c6_mutation.log`); each leg's printed output names its
  failing input; the author-gate leg would fail if `main.py` were properly
  exit-gated, so it can fail on both sides of the boundary.
- **Dependency checks under part (e) hold.** The frozen card's only ledger
  mentions (L34, L261, L315, L528; sibling L419 outside the in-scope
  paragraph) sit in fence or
  conditional-instrument prose ("no divergence conclusion can ride",
  "stated by that claim as missing, not asserted") — none consumed as a
  premise; L568 is target/home only; live ledger read via
  `git show main.collatz.port:math/lemmas.md` at parent
  `0ce87e9bc90befd348c97ef86544552f85121948`; merge-base unmoved at the
  pin.

Residual (not verdict-changing): the report does not separately file that
frozen `rung5_bsgs_crosscheck.py` covers only three selected deep classes
plus one certificate class — the index's operative sentence ("confirms the
M = W·N^II identity at every window length") is true for the classes it
reaches, so this is an ambiguity residue, already visible in the EXECUTE
record, not a suppressed finding.

**Fingerprint** (audited-state token, run after all writes; the report and
harness live under the node tree and sit outside this hash by design —
the token certifies the corpus surface alone):
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash: no
tracked project diff, no untracked project files outside the excluded
memory and node tree; `git status --porcelain` printed only
`?? .fractal/main.collatz.port.verify_zone_ii/`). Exact command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_zone_ii/.fractal/main.collatz.port.verify_zone_ii/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_zone_ii/.fractal/main.collatz.port.verify_zone_ii/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_zone_ii/.fractal/main.collatz.port.verify_zone_ii`.
