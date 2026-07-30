---
name: audits
desc: The audit ledger — one entry per iteration AUDIT verdict, appended.
tags: []
sources: []
created: 2026-07-30T22:33:58Z
updated: 2026-07-30T22:33:58Z
---

# audits

***

## Claude Fable 5 (claude-fable-5) — 2026-07-30T22:33:58Z — 68.1

**Central product:** the lots 1–2 verdict-bearing sections of `REPORT.md`
(lot 1 `refutation-failed`; lot 2 `refuted-as-stated`), with the preserved
harnesses `harness/lot1/cylinder_equivalence_reproduction.py` and
`harness/lot2/backward_inverse_and_factor_proof.py`, and `RECORD.md`
pointers; lot 3 and cross-lot composition filed as explicit pending stubs.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from my own fresh reruns and pinned-byte reads (outputs under
`tmp/audit/`):

- Contract check against `wiki/nodes/verify.md`, clause by clause: header
  block complete (vehicle, branch, pin `77fe4b83…cc3`, rooted paths, live
  reads named); Independence carries all four isolation results as command
  output plus the subscription/inbox record and the fixed-before-audit
  attack lists; both landed lots carry (a)–(e), 16 itemized checklist
  verdicts each (not-applicable filed, never silence), weakest steps
  re-derived, strongest attack exhibited with printed output and exact
  rerun commands, dependency check against the live parent-branch ledger,
  and verdict words spelled in full. Lot 3/composition are honest pending
  stubs. No missing part; the report is not void.
- Lot 2's `refuted-as-stated` grounds verified from the pin by my own
  `git show` reads: the lead's evidence line claims "Three independent
  exact-integer legs"; `evidence/util/direct_t_replay_check.py` docstring
  claims "Everything is exact integer arithmetic" while its §3 count check
  uses verdict-determining float comparisons `n_s >= K / 12 and
  min_a >= K / 6` (plus a float display); `evidence/util/trajectory_checks.py`
  cites `P2_OBSTRUCTION.md`, absent from the pinned lot tree
  (`git ls-tree` census). All three defects are real; the verdict word fits
  the charter's reproducibility-notes-are-claims and consequence-surface
  doctrines, and the report scopes it precisely (mathematical all-K core
  survived; repair shape reported, no corpus edit made).
- Both disjoint harness legs reran fresh and reproduced their recorded
  printed outputs exactly; both mutation modes (`--mutate cylinder`,
  `--mutate inverse`) fire with named red inputs carrying distinct exact
  computed integers, and source inspection confirms the mutations perturb
  the real computation (lot 1 branches the cylinder computation; lot 2
  flips the inverse-branch constant), not staged prints. No
  passes-regardless leg; no claimed-but-unexhibited attack.
- The lot 2 author aggregator reran fresh from the extracted frozen bytes:
  `checks=45 failures=0`, `ALL LEGS GREEN`, matching the report's quote.
- The live carrier cap-law defect verified by hand from the sanctioned (e)
  read: the block claims `2^{γ2^{hK}} > 2^K + 2` "for every K ≥ 1"; at
  γ=h=1, K=1 it reads 4 > 4, false — only an eventual-K statement follows.
  The report files it as a carrier defect that lot 2 does not consume;
  the priority-8 outbound notification (UUID `1689C02A`) is confirmed in
  `fractal radio sent` with the inbox still sealed (0 total).
- Scope: `git status` shows only this node's own untracked directory; no
  corpus file changed.

Minor notes, below verdict grade: the Independence wording "the
commissioning parent's recorded ruling" for the pin choice refers to
NODE.md's own pin text (no inbound ruling was received — inbox 0 total);
accurate but loose. Lot 1's (c) re-derives four steps where the contract
asks up to three — over-delivery, not a defect.

**Fingerprint** (audited-state token, command run exactly as recorded
below): token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the
claim-bearing surface (tracked project diff plus untracked project files,
memory wiki and node tree excluded) is empty, as expected for a verify
steward whose product lives under its own node tree.

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wstar_chain/.fractal/main.collatz.verify_wstar_chain/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wstar_chain/.fractal/main.collatz.verify_wstar_chain/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
