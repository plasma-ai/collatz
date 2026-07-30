---
name: audits
desc: Attached-audit verdict ledger for the verifier's report and harness.
tags: []
sources: []
created: 2026-07-30T06:50:24Z
updated: 2026-07-30T10:58:21Z
---

# audits

- **EXECUTE candidate presented for attached AUDIT — L575:**
  `refuted-as-stated`. The canonical mathematical fence survived, but the
  pinned `evidence/util/gap_bound.py:24` necessity sentence says \(s_2\ge150\);
  exact certified-bracket arithmetic gives the attained \(J=2\) G2 threshold
  \(s_2=139\). Central rerun:
  `python3 harness/L575/statement_strength_attack.py --controls --repo-root .`.
  This is the product under audit, not the attached AUDIT verdict.

- **Claude Fable 5 (claude-fable-5), attached AUDIT.** 2026-07-30T06:58:19Z.
  Label `40.1`. Central product: `report/report.md` (header + independence +
  L575 parts (a)–(e), pre-adjudication verdict `refuted-as-stated`) with
  `harness/L575/`. Verdict: **SURVIVED** — not refuted by this pass, never
  "verified". Reasons, each from output produced fresh in this seat:
  (1) contract clause-by-clause: header block, four independence facts as
  command output, all 16 checklist modes filed item-by-item, three weakest
  steps re-derived (the (c)1 fence trichotomy, (c)2 run/carry/element laws,
  and (c)3 integer floors re-checked by hand in this audit), strongest attack
  exhibited with exact witnesses, (e) read from the live parent bytes;
  verdict words spelled in full everywhere. (2) Fresh reruns in
  `tmp/audit/`: `python3 harness/L575/main.py --repo-root .` exits 0 with all
  five legs PASS and figures matching the report (491,520 triples =
  442,380 + 49,140; caps 114@26/190@74/49/138@114; tail false@144 true@145;
  27 author PASS rows = 15 + 12); `--controls` prints exactly five
  `CONTROL FLIPPED` lines with the report's witnesses plus the explicit
  `CONTROL REJECTED AS DECORATIVE` for the plan's nonflipping `X*+1`
  mutation; both statement-attack runs reproduce the ±margins
  digit-for-digit and the 150→139 correction control flips. No leg passes
  regardless — each control names the input that makes it fail. (3) Byte
  confirmation from the pin, not the harness: `gap_bound.py:24` says
  "Theorem G needs s_2 >= 150" while lines 163–175 of the same frozen file
  compute the exact threshold 139 ("not a necessity"); `independent_caps.py:167`
  fires only at `>= 3^s(n+2^m) + 2^(s+m)`, one denominator lenient, as
  reported; parent ledger at `60088d04…`, SHA `54497dcb…`, zero
  `standing: stale` occurrences; extraction digests 5011c8c0/b4dc318c/3d3bb92b
  match. (4) The classification EXECUTE asked this seat to attack — filing
  the ROW as `refuted-as-stated` on a false pinned-artifact necessity
  sentence while the canonical proposition survived — is canon-consistent:
  the mission's row-1 brief places every "requires Y" sentence in audit
  scope, the verify checklist makes reproducibility notes claim surfaces
  with demotion on sight wherever found, and the report states the exact
  scope of what fell in its opening paragraph with no tier motion. Adjudication
  of repair-versus-demotion is the commissioner's, as the report itself says.
  No tracked-file label correction was needed (verdict not REFUTED; the only
  tracked surfaces are untouched corpus files).

