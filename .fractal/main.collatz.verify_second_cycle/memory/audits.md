---
name: audits
desc: |
  The node's audit ledger: one entry per iteration, the AUDIT seat's
  verdict on the iteration's central product, landed before COMMIT
  consumes it.
created: 2026-07-30T12:10:10Z
updated: 2026-07-30T12:10:10Z
---

# audits

## 45.1 — 2026-07-30T12:10:10Z

- Model stamp: Claude Fable 5 (claude-fable-5), attached AUDIT seat.
- Central product: REPORT.md sections for lots 1–3 (L683, L582, L581
  principal implication), each closed `refutation-failed`, with harness
  legs under `harness/lot{1,2,3}_*` and RECORD.md pointers.
- Verdict: SURVIVED — not refuted by this pass.
- Grounds, each from fresh command output in `tmp/audit/`:
  1. Contract check against `wiki/nodes/verify.md`, clause by clause:
     header block (vehicle, branch, pin, rooted paths) present; per lot
     (a) restatement carries every quantifier and fence (lot 1 kill
     sentence excluded as dependency-held; lot 3 scoped to
     `_index.md:24-32` only, confirmed against frozen bytes);
     (b) all 8 canonical modes + 8 named patterns filed item by item,
     not-applicable as verdicts; (c) weakest steps re-derived — I
     re-derived each myself (Abel route, LTE/primitive-root order,
     residue-class equality, three-case trichotomy, null-limit descent)
     and found no error; (d) attacks exhibited with output; (e) live
     ledger reads re-verified by me: L260 tier 2, L325/L326/L362 tier 1,
     L584 tier 0 corollary-only, L527 open definitional-only, L393
     consumed nowhere; Independence carries the four isolation facts as
     command output, the named first cycle, and the own-harness/own-seed
     statement; verdict words spelled in full. No missing part; not void.
  2. All three positive harness legs rerun fresh at their exact recorded
     commands: byte-identical printed output (tmp/audit/lot{1,2,3}_rerun.txt).
  3. All thirteen negative controls rerun on their recorded bounded
     domains: every one printed the recorded first witness and exited 1.
     (One rc=2 on first attempt was this seat's own zsh quoting of the
     two-flag control, resolved by separating the flags.)
  4. Report-killer hunt: no leg passes regardless of the claim — each leg
     has an executed failing input; lot 1's report honestly limits the
     finite scan to seam falsification and carries the universal claim on
     the re-derived source composition plus the rendered-page source
     audit (dossier PDF SHA dc2ab0a0... matches the pin's bytes, checked).
  5. The two reported frozen-surface defects verified from frozen bytes:
     `_proof.md:23` does write `S(N) > nu(N)/3` (fails at nu=0; repair
     `>=` is right), and `evidence/_index.md:38` writes `15/15 checks`
     while the fresh frozen-bytes canonical run prints exactly 14
     `[PASS]` lines (my recount and my own rerun both print 14).
  6. Structural disjointness: all three check.py import stdlib only
     (argparse/math/sys/fractions); no artifact or first-cycle code path
     is imported; the first-cycle method names in the READMEs are
     available from the corpus-adopted
     `.../garcia_tal_floor_import/evidence/verify/_index.md` descriptions
     inside lot 1's own frozen tree, so the independence statement stands.
- Non-blocking observations for the commissioner (no label correction
  needed, nothing tracked overstates):
  1. The recorded rerun commands use `tmp/venv/bin/python`; `tmp/` is
     git-excluded scratch, so on committed bytes alone the interpreter
     path will not exist. The harnesses are stdlib-only — any Python 3
     runs them — worth noting at keeper-leg adoption.
  2. The report's embedded outputs are the durable record of the
     tmp/execute artifacts; they byte-match my fresh reruns today.

### Fingerprint (45.1, last addendum)

Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
input's hash — the claim-bearing corpus surface has no tracked diff and no
untracked file outside the excluded node tree and memory, i.e. the corpus is
untouched). Exact command run, from the repo toplevel, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_second_cycle/.fractal/main.collatz.verify_second_cycle/NODE.md`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_second_cycle/.fractal/main.collatz.verify_second_cycle/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_second_cycle/.fractal/main.collatz.verify_second_cycle/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
