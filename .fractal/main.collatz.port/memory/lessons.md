---
name: lessons
desc: |
  Durable method calibration for this node: the deep-regime pre-test,
  the out-of-sample trap on structurally correlated rungs, and the
  local gate conventions that bit once.
tags: []
sources: []
created: 2026-07-30T21:23:55Z
updated: 2026-07-30T21:23:55Z
---

# lessons

- **A set-identity sentence must name its quantification.** The 61.8
  staged clause-7 sentence "{closers a height-l word can read} = {v-bad
  states...}" was true under the battery's catalog semantics and FALSE
  under the natural realizability reading (89/1392 and 112/1804 gap
  bases at the audit rungs, exhaustive). A hostile reader will take the
  strongest reading; the filing pen sharpens the quantifier ("readable
  catalog — an upper bound on every individual word's read set, never a
  per-word realization statement") before the sentence ships.
- **A value quoted for a restricted window must be computed over that
  window.** The 61.8 draft quoted odd-restricted-min "2201" for the
  window [v,l] while 2201 is the [0,l] value (correct: 2605). The
  conclusion survived (both ≥ threshold) but the number was wrong; when
  a sentence states a restriction, recompute the quoted value under
  exactly that restriction at the pen.
- **Deep-regime pre-test before statement selection.** On the transport
  spine, the fragile regime of any windowed-minimum statement is
  2^v >~ P_k, and it is decidable at every rung through (149,94) by a
  finite anchor-membership certificate — no coset enumeration, no
  discrete log, seconds of compute. Any candidate statement gets this
  test BEFORE selection. (The S2 selection ran two rungs exhaustively
  and still missed the failure.)
- **Out-of-sample means varying the controlling invariant.** The two
  enumerated rungs (19,12) and (27,17) share unit-quotient index 4, which
  is exactly the invariant that decides whether small chain heads at the
  critical threshold are anchors. "Two-rung-checked" was not
  out-of-sample; identify the controlling invariant and vary IT.
- **Poisson benchmarks with slack-1 cells prove nothing.** Deepest cells
  of an enumerated table can be structurally forced (anchor-locality is
  built into the lattice definition: unit q*3^gamma values are Zone I by
  construction), so apparent tightness there carries no evidential
  weight.
- **Display gate:** never file a truncated decimal (`a/b = 1.57107` is a
  ROUND-DOWN offender). Use the exact rational alone, or bracket it by
  exact rationals verified by cross-multiplication.
- **Hand-prose counts drift.** The L568 leads/_index body carries a
  hand-maintained lead count that upstream merges had already let drift;
  when filing onto a shared ladder, recount and correct in the same pass.
- **Evidence stays stdlib-only.** Scratch venvs (`tmp/keyhole-venv`)
  never become filed dependencies; filed probes run on bare python3.
- **A kernel landing forces a disclosure edit on the owner's card.**
  `tools reflint` gates the manifest row's kernel `depends` against the
  claim page's `depends_on` — "wiki view and kernel view are different
  columns" is true of content but false at the gate: landing
  `Collatz.L<id>.claim` whose manifest depends on L529 REQUIRES L529 in
  the card's `depends_on` in the same commit. Budget the owner radio for
  it; it is mechanical and gate-mandated, not a prose edit.
- **Kernel scratch builds are cheap on this host.** APFS-clone a sibling
  checkout's built `.lake` (`cp -Rc`) after byte-checking
  `lake-manifest.json` + `lean-toolchain`; a full corpus build + audit
  then completes in minutes. Never copy a scratch `Manifest.json` into
  the tree — always `lake exe audit --emit` fresh where you gate.
- **Lead-rung evidence follows the claim shape.** A lead's runnable
  corroboration lands as `evidence/main.py` + `evidence/_index.md` under
  the lead directory (zone_ii_statement and barrier_unification are the
  precedents); `wiki update` generates the link rows — never hand-add
  them.
- **A verdict printed but not bound to the exit is invisible to every
  green run.** The zone_ii C4/C5 refutation: two probes computed their
  verdicts (`CERTIFICATE VALID: False` printable) while `main.py` read
  only their exit codes — so the harness said ALL PROBES PASS over a
  falsified certificate. The two defective probes were exactly the two
  without mutation coverage: every filed probe gets a planted mutation
  that must flip the harness exit, no exceptions — printed PASS rows are
  not the check inventory.
- **Never commit evidence outputs, even staged ones.** A staging pass can
  carry `output/`/`mutation_results.json` beside the drivers; strip them
  at the filing pen (the hygiene state commits no outputs; in-place runs
  regenerate them untracked).

- **Spine-coverage sentences: enumerate from the corpus list, never
  retype it.** The same defect class fired twice in one iteration
  window: the steward's C7 refuted the rigidity driver's "whole pinned
  transport spine" claim (five rungs omitted), and the 61.5 attack's
  fresh driver omitted (27,17),(46,29) from a hand-typed PINNED_SPINE
  while its prose claimed "each pinned transport height" (C-1). Any
  driver claiming spine coverage imports or byte-matches the spine list
  carried by `keyhole_ladder_rigidity`'s evidence and prints one row
  per covered cell; the prose coverage sentence is written FROM the
  printed rows.
- **A conjunct comparing a value to itself checks nothing.** The 61.5
  attack's witness row computed `witness_readings` from a value already
  constrained equal to the base in the same conjunction — a tautology
  advertising an independent check it never performed (and a hard-coded
  `predicate_split` literal beside it). Kin to the exit-binding lesson:
  every advertised comparison must draw its two sides from independent
  computations (e.g. rational readings computed from the fraction vs
  seed readings from the residue), and planted mutations must cover the
  repaired sites specifically.

## Merge intake can red gates PREPARE does not run

The fleet display gate (`tools display-gate`, part of the standard
battery) is not in PREPARE's named post-merge gate list, so a merge can
land committed ROUND-UP displays that red the battery only when REVIEW
runs `test.sh` (61.4: two rounded-up decimals on a g2p route). The
offending class is exactly ROUND-UP (`=` is never permitted on a
round-up; an ellipsis cannot repair it) — EXACT and ROUND-DOWN rows in
the sweep listing are informational. Repair is mechanical (truncate the
displayed digits; the exact fraction is the content and never moves) and
REVIEW is the label-correction seat; radio the owning front after.
Corollary: committed outputs under `evidence/out/` (not `output/`)
escape the fleet gitignore fence and churn on every battery run —
restore HEAD bytes (`git show HEAD:<file> >`) rather than committing
timing noise, and route the fence gap to the root. Second variant
(61.8, fired twice in one seat): UNTRACKED outputs written BESIDE
drivers (`mutation_results.json`, `main.out`) get link rows added by
the battery's own `wiki update` sweep — after stripping the file, the
evidence `_index.md` carries a dangling wikilink; strip the output AND
restore the index's HEAD bytes, then re-lint.

- **Witness pins catch what aggregate counts cannot.** RESOLVE's first
  `all_visits_recount.py` computed the base with negation before the
  `2^A` reduction — shifting every base by one carry class — and the
  aggregate checks (100, 92) still passed by coincidence on the shifted
  sample; the witness pins (a named member, the twin bases, the 83)
  caught it immediately. Never ship a probe on aggregates alone: every
  probe pins at least one fully-resolved witness row.
- **A planted mutation is measured before it is adopted.** Two
  first-round mutations SURVIVED (a loosened dip band no family cell
  occupies; an `h = A` carry blocked by the size clause regardless of
  the tape) — a surviving mutation advertises coverage the battery does
  not have. Measure what the mutation flips (count the cells it moves)
  before trusting it as a control; replace dead mutations, never ship
  them.
- **Shell digest loops are a vacuous-success trap.** A zsh loop
  comparing unquoted `$var` digests word-split to empty-vs-empty and
  passed on nothing (RESOLVE caught its own instance). Byte-identity
  checks are done in Python (hashlib over explicit paths, printed
  table), never in an unquoted shell loop.
- **Run the page's How-to-verify VERBATIM, bare python3, at the filing
  pen.** The 61.6 staged mutation harnesses parsed `--python` with
  `type=Path` and later `.resolve()`d it — a bare `python3` became a
  cwd-relative path and the page's own How-to-verify did not run,
  invisibly, because every prior seat had passed an absolute venv
  interpreter. Interpreter args resolve through `shutil.which` first;
  and the filing gate is the page's commands exactly as written, not
  the seats' historical invocations.
- **The canonical `evidence/main.py` must run BARE.** The fleet
  battery's evidence-leg sweep invokes every lead's `main.py` with no
  arguments; a filed driver with a required `--root` reds the battery
  (61.6, caught on the same filing). Required args get lazy defaults
  derived from `__file__` (walk up to `math/lemmas.md`) — lazy, not
  parser-time, because mutation harnesses run relocated copies in /tmp
  with explicit `--root`, where an eager default would walk and crash.
  The battery re-run after filing is part of the gate, not optional.
- **Scratch homes come from the deployed step, never the plan.** The
  61.6 plan named `tmp/attack61.6/` while the deployed ATTACK step pins
  `tmp/attack/`; ATTACK correctly resolved toward containment. Plans
  name the deployed step's scratch home (`tmp/attack/`, `tmp/converge/`,
  `tmp/resolve/`) and version inside it via `prev/` archiving.

