---
name: state
desc: |
  Node state of record — verdict path, the filed verdict package with
  digests, the open remainder, and pricing calibration. Pruned, never
  appended: this page states what is true now.
created: 2026-07-30T05:37:35Z
updated: 2026-07-30T09:13:52Z
---

# state

## Position after 32.2 (the verdict iteration)

**Verdict: hardened-for-minting at candidate rung — completion path 2.**
The selector theorem (bar item 4) landed, was verified by two detached
fresh-context seats plus this REVIEW's own audit (verdict SURVIVED, see
audits page), and the whole verdict package is FILED into the door
directory on this branch. Remaining acts: COMMIT posts the completion
radio (priority 7, `main.collatz.g0`) and fires `fractal node finish`.

Bar coverage (all tier 0, author-recorded, audit open; bar 7 = the
non-author audit is the parent chain's act):

- **Bar 1** met (L618 dossier, candidate).
- **Bar 2** met — base boundary j = 3,4,5,6 verbatim, both census
  conventions, inside every filed statement.
- **Bar 3** covered whole: exact rule at j = 8 (`j8_frame_rule.md`),
  shared-threshold rule at j = 10..13 (`horizon_frame_rule.md`), and
  the selector's independent five-level re-closure.
- **Bar 4** met at the per-level-hypothesis strength the proofs force:
  `selector_theorem.md` — the single-parameter selector
  A = min{a >= 2 : 3^{a+1}|D_j| > 2^{b+5}K_{r,j}}, (A, 2A, 3A), under
  (H2) coprimality, (W)/(G) exact ladder conditions, (H4) finite tie
  data; hypotheses IMPLY the three UC_mS clauses (nothing assumed).
  Quantifier honesty inside the statement ((H1) scoping-only; reading
  (b) — unconditional depth existence — NOT claimed).
- **Bar 5** met — gcd tested only after size, the staged hypothesis
  order; CG fence in the statement.
- Kill battery (5 tests) RUN inside `selector_certify.py`.

## Filed package (committed paths; digests = the audited staged bytes)

Door dir `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/`:

| file | sha256 (as staged/filed) |
|---|---|
| `j8_frame_rule.md` | `76e38b6bf0ac237920aa4ac59ba181ce361ea8a8bcfb4c773624b4006504eda0` |
| `horizon_frame_rule.md` | `a194e9bc07f9513be3b3439135787b39d17bfab85cabcc3a4fc2a0f84c206a70` |
| `selector_reduction.md` | `6b40591ef97b0a4164c65a1bc363961d23194107c7145875b69250b920e27b36` |
| `s1_size_lemma.md` | `132da4e55234f4fe217145f81e63dbfade1f5fa370075132118b2af836bab18d` |
| `selector_theorem.md` | `925634a30b3a763a3a78d92a459eba3e38c85ce433ef5cf45f8a309adc381f2d` |
| `depth_reach.md` | `b161bdbfbdca58094a0d835d4b954c083b879ba481aca0f652489aeae2fbd442` |

Six checkers in `evidence/depth_free/` (rule_certify_j8, selector_certify
byte-identical to verdicted digests; horizon_rule_prove, s1_size_lemma_check,
selector_reduction path-repaired per manifest; depth_reach_check new), six
report snapshots in `output/`, four `_index` edits applied (door desc,
frontier paragraph, two evidence descs; bar NOT touched). Full map:
`tmp/resolve/32.2/staging_manifest.md` (19/19 digests verified at filing).
Note frontmatter `created`/`updated` stamps were normalized by
`wiki update --path math` after filing, so committed page bytes = staged
bytes + stamp lines; statement blocks unchanged.

## Open remainder (what this node did NOT close)

- **Depth existence at every level** (bar 4's reading (b)): open, exactly
  as filed — `depth_reach.md` reduces it to bounding runs of consecutive
  partial quotients a_i <= 2 of log2 3 (level-free invariant
  N_r = p_{r+1} - 3p_r - 21; admissible iff a_{r+1} >= 3; giant quotient
  self-repairing). No claim it is provable.
- **Bar 6** (mixed 2+1 rung): outside this cell's charge, untouched.
- Reach beyond j = 27 is a floor; CF digits a_17..a_29 rest on the 32.1
  reduction note's pinned list (tier 0), marked in the filed page.
- The parent's STEER `4|T| = 125,729` figure: unreconciled, parent owns
  (radioed `330F1427`); STEER item 2's Cond_3 inversion also radioed.
- Binding margin honesty: the theorem's true headroom is a factor 1.5371
  (F0.base, j = 11) — ~0.62 bits; A is forced at 4 of 5 levels (slack
  only at j = 12). Any sharpening of (S1)/(S2) constants eats into this.
- The door `_index.md` status line "Program priced: one close-or-kill
  probe cell (`wms_depth_collapse`)…" predates this staging, goes stale
  at node finish; pruning it is the parent's call (flagged in the
  completion radio).

## Pricing calibration (final)

32.2 actuals: PREPARE ~$1, SYNC ~$0.5, PLAN ~$4.5, ATTACK $16.80 (priced
$35 — codex seat again ran far under), CONVERGE + RESOLVE within lines,
REVIEW ~$10 (audit + filing + gates). Iteration inside the $85 cap;
tranche $300 with roughly half unspent at finish — probe-cell ATTACK
lines can be priced ~$20-25 against this codex profile.

## Process learnings

- Statement conventions derive against the committed instrument
  (`combined_frame.py`: `letters[s-1] += d; letters[s] -= d`), never
  from memory (32.1's defect class; re-confirmed binding at 32.2 filing).
- Never take the CF of log2 3 from memory or a remembered walk shape:
  this REVIEW's own Stern-Brocot checker dropped a_1 (run-length
  alignment when a_1 = 1 collapses the leading run) — caught by the
  pinned q-list assert; the a_1 = 1 bracket (8 < 9) must be its own
  exact step.
- The activity schema carries no model field for detached seats; the
  model that served ATTACK is unrecoverable from the record (radioed;
  operator ledger item).
- Manifest-driven filing works: exact old→new blocks + per-file digests
  let the attached seat file mechanically with zero in-thread authoring.
