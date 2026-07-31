---
name: audits
desc: The attached-audit verdict ledger — one entry per iteration, verdict-first.
created: 2026-07-31T05:38:43Z
updated: 2026-07-31T05:38:43Z
---

# audits

## Claude Fable 5 (claude-fable-5) — Fri Jul 31 05:37:21 UTC 2026 — 85.1

**Central product:** `REPORT.md` — the L601 whole-statement fidelity audit at
freeze `e6870cdc2986eeecde8f1314de3e7c2674313b85`, filed with overall
`fidelity-defect` and verify-channel `refuted-as-stated` on two grounds:
(1) the undisclosed pd-free `WordH1` vacuity convention, and (2) three offered
certificate declarations "do not exist in the frozen compiled surface."

**Verdict: REFUTED.**

Ground (2) is false, and with it the report's top summary, its
"Consequence sentences" checklist row, the Surface-reduction section's
"absent" finding, the Disclosure-audit section's nonexistence finding, part
of the Strongest-attack section, and the Overall-verdict paragraph's "all
three named offered certificates are absent." All three declarations EXIST
in the frozen artifact, in module
`Collatz.G1Tower.L601_TapeInfinitudeForm.Minimal` (a leaf module listed in
the frozen manifest's module universe), under exactly the offered names,
with types that say exactly what the docket's surface reduction claims.
Reproduction (my own probe, this pass):
`git grep -c` at the pin finds the names in `Minimal.lean` (7/2/5
occurrences); then
`cd lean && lake build Collatz.G1Tower.L601_TapeInfinitudeForm.Minimal && lake env lean ../.fractal/main.collatz.verify_l601_fidelity/tmp/audit/AuditCheckMinimal.lean`
prints (captured at `tmp/audit/audit_check_minimal.out`, exit 0):
`Collatz.L601.realized_of_hasFiniteBinarySupport : ∀ (w : Word), HasFiniteBinarySupport (nu w) → ∃ n, Realizes n w`;
`Collatz.L601.tifStar_iff_canonical : TIFStar ↔ ∀ (n : ℕ), 1 ≤ n → DivStar (wordOf n) → WordH1 (wordOf n) → False`;
`Collatz.L601.divergentOrbit_of_pdDepths : ∀ {n : ℕ}, PdDepthsTendToInfinity n → DivergentOrbit n`.
The report's negative evidence was `CheckOffered.lean`, which imports only
the `Fidelity` module; `Minimal` is imported by nothing, so
`unknownIdentifier` there does not witness nonexistence — the exact
report-killer class "a leg that passes whether or not the claim holds": that
probe goes red both when the names are absent and when they live in a
non-imported frozen module. The input that would have caught it: importing
`...L601_TapeInfinitudeForm.Minimal` (or grep over the whole frozen L601
directory, which the search fence allowed).

What SURVIVED this pass (not verified, in the tier sense — merely not
refuted): ground (1), the vacuity-convention defect. Re-derived from frozen
bytes: `Statement.lean:31-33` declares the all-ones `⊤` depth "the only junk
convention"; `WordH1` (`Statement.lean:185-187`) is the literal implication
form, vacuously true on pd-free words; the card contains no
vacuity/convention language (scoped grep empty); `Fidelity.lean` probes only
all-zero/all-ones/even-seed words. The pd-free continuum family's
block-growth inequalities (3r_m > 5s_m ≥ 3d_k + 2j; Z_N = O(log N) forcing
DIV*) re-derive cleanly. Also reproduced exactly: the canonical harness leg
(rerun byte-identical to `tmp/execute/l601_statement_attack.out`, exit 0,
at its stated command); all three mutation legs (true exit 1 with the
report's exact witnesses; captured under `tmp/audit/`); the frozen
extraction (every `tmp/execute/frozen` file byte-equal to
`git show e6870cdc:<path>`); the manifest L601 row (sha
`b9f18c203b...f4cb` = mission pin); the live ledger rows.

**Repair for the next PLAN to pose (labels only here; not repaired by this
seat):** re-file the report with ground (2) withdrawn — surface reduction
re-adjudicated against the three existing certificates (their types verify
the reduction as offered), the disclosure audit re-run under their
existence, the checklist row and summary/overall paragraphs restated — and
the overall verdict re-derived from whatever grounds then stand (ground (1)
as re-derived here, plus any residual disclosure finding about the
certificates living in `Minimal.lean` rather than the two named
statement-fidelity files, stated as fact rather than nonexistence).

**Correction extension (post-verdict, this seat's pen):** tracked-label
corrections applied to `memory/state.md` (the "absent from the frozen
compiled fidelity surface" assertion) and `RECORD.md` (the "missing offered
certificates" pointer line), each now stating the audit-established fact and
pointing here. `REPORT.md` itself is left for the next PLAN's repair — its
re-adjudication is work, not a label.

**Fingerprint (after all writes):** token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash: the corpus surface outside this node's tree and memory
carries no diff and no untracked files). Exact command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l601_fidelity/.fractal/main.collatz.verify_l601_fidelity/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l601_fidelity/.fractal/main.collatz.verify_l601_fidelity/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