- **A bare backticked-path continuation line masks to blank at the
  linter.** The wiki lint's wrapped-marker rule masks code spans and
  resets its open-list state on (masked-)blank lines: a multi-line
  bullet whose continuation line is ONLY a backticked path makes the
  NEXT bullet read as a phantom list item ("Wrapped list marker").
  Keep a word or punctuation outside the backticks on every
  continuation line (`...` and / `...`,).
- **Unary minus binds tighter than % in Python — audit-check class.**
  `-(D*rho) % L` computes `[-D·rho]_L`, not `[-x]_D` for
  `x = [D·rho]_L`; compose modular reductions in two explicit steps.
  Fired in this seat's own first-pass audit check (the staged product
  was right; the check was wrong) — when an audit check fails, decide
  check-bug vs product-bug BEFORE touching the product.
- **`fractal node init` seeds a GENERIC step profile — re-seed stewards
  before start.** The 137.2 verify_supply init landed 5 unpinned generic
  steps (03-REVIEW instead of 03-AUDIT). Steward spawns always deploy
  steps from the `wiki/nodes/steward/` canon fences (extract the fenced
  block, fill the slot lines, byte-diff the rest) before `node start`;
  a frontmatter glance is not the check — the generic seed has no pins
  at all.

- **`git check-ignore` consults the index — use `--no-index` for rule
  coverage.** A path holding tracked files reports "not ignored" even
  when a rule matches it; the naive sweep answers "does this hold
  committed content", not "do the rules cover this" (they disagree on
  112 of 130 output dirs fleet-wide; hunter 04C87BC6). Rule-coverage
  questions always pass `--no-index`.