- **Fingerprint for the 40.1 entry (audited-state token), recorded after
  all its writes:** `041d23e8310863fac747291ca3cb367b9050f7b4`, produced
  by exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3`
  (so the hashed surface is the tracked project diff — empty — plus the
  untracked `harness/` and `report/` files, memory and the node tree
  excluded).

- **EXECUTE candidate presented for attached AUDIT — L573:**
  `refuted-as-stated`. The repaired fixed-cell nonintegrality theorem, the
  exceptional-only interval scope, the exact threshold 145, and the
  candidate-relevance arithmetic all survived; the row fell on the frozen
  `_proof.md` §3 reproducibility sentence ("the evidence certifies
  primitivity by the exhaustive log table") which is false against the
  committed `evidence/main.py` (prime-cofactor exponent tests + per-target
  BSGS, no exhaustive orbit). Separately, part (e) fails under both the
  current-ledger and strict batch readings (L575 tier 0 live;
  batch-internal L575 filed refuted-as-stated in row 1). Central rerun:
  `python3 harness/L573/statement_surface_attack.py --repo-root .`. This
  is the product under audit, not the attached AUDIT verdict.

- **Claude Fable 5 (claude-fable-5), attached AUDIT.** 2026-07-30T07:44:45Z.
  Label `40.2`. Central product: the L573 section of `report/report.md`
  (opening verdict paragraph + parts (a)–(e), pre-adjudication verdict
  `refuted-as-stated`) with `harness/L573/` and the report header's L573
  path/isolation extensions. Verdict: **SURVIVED** — not refuted by this
  pass, never "verified". Reasons, each from output produced fresh in this
  seat under `tmp/audit/`:
  (1) Contract clause-by-clause: header block extended with the nine L573
  frozen paths and preserved code; the independence section carries the
  40.2 continuation facts (clean/no-merge at `1171b539`, invariant
  merge-base `cc80536b…`, resolving pin, per-file extraction digests
  including the known-stale `dce08c37…` blob, subs `[]`, inbox 0);
  L573 (a)–(e) all present; exactly 16 checklist bullets (counted 16 by
  grep over lines 381–454) plus the two pointed-elsewhere disciplines
  filed where they bite; three weakest steps re-derived — (c)1's 478 and
  91,226,277 partial sums re-checked by hand in this seat, (c)3's 2/3
  ratio-persistence argument read and accepted; verdict words spelled in
  full everywhere (no spaced variants anywhere in the report); no
  machine-local paths in report or harness; no tier motion (disclaimed in
  both opening paragraphs).
  (2) Fresh reruns: `python3 harness/L573/main.py --repo-root . --out-dir
  <audit scratch>` exits 0 in 3.9 s with ALL INDEPENDENT L573 LEGS PASS —
  the forward-log leg is a real exhaustive `range(ORDER)` sweep into a
  17.2M-slot array (read in source), all 337,650 substitutions pass, the
  OWN-route class table hashes to the pinned
  `ef716079…3cef`/337651 rows (two-route byte agreement), minimum first
  admissible exception (154, 5846, 11) with the eight smallest all >= 154,
  floor(T) and all 25 base floors with minimum cent-edge margin ~0.0195,
  tail threshold false@144/true@145, witness (2,2,16) class 13018640 /
  residue 6995964 / tail > 1472594141654944482236956672/43046721, docket
  reconciliation 2999134612042387894158. `--controls` prints 11 CONTROL
  FLIPPED lines spanning legs A–F (including the (5846,11,154) cap
  witness, the integral (2,2) failing-side word, and the invalid-digest
  rejection) and ends ALL PLANTED CONTROLS FLIPPED — no decorative leg.
  `--author-evidence` reruns the frozen author program: exit 0, ALL
  CHECKS PASS, regenerated table digest/rows/header match the pin.
  (3) The verdict-bearing attack re-ran fresh: REFUTATION EXHIBITED with
  the exact byte facts; the accurate-sentence control prints CONTROL
  FLIPPED. Confirmed from this seat's own PLAN-time extraction of the
  frozen bytes, independent of the harness: `_proof.md` §3 carries the
  exhaustive-log-table parenthetical verbatim, and `evidence/main.py`
  certifies primitivity via `pow(z, ORDER//q, p) != 1` checks and solves
  every target with `bsgs_solve` — the described route does not exist in
  the committed program.
  (4) Classification is canon-consistent: the checklist's
  "reproducibility notes are claims" rule makes harness-coverage
  statements refutable exactly like mathematical statements, matching row
  1's precedent (filed refuted-as-stated on a false artifact sentence,
  audit SURVIVED); the report states the exact scope (method description
  only; the mathematics survived) in its opening paragraph. The strict
  (e) dual reading is contract-faithful: this seat re-ran
  `git show main.collatz.g0:math/lemmas.md` (commit `60088d04…`, SHA
  `54497dcb…`) and confirmed L2 tier 2, L119/L183/L229/L370 tier 1, L575
  tier 0, zero `standing: stale` — both (e) readings fail as the report
  says, with adjudication left to the commissioner. No tracked-file label
  correction was needed (verdict not REFUTED; the only tracked change is
  the report itself plus node memory).

