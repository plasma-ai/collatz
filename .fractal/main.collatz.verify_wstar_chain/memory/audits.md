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

***

## Claude Fable 5 (claude-fable-5) — 2026-07-30T23:22:39Z — 68.2

**Central product:** the lot 3 (`pd_ladder_and_h1_reach`) verdict-bearing
section of `REPORT.md` (verdict `refuted-as-stated`), the closed
`## Cross-lot composition` section, the final `## Verdicts` table (lot 1
`refutation-failed`; lots 2–3 `refuted-as-stated`; composition not
accepted as filed), and the preserved disjoint leg
`harness/lot3/wstar_rotation_affine_reproduction.py`.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from my own fresh reruns and pinned-byte reads (outputs under
`tmp/audit/lot3/`):

- Contract check against `wiki/nodes/verify.md`, clause by clause: header
  block updated with the lot 3 extraction command; Independence extended
  with the closing PREPARE's four checks; lot 3 carries (a)–(e), (6), and
  Verdict with 16 itemized checklist verdicts (not-applicable filed);
  verdict words spelled in full everywhere, including the final table.
- The `refuted-as-stated` grounds verified from the pin by my own
  `git show` reads: `_index.md:14` and `:241–245` label the kill THEOREM
  `candidate proof` yet assert "W★ is a **proved instance** of TIF*'s
  demand"; `_index.md:222–224`'s Lemma-E parenthetical claims a
  transition-containing window "swallows" the preceding stretch's
  `≥ 43·2^{e−21}` letters — false for a window starting one symbol before
  the transition (conclusion repairable via Lemma C's `d ≤ K+5`);
  `reach_law_and_witness.py` builds its DIV* verdict from binary floats
  (`s += 1.0/(3.0*(k+2))`) under an "Exact integer witness" comment,
  certifies "unbounded (harmonic)" from four increasing marks, and makes a
  verdict-determining float ratio comparison; its H1 trend predicate is
  exactly positivity plus one average increase (lines 265–271);
  `complexity_lemma_check.py:265` guards `13K²+130K+10`, not the theorem's
  `13K²`. All defects real; the verdict word fits.
- The disjoint leg reran fresh at its exact recorded command and printed
  byte-identical output (diff against `tmp/execute/lot3/disjoint_run.txt`:
  IDENTICAL); `--mutate-first-m` fired fresh with the named red input
  `block:0,d:21,q:7,m:8` and exit 1. The three semantic coverage attacks
  are computed predicates fed counterinputs (harness lines 286–313),
  faithful to the frozen predicates I read from the pin — no staged
  prints, no passes-regardless leg; FAIL-INPUTS names a failing input for
  every check.
- `div_bound_attack.py` reran fresh: 4,054 one-positions with `P_k > k+2`,
  first `(5,8,8)`, last `(29999,30015,30014)` — the reach driver's
  harmonic termwise bound is false as claimed.
- The frozen aggregate reran fresh from the extraction I verified against
  `git show` (all four files MATCH): `checks=19` + `checks=14`,
  `failures=0`, `CROSS-PIN GREEN`, `ALL LEGS GREEN` — matching the
  report's quote.
- Restatement spot-checks against pinned bytes: `D_i = ceil(log2(i+2))+20`
  (line 129), `K = 130+2⌈log₂(M+1)⌉`, `n = 13K²+130K+10`, the exclusion
  inequality `2^70(n+2)^3(3M+n)^5 < 243·2^{5K}` (lines 252–256), and the
  rung-label census ("*Proved* (own chain, …)" at lines 40–41,
  `Computational evidence` at 95, `candidate proof` at 241) — faithful.
- The (e) live reads match my own PLAN-time reads (parent
  `586007ed…`, L527 open, L601/L614 tier 0, L260/L261 tier 2); scope
  clean — `git status` shows only this node's own tree.

**Defect found and corrected (label pen):** node-root `RECORD.md` still
said "Lot 3 and the final cross-lot composition are pending in their
explicit REPORT.md stubs" — tracked text the delivered report contradicts,
and the contract's RECORD.md-pointer clause unmet as delivered. Corrected
in place to point at the landed lot 3 section, composition section,
verdicts, and the preserved `harness/lot3/` leg. No other tracked text
needed correction; the report itself required no change.

Minor note, below verdict grade: the report's (d) does not restate that
`check_e_constants.py` lives in `tmp/execute/lot3/` rather than
`harness/lot3/`; the Lemma-E constant hunt is independently covered by the
preserved disjoint leg, so no contract clause is affected.

**Fingerprint** (audited-state token, after all writes including the
RECORD.md correction; NODE_DIR was verified set to this node's directory
and the command run exactly as recorded below): token
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the claim-bearing surface
(tracked project diff plus untracked project files, memory wiki and node
tree excluded) is empty, as expected for a verify steward whose product
lives under its own node tree.

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wstar_chain/.fractal/main.collatz.verify_wstar_chain/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wstar_chain/.fractal/main.collatz.verify_wstar_chain/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