- **Evidence output homes: `output/` (or probe-subdir `output/`) only.**
  `final_output`/`independent_output`/`mutation_output`-style names are
  illegal homes (anatomy.md:251-256) AND escape the fleet ignore rule —
  the two-stage trap: the driver writes the residue, the next
  `wiki update --path math` ADOPTS it (frontmatter + minted _index.md
  inside tracked paths), the next commit sweeps both in. Defuse by
  deleting residue BEFORE lint/update, never by updating on top of it;
  fix driver defaults to `with_name("output") / "<probe>"`. Three
  instances fixed at this pen (137.3): mandatory_visit's final_output,
  bare_spine's independent_output + mutation_output.
- **A secondary driver with `--output-dir required=True` breaks a
  bare-dispatcher leg.** Card dispatchers that invoke source-lead
  drivers pass an explicit dir under the lead's gitignored
  `evidence/output/` (L694's spine_existence leg); only the canonical
  `main.py` is guaranteed bare-runnable.

- **A battery green on profiles inside the coincidence locus proves
  nothing about the constants.** The EP card's profile constants were
  false for `m >= 1` yet its 15-check battery passed: the two checked
  profiles sat exactly where the wrong and right forms coincide
  (`m = 0`, where `2^{N_m} = 1`; `d = 1`, where the dropped d-factors
  cancel). When a statement carries explicit constants, the battery
  must include a cell where every parameter the constants depend on is
  simultaneously nontrivial — identify the coincidence locus of
  wrong-vs-right and test OFF it (kin to "out-of-sample means varying
  the controlling invariant").
- **Preservation claims are checked against the tree at the filing pen,
  and receipts obey no-other-worlds INSIDE asset files.** The WTM
  package listed nine verification artifacts of which eight were never
  committed (including a "preserved failure" its own findings leaned
  on), and its digest receipt named a retired scout's tmp path. An
  artifact list ships only after `ls` confirms every row; a digest
  receipt names a corpus path (library shelf holding); and the evidence
  entry must hash the real bytes — a regex over the receipt text
  validates nothing about preservation.
- **A definitional dispute between chain seats is settled by the
  convention-source row, read at the adjudicating pen.** The EP
  clause-1 attack/converge split turned entirely on H2_V's "cofinally"
  (L647's row, the card's own cited convention source); the attack's
  every-junction reading produced a repair that would have written a
  false sentence into the corpus. When two seats disagree on a
  definition, the grading pen reads the governing row text itself and
  rules explicitly on the record — never averages, never inherits the
  louder verdict.