- **Fingerprint for the 40.2 entry (audited-state token), recorded after
  all its writes:** `f0338be2aa2012600c969b23324cb4fe13ca1a93`, produced
  by exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3`
  (so the hashed surface is the tracked project diff — the report's L573
  extension — plus the untracked `harness/` files, memory and the node
  tree, including the gitignored `harness/L573/__pycache__/`, excluded).

- **EXECUTE candidate presented for attached AUDIT — L574:**
  `refuted-as-stated`. The repaired Theorem G, the exact (G2) threshold
  139, the infinite-tail expm1 enclosure, and the complete depth-2
  9654/741/0 census all survived; the row fell on the frozen
  `_refutation.md` counterexample passage's parenthetical "the exact
  rational value is below 2^30" attached to the displayed q-power bound
  2^74(q^28 + 2q^400) + 1/2, whose exact floor is 221648310657874607
  (between 2^57 and 2^58); the frozen `_proof.md` "both signs" description
  of the 2,014,585-word control is also false (the program skips the 953
  nonpositive-Delta words of the 2,015,538-word cube). Part (e) fails
  under both the current-ledger and strict batch readings (L575 tier 0
  live; batch-internal L575 filed refuted-as-stated in row 1). Central
  rerun: `python3 harness/L574/statement_surface_attack.py --repo-root .`.
  This is the product under audit, not the attached AUDIT verdict.

- **Claude Fable 5 (claude-fable-5), attached AUDIT.** 2026-07-30T08:40:39Z.
  Label `40.3`. Central product: the L574 section of `report/report.md`
  (opening verdict paragraph + parts (a)–(e), pre-adjudication verdict
  `refuted-as-stated`) with `harness/L574/` and the report header's L574
  path/isolation extensions. Verdict: **SURVIVED** — not refuted by this
  pass, never "verified". Reasons, each from output produced fresh in this
  seat under `tmp/audit/40_3/`:
  (1) Contract clause-by-clause against `wiki/nodes/verify.md`: the
  L574 (a)–(e) headings all present (grep count 5); exactly 16 checklist
  bullets matching the 8 canonical modes + 8 named patterns enumerated
  from the wiki page; verdict words spelled in full; the (e) dual reading
  filed with the live-parent read re-run by this seat
  (`git show main.collatz.g0:math/lemmas.md` — commit `60088d04…`, SHA-256
  `54497dcb…`, L2 tier 2, L119/L183/L229/L369/L370 tier 1, L575 tier 0,
  zero `standing: stale` — every cell of the report's table matches); the
  40.3 independence subsection carries the isolation facts as command
  output with per-file extraction digests; rows 1–2 untouched (the diff's
  single deleted line is the header's preserved-code list rewritten to
  append the L574 files).
  (2) The verdict-bearing attack re-ran fresh: REFUTATION EXHIBITED with
  floor 221648310657874607 and the 2^57..2^58 bracket; the one-token
  2^30→2^58 control prints CONTROL FLIPPED. This seat re-verified the
  byte-fact independently of the harness (`git show` of the pinned
  `_refutation.md`) and recomputed every candidate antecedent with its own
  Fraction arithmetic: the displayed quantity (2^57.6), the margin
  (2^55.9), the first term (2^57.6), and x−F at the witness are all NOT
  below 2^30; the only truth-making reading (the neglected q^400 term plus
  1/2, ≈ 0.5) is implausible as intent because the docket's misrendered
  3^{-28} expression evaluates to 825704301 — just under 2^30 — the
  forensic source of the false figure, which the report itself exhibits.
  Corroboration found by this audit and not needed by the report: the same
  passage's chain link "2^74 q^28 < 2^{102−44} / 2^{14}" (= 2^44) is also
  false by ~2^13.6 — the "exactly checkable" chain fails on its own bytes.
  (3) The independent harness re-ran fresh from this seat: the real run
  exits 0 with ALL CHECKS PASS (floor(T), 25 base floors with the 0.0195
  tightest margin at t=20, threshold 139 binding at 138/139, staircases
  150/302 and 163/313, census 9654/741/0 with worst pair (5,119) and
  witness (28,400), row-for-row match against the regenerated author table
  `3af2b455…`, expm1 shortfall bracketed strictly inside (2^522, 2^523),
  small-cell 2015538/2014585/953 with 1003 fires and 0 false kills,
  saturation, twins); the controls run prints exactly ten CONTROL FLIPPED
  rows and ALL PLANTED CONTROLS FLIPPED — no decorative leg (the attack
  script itself fails loudly if the needle sentence is absent and its
  control must remove the attack). The E-105 vs E-155 width discrepancy
  this audit chased resolves cleanly: E-105 is the 170-digit outer
  bracket printed by the real run, E-155 the 220-digit crosscheck
  interval in `author_own_interval_crosscheck.txt`; identical mantissae
  are structural (same directed-ulp budget at shifted precision).
  (4) Classification is canon-consistent: `verify.md`'s demotion-on-sight
  rule reads "wherever found", covering the claim package's refutation
  page, and rows 1–2 set the precedent (artifact sentences refutable as
  claims; both audits SURVIVED). The report states the exact scope in its
  opening paragraph (mathematics survived; the needed < 2^58 bound
  survived; the false sentences are the refuting surfaces) and asserts no
  tier motion. The author-subcheck vacuity finding (zero
  certificate-eligible integral inputs in the small-cell control) is filed
  as a finding under the decoration mode, exactly where the contract puts
  it. No tracked-file label correction was needed (verdict not REFUTED;
  the only tracked change is the report itself plus node memory).

- **Fingerprint for the 40.3 entry (audited-state token), recorded after
  all its writes:** `e3bd35ab45db57f94216a3369dcb26db6747b646`, produced
  by exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3`
  (so the hashed surface is the tracked project diff — the report's L574
  extension — plus the untracked `harness/` files and the 40.3 plan's
  absence from the hash via the node-tree exclusion; memory and the node
  tree excluded).

- **Claude Fable 5 (claude-fable-5), attached AUDIT.** 2026-07-30T09:36:35Z.
  Label `40.4`. Central product: the L618 section of `report/report.md`
  (opening verdict paragraph + parts (a)–(e), pre-adjudication verdict
  `refuted-as-stated`) with `harness/L618/` (main.py + README) and the
  report header's L618 path/isolation extensions. Verdict: **SURVIVED** —
  not refuted by this pass, never "verified". Reasons, each from output
  produced fresh in this seat under `tmp/audit/40_4/`:
  (1) Contract clause-by-clause against `wiki/nodes/verify.md`: all five
  L618 (a)–(e) headings present (grep count 5); exactly 16 checklist
  bullets covering the 8 canonical modes + 8 named patterns, with the two
  pointed-elsewhere disciplines filed as a trailing note, not (b) items;
  verdict words spelled in full; the header block carries the seven L618
  frozen paths and the harness in the preserved-code list; the
  independence section's "L618-pass continuation isolation" subsection
  carries the four isolation facts with per-file extraction digests;
  rows 1–3 untouched (the diff's single deleted line is the
  preserved-code list rewritten to append `harness/L618/main.py`). No
  machine-local paths in the report or harness; no corpus-surface edits
  (`git status`: only `report/report.md` tracked-modified plus node
  memory; `harness/L618/` untracked).
  (2) The verdict's load-bearing exhibits re-verified independently of
  the harness, each by this seat's own commands: the live parent ledger
  (`git show main.collatz.g0:math/lemmas.md`, commit `60088d04…`,
  SHA-256 `54497dcb…`, zero `standing: stale`) reads L337 proved|0,
  L372 proved|1, L375 proved|2, L576 open, L618 proved|0 — every cell of
  the report's (e) table matches; the frozen bytes carry
  `_proof.md`'s "Imports: L337(N1) (tier 0) — … L337(N2) (tier 0
  claim…)" and `_index.md`'s `depends_on: [L337, L375]` with L372
  absent while statement clause (iii) consumes L372(iii)'s
  through-j=16 uniqueness; `wiki/anatomy.md` (frozen) binds
  `depends_on` to "substantive consumption, neither more nor less", so
  the metadata finding is law-backed. The verdict classification is
  contract-conformant: the seed's refutation charge names "an unproved
  load-bearing step" as refutation success, and part (e)'s text reads
  "a tier-0 load-bearing citation fails the claim's audit outright";
  L337(N2) is unambiguously consumed (the determinant's base case), is
  outside the pooled batch, and carried no seed-named in-flight
  mitigation, so outright (e) failure — not a dual reading — is the
  contract's own instruction, and of the two verdict words only
  refuted-as-stated fits a succeeded refutation. The report states the
  scope honestly (no counterexample; every mathematical clause
  survived; no tier motion asserted).
  (3) The harness re-ran fresh from this seat at the stated commands:
  the real run exits 0 with ALL INDEPENDENT L618 LEGS PASS (CF digits
  through a_14 = 55 by multiplicative Euclidean descent;
  (p14, q14) = (16785921, 10590737); 91-pair determinant, matching,
  elimination, and gcd sweeps; 91 full coefficient-one expansions with
  max 111457 terms at (0,13); sole nontrivial gcd (4,11,23); W2S levels
  [2,6,12,13]; j=14 bit counts 16609676/16785897; author evidence
  ALL 16 CHECKS PASSED with regenerated `report.json` byte-identical at
  `d921fb8a…`); the controls run prints exactly ten CONTROL FLIPPED
  rows and ALL PLANTED CONTROLS FLIPPED with witnesses matching the
  report's (d) text (sign and 2-power mutants fail all 91 pairs,
  universal-coprimality fails exactly at (4,11,23), monomial mutants at
  (0,13)) — no decorative leg; the surface-attack legs' failing input
  is a live ledger with L337 at tier >= 1, a genuinely reachable state.
  (4) Work-record integrity: `tmp/execute/RECORD.md` first line stamps
  `40.4`; the record's first-run harness defect (a TeX-token ledger
  parser split) is disclosed as repaired before any adopted verdict,
  and this seat's fresh runs confirm the repaired parser reads the
  generated table correctly. No tracked-file label correction was
  needed (verdict not REFUTED; the only tracked change is the report
  itself plus node memory).

- **Fingerprint for the 40.4 entry (audited-state token), recorded after
  all its writes:** `7a82db533b9fa39a6c7d8aabb71d99f5fd32d175`, produced
  by exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3`
  (so the hashed surface is the tracked project diff — the report's L618
  extension — plus the untracked `harness/` files and the 40.4 plan's
  absence from the hash via the node-tree exclusion; memory and the node
  tree excluded).

- **Claude Fable 5 (claude-fable-5), attached AUDIT.** 2026-07-30T10:58:21Z.
  Iteration `40.7`. Central product: the completion-of-record pass over
  the settled 4/4 docket — `tmp/execute/RECORD.md` (first line `40.7`),
  the fresh read-only readouts under
  `tmp/execute/artifacts/completion_40_7/`, the adopted 40.6 smoke, and
  the committed-but-previously-unaudited 40.6 independence extension in
  `report/report.md`. Verdict: **SURVIVED** (not refuted by this pass;
  no tier asserted). Grounds, each from THIS seat's own fresh command
  output under `tmp/audit/40_7/`:
  (1) The two plan-authorized read-only dispatchers re-ran fresh here:
  `structural_sweep.py --root .` printed all six checks PASS over 12
  tracked report/harness files with zero machine-local-path hits and the
  terminal line `STRUCTURAL SWEEP PASS`;
  `read_harness_smoke.py --artifact-dir …/completion` printed 13
  summaries, every `exit_statuses=['0']`, `zero=13`, `nonzero=0`,
  all three master predicates True, terminal
  `HARNESS SMOKE READOUT PASS`; the preserved master summary carries
  `ALL STATED HARNESS COMMANDS PASS` (grep count 1).
  (2) Byte-identity, read fresh at this seat:
  `git diff --stat a5d9c478..HEAD -- report harness` printed EMPTY, and
  `git diff --stat f205b0d6..HEAD -- report harness` printed only
  `report/report.md | 55 +` — so the smoke adopted from 40.6 executed
  against bytes identical to HEAD, and no verdict text moved.
  (3) Provenance honesty: the record states plainly that the 13-command
  smoke was last EXECUTED at 40.6 and is adopted at 40.7 solely on the
  byte-identity above — adoption with provenance, no fresh-run claim; no
  `harness/**` or `run_harness_smoke.py` command ran this iteration
  (fence held; the 40.5/40.6 seat deaths were both mid-smoke-rerun, and
  the 40.7 plan bounds this seat to disk-grounded checks).
  (4) Fidelity spot-read of the 40.6 extension
  (`git diff f205b0d6..a5d9c478 -- report/report.md`) against
  `memory/isolation.md` §40.5–40.6: both literal hashes
  (`cc80536b…`, `f205b0d6…`), the one-way direction check (parent tip
  `2ee77c2b` contains `f205b0d6`; empty report/harness name-status),
  the priority-8 radio id `82E0ED65`, and the
  verdicts-predate-the-move statement are all present and match the
  ledger; no machine-local paths; no tier motion language.
  (5) The archived predecessor record's first line reads `40.6`
  (`tmp/execute/prev/20260730T105145Z/RECORD.md`); the record's
  delivered-versus-open close names all four rows refuted-as-stated at
  pre-adjudication standing with nothing open.
  Scope: this entry CLOSES the 40.4-declared settled-text audit gate
  (same report bytes; the only later change is the independence extension
  spot-read above) and covers that extension. The per-claim report
  audits stand at their own 40.1–40.4 SURVIVED entries with their fresh
  load-bearing re-runs; no claim row changed this iteration, so none was
  re-litigated. COMMIT may proceed to the completion sequence.

- **Fingerprint for the 40.7 entry (audited-state token), recorded after
  all its writes:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the
  empty-input hash, correct here because the whole claim-bearing surface
  (report and harness) is already committed and no untracked project file
  exists outside the excluded node tree. Produced by exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)$NODE_DIR/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)$NODE_DIR/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR` set to this node's tree (repo-relative:
  `.fractal/main.collatz.g0.verify_corner_pool3`), so the hashed surface
  excludes node memory and the node tree per the AUDIT profile.
