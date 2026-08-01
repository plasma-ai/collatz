---
name: operations
desc: |
  Operational findings of the root's scout: fan-out mechanics, pin
  evidence, step-fence calibration — the process facts the next
  iteration's PLAN and SURVEY must know that are not lead content.
created: 2026-07-29T17:31:00Z
updated: 2026-07-29T17:31:00Z
---

# operations

## Pin defect: workflow fan-out serves claude-fable-5 under an 'opus' pin (6.4)

At 6.4 SURVEY (workflow run wf_8ce3db74-d76, launched 16:42Z, width 5), every
agent() call pinned model:'opus', effort:'max' exactly per the workflow
skill's call form — the run's agent meta.json rows record the request
("model":"opus") — but every recorded assistant row in all five transcripts
names claude-fable-5 as the serving model. The launch was correctly formed;
the resolution is environmental (platform-side model routing), so a redo
reproduces it: this is not an agent failure and a targeted redo is pointless.
Disposition taken: reports KEPT (all five deep and on-angle; fable-5 is the
tier above opus, so the defect is letter-not-spirit — no silent downgrade),
the defect carried on the weave's pin note and angle manifest
(tmp/survey/LEADS.md), parent radioed for adjudication at SURVEY (not held
for COMMIT). REVIEW grades with this provenance on its face; leads inform,
never support, so no tier arithmetic is touched.

Calibration honesty: 6.1's grading notes say "pins verified" for its fan-out.
Either the serving model drifted between 6.1 and 6.4, or 6.1's check read the
requested pin (meta/labels) rather than the transcripts' served-model rows.
6.3's record already marked its 6.2 pin check "best-effort". From 6.4 on, the
pin check reads the transcripts' assistant rows — request evidence
(meta.json) and service evidence (message.model) recorded separately.

## Step-fence calibration for SURVEY fan-outs

6.1 (width 6, uncapped briefs): agents 23–31 min, fan-out fit in 2372s.
6.2 (width 6, uncapped): agents ran 47+ min, step timed out at 3600s, whole
iteration died ungraded. 6.4 (width 5, briefs carry "target 30 min, write by
35 min"): all five reports on disk between T+13 and T+34 min, workflow
complete at 34 min, weave landed inside the fence. The brief-carried time
budget is the fix; keep it in every future fan-out brief.

## Pin ruling (parent 6AEE2E31, 6.4)

For SURVEY fan-outs, fable-5-served under an opus pin is ACCEPTED (leads
inform, never support; tier-critical strictness does not attach). FROM 6.4
ON: pin what you intend to be served — fan-out agent() calls pin
`model: 'fable'` explicitly so request and service agree — and the pin
check reads served-model rows (transcripts' message.model), never requests.
The workflow skill's literal call form says `model: 'opus'`; the parent
ruling supersedes it for this node's fan-outs until the canon page is
revised (platform-side resolution note added to campaign canon-friction
evidence by the root).

## Cadence retune (captain ruling via parent C849BF2C, landed in config at 6.4)

Step timeout is now 2h (config.json step_timeout confirms) and sleep is
REMOVED — size iterations by worth, not the clock. PLAN implications: the
SURVEY fence risk that shaped 6.4's width-5/30-min briefs is halved in
force (a 2h envelope fits width 6–8 deep agents or an hour-sized weave);
continuous cadence means spend rate = iteration price × back-to-back rate —
the parent watches cadence × width, so a wider fan-out should trade against
frequency, not stack on it. EXPERIMENT pin checks: recorded-row signature
(duration/cost/exit) is the best-effort record when the dispatch log
carries no model field — 6.3 precedent, disclosed each time.

## 6.5 operational findings

- **Pin**: first iteration under 6AEE2E31 with request and service agreeing —
  every fan-out call pinned `model: 'fable', effort: 'max'`; all served rows
  claude-fable-5 (journal wf_664f370b-3d5, meta.json x5). The pin check reads
  served-model rows; this is now the working pattern.
- **Held-turn fan-out**: the workflow skill's orphan warning respected by
  holding the SURVEY turn open with timeout-bounded `tail -f` polls on the
  run journal (`timeout 560 tail -n +6 -f journal.jsonl | grep -m1 .`) —
  foreground `sleep` is blocked on this surface; blocking TaskOutput waits
  are banned by the skill. ~3 polls covered a 34-minute fan-out. Subagent
  burn bills live to the step's session budget: mid-flight budget drawdowns
  are the agents running, not the polls.
- **Session-budget shape**: REVIEW opened with a $40 session allowance after
  a ~$100 iteration spend upstream; the grading + 8 corpus filings + gates
  fit in ~$15. If REVIEW's allowance ever opens below ~$25 with a full weave
  to grade, grade-first and defer filings to the ledger (they are legal
  ledger-only until probed).
- **EXPERIMENT contract worked**: the plan's shortlist rule (machine-checkable
  + pass/fail + mutation control, cap 4 + standing E5) selected exactly the
  probe-green tier of the weave; all five survived with three deepening
  audits that materially changed grades (fixed-κ prose refuted, cofactor
  saturation family, band-form adversarial audit). Adversarial deepening
  audits are worth their line item — keep them in future EXPERIMENT briefs.

## 6.6 operational findings

- **EXPERIMENT scratch contract vs plan wording**: the detached seat purged
  tmp/experiment/ at step start per its live contract, overriding the 6.6
  plan's "6.5 tree stays in place" line (disclosed in SUMMARY.md). Nothing
  evidentiary lost — 6.5 evidence was already durable in the ledger and
  corpus filings. Rule for future PLANs: never write plan lines that assume
  prior-iteration tmp/experiment/ artifacts survive EXPERIMENT; archive
  expectations belong to the step that owns the scratch.
- **Probe-heavy no-fan-out iteration worked**: 11-item docket (8 core + 3
  stretch) all reached terminal verdicts in one detached 2h step; RERUN +
  AUDIT clean. Adversarial deepening again changed grades (P5's fitted
  constant killed only at the 256-bit horizon; P2's constant growth
  40→58) — keep the deepening line item.
- **Pre-staging sources at PLAN de-risks source-gated probes**: fetching
  the two PDFs at PLAN time (arXiv direct; AMS was Cloudflare-walled —
  fall back to arXiv successors) let the detached seat run source reads
  offline. Keep the pattern.

## 24.1 operational findings (SURVEY)

- **Width-6 fable fan-out costs ~$70–75 billed to the SURVEY session, not
  the priced $56**: one platform-side interruption (`[Request interrupted
  by user]` injected into agent 01's transcript ~34 min in — not an agent
  error) triggered the workflow runtime's auto-retry, and the retry ran 63
  min before the salvage kill — double-billing that angle. Next PLAN prices
  the fan-out line with a one-retry contingency (~+$10) or holds width 5.
- **Salvage law exercised**: at the session-budget salvage point the
  straggler was TaskStop'd and the weave landed with 5/6 reports; the
  failed angle is marked FAILED in the manifest, its computational core
  routed to EXPERIMENT (E1/E2), its statement-level ground left open for
  the next PLAN. A complete LEADS.md beat the sixth report.
- **Poll mechanics on this surface**: a plain Bash poll gets backgrounded
  at 120s — pass the explicit `timeout` parameter (up to 600000 ms) to hold
  the seat with foreground polls. `sleep` inside `sh -c` under `timeout`
  works; the 6.5 `tail -f` pattern also fine. Mid-flight session drawdown
  is the agents billing live (expected; ~$0.6–0.7/min at width 6).
- **Pre-staged fetch was a trap once**: my PLAN-time arXiv fetch of
  2603.11066 returned a 20-pp object; the TRUE 233-pp v6 was already
  staged in the corpus library — check `math/library/` BEFORE fetching,
  and treat page-count mismatches as version questions, not record errors.

## 24.2 operational findings (SURVEY)

- **Width-5 fable fan-out, clean run, well under price**: wf_c09c9b2c-43a,
  launched 02:23:02Z, complete 02:46:39Z (23.6 min), 5/5 agents, 0 errors,
  0 retries, ~771K subagent tokens. Billed to the SURVEY session: ~$41 for
  the fan-out (launch → completion), ~$5 report verification, ~$4 weave —
  step total ~$50 vs the plan's $72 nominal / $80 trigger. Next PLAN prices
  width-5 SURVEY at ~$55 nominal with the retry contingency on top (~$65
  worst case) — the 24.1 $86.81 row carried a retry double-bill and width 6;
  it is not the clean-run baseline.
- **Pin pattern confirmed again**: request meta.json `fable` x5; served
  message.model `claude-fable-5` on every assistant row, all five
  transcripts. Request and service agree under ruling 6AEE2E31.
- **Poll mechanics**: `while` loop with `sleep 30` inside one Bash call with
  explicit `timeout: 600000` held the seat cleanly (~3 polls covered the
  run); zsh emits "no matches found" noise on unmatched globs — use
  `ls | grep -c` instead of bare globs in poll loops.
- **Skill-tool name gap**: `Skill(workflow)` fails to resolve ("Unknown
  skill: workflow. Did you mean workflows?") even though the seed directory
  exists and the listing names it — followed the on-disk SKILL.md (read at
  PLAN) instead; the fan-out complied with its call form. Not a defective
  seed (directory + canonical bytes present); record for the operator.

## 24.2 operational findings (REVIEW)

- **Sharpen-before-probe earned its keep**: EXPERIMENT separated the A1
  package's three advertised deductions before probing, so P3's kill (the
  M_{3,47} cycle counterexample) did not falsely grade P1/P2 dead — book
  this as a standing EXPERIMENT brief pattern: "separate the advertised
  deductions so a bridge failure cannot kill a mechanism."
- **Corpus-overlap dedupe in the probe caught a duplicate before filing**
  (A2 vs L372/L568): a runnable grep-the-corpus check inside the probe is
  cheap and prevented a duplicate carrier directory. Keep it in EXPERIMENT
  briefs for any lead whose value claim is "missing warrant/new carrier".
- **REVIEW funded and completed at ~$17** (grading + 2 corpus filings +
  digest + lint loops) after SURVEY came in under plan — the protected-$15
  REVIEW line is calibrated about right; the lint-fix loop on new corpus
  entries (adopted pages need desc fills; .md link rows become duplicates
  after wiki update adopts artifacts) costs ~$3 — price filings at ~$4
  each including their lint loop.
- **Iteration-cap discipline**: at REVIEW close the iteration stood at
  ~$105 of the $120 cap; the 24.1 carry-debt items (iii)/(iv)/(v) were
  deliberately CARRIED rather than spent into COMMIT's protected line.
  Debt note: (iii)'s source report died with the 24.1 scratch reset —
  future PLAN rule: filing debt that depends on tmp/ scratch must be
  executed before the next SURVEY reset or re-scoped to ledger-inlined
  content (this one is re-scoped; the ledger row carries the content).

## 24.3 operational findings (SURVEY)

- **Width-5 fable fan-out, clean run, on price**: wf_6e41d297-2a3, launched
  04:44Z, complete 05:06Z (21.7 min), 5/5 agents, 0 errors, 0 retries,
  778K subagent tokens, 187 tool uses. Billed to the SURVEY session:
  ~$47 launch→completion (~$2.2/min at width 5 — hotter per-minute than
  24.2's ~$1.7 but shorter; web-fetch-heavy angles bill hotter), step
  total ~$54 including verification reads + weave. The $55 nominal /
  $65 worst-case pricing from operations §24.2 held.
- **Pin pattern held again**: request meta.json `fable` ×5; served
  message.model `claude-fable-5` on every assistant row, all five
  transcripts (ruling 6AEE2E31).
- **Agent-side scratch leak**: agent 04 wrote its probe to `/tmp/qprobe.py`
  (outside the node tmp) — harmless (additional working dir), but future
  briefs should name a scratch directory under the node tmp explicitly if
  probe artifacts are expected; noted on the weave entry so EXPERIMENT
  re-runs in-tree.
- **24.2 survey scratch archived** to `tmp/archive/survey_24_2/` before
  this launch (graded whole at 24.2 REVIEW; nothing ungraded moved).

## 24.3 operational findings (REVIEW)

- **Window-regime trap, now a standing probe-brief rule**: two independent
  24.3 probes died on the SAME regime error baked into their source
  material — the lot-5 windowed table's W = 200000 vastly exceeds
  log2 D (≤ 143 bits) at every nontrivial rung, so any statement of the
  form "min over v ≤ 2^W" or "2^W < D" is vacuous or false there. RULE:
  every future windowed-table probe pre-registers the regime check
  W < log2 D as its first assertion, and any Euclid/lattice floor keeps
  the SPARSE fiber (powers of 2 in window), never the all-multiplier
  relaxation (v = D lands in range and zeros the floor).
- **EXPERIMENT's sharpen-before-probe discipline paid again**: the
  FORMULATION_AUDIT on the phase-residual lead (six missing conventions
  named) let the crude kill land without touching the mechanism sketch —
  and the AP probe separated the exact step-basis AP (survived) from the
  advertised table-level inference (died). Keep the pattern.
- **Corpus-overlap dedupe inside the probe prevented a duplicate mint
  a second time** (collapse half already verbatim in L568
  leads/ladder_step_closure) — the 24.2 pattern confirmed as standing.
- **REVIEW budget shape**: seat opened at ~$42 after a ~$69 upstream
  iteration spend; grading + 1 in-place map sharpening + digest + gates
  fit in ~$15. The protected-$15 line remains calibrated.
- **Ledger convention note**: iteration sections in leads.md are
  chronological (PREPARE before grading notes per iteration); a grading
  section appended mid-file was moved to the tail with a python block —
  cheap and safe; keep appends at EOF.

## 24.1 standing constraints for the NEXT iteration (read at PREPARE/PLAN)

- **CUSTODY FREEZE (captain, E95D85B4)**: `tmp/experiment/06_e5_garcia_tal/`
  must not be modified, moved, or appended to until the
  main.collatz.verify_garcia_tal verdict radio — the sha256 manifest is the
  docket's ground truth. THIS CONFLICTS with EXPERIMENT's scratch contract
  (purges tmp/experiment/ at step start): the next EXPERIMENT dispatch brief
  MUST carve out that directory explicitly, and if the seat cannot honor the
  carve-out, EXPERIMENT stands down on scratch reset and works beside it.
- **Hardness-frontier redirect is in force** (captain direct order, root
  3A0A0064 reinforces; it arrived after the paid 24.1 survey): it governs
  the next survey's aim; hardness-frontier leads route through root triage;
  kill-shell sketch-map duty unchanged. Docket-relevant Garcia–Tal
  supplements (strengthenings, corrections, refutations, citing papers)
  radio p7 to ROOT, never to the sealed verifier.
- **REVIEW was defunded at 24.1** ($3.41 allowance after a $116.6 upstream
  burn; produced nothing durable — grading moved to COMMIT). Root causes:
  the fan-out retry double-bill (+$15) and EXPERIMENT's full five-probe line.
  Next PLAN: price the fan-out with the one-retry contingency, cap EXPERIMENT
  nominal at $15 when width ≥ 6, and treat REVIEW's $15 as a PROTECTED line —
  trim SURVEY width before touching it.
- **Garcia–Tal contingency touches five graded rows** (kill_w lane, corner
  weld, crash train, two-lane wedge, map deltas): the next PLAN reads the
  verdict radio FIRST — most 24.1 filing debt is verdict-gated by design.

## 24.4 operational findings

- **SURVEY hot-run pricing**: width-5 fable fan-out wf_81cff973-f2a,
  29.7 min, 5/5, 0 retries, ~1.03M subagent tokens — but billed ~$67 vs
  the $55 nominal: two web-fetch-heavy angles ran ~$2.7/min early. Rule:
  price width-5 at $60 nominal / $70 worst when >= 2 angles are
  literature-fetch angles.
- **REVIEW thin seat, grade-first exercised**: seat opened ~$17 (< the
  $25 threshold, ops 6.5). Grades completed whole (22 entries + 5 cuts),
  digest sent, ALL corpus filings deferred to 24.5 with content
  ledger-inlined. The rule worked; keep REVIEW's protected line at $20
  when a filing wave is owed.
- **EXPERIMENT self-escalation worked as designed**: the detached seat
  radioed the root at p8 with the ramp candidate proof in-iteration (no
  hops); root triaged to g1 and named the owed durable filing. The
  escalation term in the seed earned its place.
- **SCRATCH-MORTALITY WARNING for 24.5 (critical)**: the p8 evidence
  lives ONLY in git-excluded `tmp/experiment/05_tschakaloff_ramp/`
  (DERIVATION.md, AUDIT.md, probe artifacts) and EXPERIMENT purges
  scratch at dispatch. 24.5 PREPARE/PLAN must STAGE that directory (copy
  into the L527 lead filing's evidence/ tree, or archive) BEFORE any
  scratch reset. Same for `tmp/pdftext/rozier2019.txt` (angle-01 full
  text). Custody carve-out `06_e5_garcia_tal/` still in force.
- **Workflow transcript layout note**: run dir now holds
  `agent-<id>.jsonl` + `agent-<id>.meta.json` at top level (no per-agent
  subdirs); meta.json carries the requested model (no effort field) —
  the served-model pin check greps `"model":"..."` from the agent
  jsonl's assistant rows. Poll pattern that held the seat: `for` loop
  with `sleep 30` inside one Bash call, explicit timeout 600000.

## 24.5 operational findings (SURVEY, no-launch)

- **PREPARE staging misses root-level custody artifacts**: the 24.5
  PREPARE stage of `tmp/experiment/` → `tmp/archive/24_4_stage/` copied
  the five probe DIRS + rozier2019.txt but NOT the experiment-root
  custody files (PROBE_REGISTER.md, SHA256SUMS, RERUN_ALL.sh +
  rerun_all.*, SUMMARY.md, VERIFICATION.md, validators) — exactly the
  read-back manifest the minting-law audit consumes. SURVEY caught and
  repaired it pre-purge (96/96 checksums OK; staged dirs diff-identical
  to live). Rule for any future stage: a probe-evidence stage copies the
  scratch ROOT's register/checksum/rerun files alongside the probe dirs,
  then verifies `shasum -c` from the staged copy.

## 24.5 operational findings (REVIEW, filing wave)

- **Filing-wave pricing (calibration)**: the five-filing wave + gates +
  ledger ran ~$23–26 on the REVIEW seat (vs $25 nominal / $35 protected
  ceiling priced at PLAN) — the protected line held. Whole-iteration
  shape (no fan-out, EXPERIMENT stood down): well under the 6.6 $40.9
  precedent through REVIEW.
- **EXPERIMENT purge defect → hardened purge spec (binding on 24.6)**:
  the detached seat's blanket `find -mindepth 1 -delete` ignored the
  brief's carve-out and deleted the custody-frozen 06_e5_garcia_tal/;
  it then stood down per plan and recorded the defect honestly. Rule:
  every future EXPERIMENT brief specifies the purge as an explicit
  per-directory allowlist (delete ONLY named dirs), requires a
  pre-reset listing recorded into the summary, and orders
  stand-down-before-delete on any ambiguity. Custody incident radioed
  root p7 (26392EE3); freeze likely closed-as-overtaken (L683 t1
  in-tree, package consumed) — await ruling.
- **Survey-agent inline scripts are never contract legs**: scratch_03's
  p7/p8b/probes.py are print-only (zero assertions) — a mint obligation
  phrased "evidence re-running P1/P7/P8b" costs a fresh contract-grade
  leg AUTHORED, not a copy. The hop_cancellation_chain entry cites
  those figures as agent-inline evidence and names the re-run as its
  upgrade; budget mints accordingly.
- **Evidence re-packaging pattern that worked**: thin `main.py`
  aggregator + byte-identical staged legs under `util/` + fresh run
  compared JSON-equal (modulo elapsed_seconds) against the staged 24.4
  results + one scratch-copy content mutation per new leg (law (iv)).
  Reproduction-equality is a cheap, strong fidelity check — keep it in
  every future filing wave.
- **Mutation-direction pitfall**: loosening a bound is NOT a law-(iv)
  mutation (a more permissive predicate still passes); falsify content
  by TIGHTENING the asserted bound or perturbing the asserted constant
  so genuine content must fail the check.

## 24.8 operational findings (SURVEY)

- **Width-7 fable fan-out pricing datum (first at this width)**:
  wf_3c5c5bc1-81c, launched 16:34:16Z, complete 17:04 (28.0 min), 7/7,
  0 errors, 0 retries, 1,302,008 subagent tokens, 173 tool uses. Billed
  ~$72 to the SURVEY session launch->completion (vs $64.4 planned =
  7 x $9.2) — ~$2.5/min at width 7 with two literature-heavy angles,
  consistent with the ops §24.4 hot-rate rule. Next PLAN prices width-7
  at ~$75 nominal / ~$85 with retry contingency, width-5 rules
  unchanged.
- **Pin pattern held again (ruling 6AEE2E31)**: request meta.json
  `fable` x7; served message.model claude-fable-5 on all 7 transcripts.
  The plan's §4 call form carried the skill-literal `model: 'opus'`;
  launch correctly deviated per the standing ruling and the deviation is
  recorded on the weave — future PLANs should write the call form with
  `model: 'fable'` directly so plan and launch agree.
- **Poll pattern**: seq-loop with `sleep 30` + explicit timeout 600000
  held the seat over four windows; early 3-poll spawn check caught
  nothing wrong (7 journal rows at T+2 min). Reports landed T+20 to
  T+30 min under the 35/45-minute brief time budget.
- **Iteration flex fired**: SURVEY close ≈ $90 of the $120 iter cap ->
  EXPERIMENT flexed to ~$10/two probes on the weave handoff (plan §6
  rule); REVIEW's $14 protected line untouched. The plan's backlog
  probes carry to 24.9.

## 24.9 operational findings + standing orders from parent 5CC22171

- **CV1 STANDING ORDER (binds every future survey)**: anchored
  effective-engine bodies (Stewart/Yu/Bugeaud-type anchored bounds) are
  theorem-closed dead — buy only non-anchored/positional bodies
  (BGK-class subgroup equidistribution, effective x2x3,
  positional-Zsygmondy, wild-place structure). PLAN cuts any angle
  built on an anchored engine; REVIEW cites CV1 on such rows.
- **EXPERIMENT stand-down line (binding, from the parent)**: decisive
  artifacts are filed or copied out BEFORE any stand-down. Goes in
  every future EXPERIMENT brief verbatim.
- **Audit-subject discipline (while root steward verify_pinch_bridge
  runs, pin 363fde28)**: band_escape_entropy_pinch and
  tape_anchor_bridge_package are pinned — scout filings touching those
  routes land as NEW sections/leads only. Applied at 24.9; check the
  audit's status at every PREPARE until the verdict lands.
- **Purge defect recurred at the same seam**: the detached EXPERIMENT
  seat purged tmp/experiment/ per its step-level start-clean contract
  BEFORE reading the plan's hardened allowlist (24.5 rule) — second
  occurrence of contract-vs-plan precedence. Nothing lost (deletable
  set = staged 24.8 material, archives verified at SURVEY). RULE
  SHARPENED: the allowlist must ride in the DISPATCH PROMPT's opening
  lines (the text the seat reads before any action), never only in the
  plan file; PLAN writes it into the EXPERIMENT brief directly.
- **Filings-first iteration shape priced right**: six filings (one
  flagship map ~2x a normal filing) + two evidence trees with
  reproduction-equality + mutations + gates + ledger ran ~$11 on the
  REVIEW seat through gates (vs $35 protected); whole iteration
  tracking ~$45 vs $73 nominal. A pure filing wave is cheaper than the
  24.5 calibration when evidence legs are staged read-back rather than
  fresh probes.
- **Two-probe detached docket**: both probes terminal in one detached
  step; deterministic rerun + payload-equality again earned its line
  (probe A's zsh read-only $status wrapper glitch was caught by the
  rerun, not hidden). Keep reruns in every probe contract.
- **Mission-text staleness recorded for the operator**: the seed's
  "L528's map shelf is EMPTY" line is stale (board_composition_path
  live since root 1.12; band_coordinate_end_to_end_map filed 24.9).
  Canon-revision evidence, not a re-pin license.

## 24.11 SURVEY operational findings

- **Angle-01 failed a SECOND consecutive time, new failure mode data**: 24.11
  re-posed the unbounded-gap floor angle WITH the chunked-write mandate
  (multiple small writes, hard stop 40 min) — the agent (served fable-5,
  full effort) still produced NOTHING: transcript froze at 453,093 bytes at
  ~T+23 min mid-response (last row an assistant turn with an unflushed
  giant response), never wrote report or scratch, killed at T+42. 24.10's
  instance died on the 64k output cap at 71 min. Same shape both times:
  deep-attack variational angles induce the agent to derive everything in
  one enormous response REGARDLESS of the write discipline in the brief.
  RULE for future deep-attack briefs: split the angle into 2+ bounded cells
  (each a separate agent with a narrow deliverable), and put a STRUCTURAL
  forcing in the brief — "write the report skeleton with empty sections as
  your FIRST action, before any derivation" — not just an instruction to
  write incrementally. Angle-01 statement ground re-poses at 24.12 as a
  split brief; computational core routed to 24.11 EXPERIMENT (weave entry 2).
- **No redo launched (fan-out law honored)**: at kill time the iteration
  stood ≈ $63; a redo (~$12–15) plus EXPERIMENT + REVIEW's protected $28 +
  COMMIT $7 would have breached the $120 cap or squeezed the completion
  gate. 4/5 weave beats a dead-mid-grade iteration.
- **Pin record (ruling 6AEE2E31 pattern, request=service)**: plan §4 wrote
  `model: 'fable'` directly; meta.json request `fable` ×5; served
  message.model claude-fable-5 on every assistant row, all 5 transcripts.
  First iteration where plan text, launch call, and service all agree.
- **Pricing datum (width-5 fable, one straggler killed)**: launch 23:28:55Z,
  4 reports on disk T+13..T+21 (well inside the 30/40 brief budget — the
  incremental-write discipline DID work for the four normal angles, each
  report growing on disk from ~T+6); step billed ≈ $52 through the weave
  (fan-out ≈ $44 incl. the dead agent's ~$8–10 burn, verification reads +
  weave ≈ $8). The $62 nominal / $75 trigger line held with margin.
- **Poll mechanics**: `sh -c` seq-loops with sleep 30 inside explicit
  timeout-600000 Bash calls held the seat across five windows (~45 min);
  journal result-row count + report-file count is the right two-signal
  poll (transcript-size freeze distinguishes a hung agent from a
  slow-writing one).

## 24.12 SURVEY operational findings

- **Angle-01 failed a THIRD consecutive time — decisive new data**: the
  24.11-designed structural fix (skeleton-first forcing) was COMPLIED
  WITH (skeleton on disk at T+6, all sections "(pending)") and the agent
  still hit the per-response 64k output cap at T+17 mid-derivation
  (frozen transcript signature: last row assistant message with
  output_tokens: 64000, exactly the 24.10 mode). Angles 04/05 under the
  SAME forcing complied fully with incremental fills. CONCLUSION: the
  failure tracks the angle CONTENT (open-ended variational/LP
  derivation with nothing to read or run early), not the write
  discipline — a survey agent is the wrong vehicle for pure-derivation
  deep attacks. Escalated to parent (1AA4E796) per the plan's
  third-failure rule; NO fourth pose without a ruling. The 05/F4
  win-win lead also shrinks the ground's mathematical stake
  (self-closing dichotomy).
- **Pricing datum (width-5 fable, one straggler killed)**: launch
  02:29:15Z; 4 reports complete T+6..T+21 (skeleton-first made growth
  visible from T+6 — the incremental-write pattern held for all
  compliant agents); straggler killed T+38 via TaskStop on the workflow
  task id (wb01yxkp1) after 25 min frozen. SURVEY step ≈ $56-60 through
  the weave (fan-out ≈ $48 incl. the dead agent, verification reads +
  weave ≈ $10) — inside the $58 nominal / $72 worst line. Flex law NOT
  triggered ($65 threshold); EXPERIMENT keeps $15/cap-4.
- **Pin record (ruling 6AEE2E31)**: plan §4 wrote `model: 'fable'`;
  request meta.json fable ×5; served claude-fable-5 on every assistant
  row, all 5 transcripts. Third consecutive iteration with plan, launch,
  and service in full agreement.
- **Two-signal poll pattern confirmed again**: journal result-row count
  + report-file byte growth; the frozen-transcript check (last-row
  output_tokens + mtime) distinguished the hung agent from a
  slow-writing one in one read. TaskStop on the workflow's task id
  cleanly killed the straggler without orphaning the landed results.

## 24.12 custody freeze on 04_fibonacci_mahler_ray — LIFTED (record only)

- Freeze 2481662D (24.12) held through the sealed audit: steward
  verify_ratio_corridor returned refutation-failed (24.14 mark on the
  ratio_corridor_tif_kill row), root lifted custody at 24.15 (radio
  230ED899 "custody unfrozen"). The 24.14 purge incident was recovered
  byte-exact (4BE1413E). The tree is no longer in scratch. As of 129.3
  NO live custody carve-outs exist in tmp/experiment/ — future
  EXPERIMENT purge allowlists start clean unless a new freeze lands
  (the per-directory-allowlist + opening-lines rules stay in force).

## 24.12 REVIEW operational findings

- **The p8 loop worked end-to-end at one hop**: detached EXPERIMENT
  escalated the corridor candidate directly to root (escalation term),
  root answered same-iteration with a priced steward + freeze order +
  framing facts (adjacent instruments filed on the fence page TODAY —
  the fleet moved on the same coordinates within hours). The seed's
  escalation term has now fired twice (24.4 ramp, 24.12 corridor) and
  earned its place both times.
- **Filing-wave shape this seat**: ledger (18 rows) + digest + 2 route
  filings (one with a staged two-leg evidence tree + sha-pinned runner +
  tighten-restore mutation check) + gates ran ≈ $12 — inside the $17
  protected line. The runner pattern (subprocess the staged probes,
  sha-pin stdout, re-assert decisive fields from parsed payloads) is
  cheap and gives law-(iv) teeth; keep it.
- **wiki update side effect to expect after graft merges**: `wiki
  update --path math` ADOPTED a leftover `__pycache__` dir on g2p's
  height_complexity_collision lead and minted a stub evidence index
  (desc `...`) — the card's own prose expects the stub ("preserves the
  link target"), lint tolerates it, `__pycache__` is git-ignored. Left
  unedited (outside my pen), flagged on the COMMIT radio for g2p's
  desc fill.
- **EXPERIMENT purge stand-down worked as designed** (third seam test):
  the seat found no 24.11-named dirs (SURVEY had archived them),
  applied stand-down-on-ambiguity, deleted nothing, and rebuilt its
  verdicts from preserved artifacts. The 24.9 opening-lines rule held.

## 24.12 PLAN finding: prepare-brief split carrier (partial miss)

- The 24.12 `tmp/prepare_deltas.md` accounted for every load-bearing math
  delta EXCEPT the `L528 routes/moved_corner_residue_pincer` rework
  (+378 index / +442 evidence — pooled identity audit filed upstream,
  surviving levers = mantissa rate statement + many-log pose). PREPARE
  DID record it, but in leads.md's 24.12 reconciliation instead of the
  deltas brief — the PLAN-binding orientation was split across two
  carriers. PLAN read the change itself (card head, live). Not a full
  miss; watch for recurrence — a second split-carrier is canon-revision
  evidence for the operator (the deltas brief is PREPARE's ONLY carrier
  per the step canon), never a re-pin license. Surfaced to the parent on
  the 24.12 COMMIT radio.
- Same check confirmed the parked g2p conflict (BC3DD5A9) is RESOLVED in
  this tree: HEAD df741b74 is the graft merge itself — the brief's
  "mid-flight, do not survey as settled" caution is superseded by its
  own merge line; band_to_digit_transfer / height_complexity_collision
  read live as settled ground from 24.12 on.

## 24.10 SURVEY: pin resolution + overflow failure (recorded)

- **'opus' pins are served by claude-fable-5 on the Workflow surface.**
  All five 24.10 agent() calls pinned model:'opus' (meta.json rows show
  the request registered); the transcripts' recorded API rows show every
  call served by claude-fable-5 (upward swap, Mythos tier). Outputs
  booked with the discrepancy recorded (weave manifest + radio 2E1C7EE1
  to parent). Until the operator rules, treat recorded-row model checks
  as: request must show 'opus', served model claude-fable-5 is the known
  resolution — a served model BELOW opus still voids.
- **64k-overflow death mode**: angle 01 (24.10) ran 71 min, 4 giant
  responses, died on the per-response 64k output cap BEFORE writing its
  report. Any future deep-attack brief must carry output discipline:
  write the report file INCREMENTALLY in sections (multiple small
  Write/Edit calls as work progresses), never hold results for one
  end-of-run dump. Angle re-poses at 24.11 with this clause.
- Pricing: fable-5 readers likely explain fan-out burn running ~$10-15
  above the width-5 prior; recalibrate PLAN's SURVEY line from 24.10's
  recorded step row.

## 24.13 SURVEY operational findings

- **Width-5 fable fan-out with ONE runtime auto-retry**: wf_673c1ab3-2b8,
  launched 05:47:36Z, complete 06:30Z (39.0 min), 5/5 results, 0 errors,
  809,983 subagent tokens, 154 tool uses. Angle 03's original agent died
  in flight ~T+13 (platform-side interruption, 24.1 precedent); the
  workflow runtime auto-retried COLD (fresh agent id) and the retry
  delivered the complete report ~T+43 — no manual redo needed, no orphan.
  The retry double-bills the angle: step billed ≈ $58 launch→completion
  + ≈ $5 verification/weave ≈ $63 total — inside the plan's $62 worst
  fan-out line + weave, flex law NOT triggered ($65 threshold).
- **Pin record (ruling 6AEE2E31)**: plan §4 wrote model:'fable'; request
  meta.json fable ×6 (5 + retry); served claude-fable-5 on every
  assistant row, all six transcripts. Fourth consecutive full-agreement
  iteration. Note: meta.json carries no label field on this surface —
  label-to-angle mapping reads the journal's started/result keys instead.
- **Skeleton-first forcing: 5/5 compliance, zero output-cap deaths** —
  first fully clean width-5 run since 24.9. Statement-design and
  wild-card derivation angles (03, 04) both complied; the 24.11/24.12
  failure mode did not recur with no pure-LP/variational angle posed
  (angle01 retired per 250A6118).
- **Two-signal poll pattern held**: journal result-count + report byte
  growth; the retry was diagnosed mid-flight from a second "started" row
  on the same key in journal.jsonl (new signal worth knowing: retries
  appear as duplicate started keys, and idle_s on a COMPLETED agent's
  transcript is not a hang).
- **Brief-error caught by an agent reading the card live**: the 24.12
  ruelle_df_equivalence row's phrase "b(mu)=0 enemies are exactly
  integer-realized words" inverts pin_deficit_ledger (full-par tails are
  the integer-realized ones). Agent 03 flagged it and let the card
  govern. REVIEW marks the ruelle row at grading.

## 24.14 SURVEY operational findings

- **Width-6 fan-out (2 audit + 4 survey), zero errors, zero retries**: run
  wf_9027d9ef-721, launch 08:27:07Z, complete T+25.5 min, 992,188 subagent
  tokens, 226 tool uses, 6/6 reports 35–51KB. Cost: SURVEY step ≈ $80 through
  the weave (fan-out ≈ $67 by completion notice, weave/verification reads the
  rest) — ABOVE the plan's $60+5.5 worst line and the $65 flex threshold.
  Audit angles did NOT run cheaper than survey angles (both ~166k tokens avg);
  price width-6 fan-outs at ≈ $67 + $12 weave from now on. FLEX LAW FIRED:
  EXPERIMENT stood down whole (P-A/P-B carried to 24.15), REVIEW ordered
  thin-seat — recorded in tmp/survey/LEADS.md's flex-status block.
- **Pin record (rule 6AEE2E31)**: plan §4 wrote model:'fable'; meta.json
  fable ×6; served claude-fable-5 on every assistant row, all six transcripts
  (62–80 rows each). Fifth consecutive full-agreement iteration.
- **Workflow surface change noted**: the Workflow tool now runs harness-tracked
  in background and survives across turns (completion arrives as a
  task-notification). The seat still held the turn with journal polls per the
  skill; both signals (result-row count + report byte growth) worked as at
  24.13. Poll-loop portability bug found and fixed: `$(grep -c ... || echo 0)`
  emits TWO lines when grep exits 1 (count 0 + echo), breaking `[ -lt ]` —
  capture grep -c output directly (it prints 0 itself). Also: long foreground
  polls MUST pass the Bash tool's `timeout` parameter (default 120s moves the
  command to background otherwise).
- **Session-budget shape**: SURVEY seat opened ~$105; fan-out burn billed live
  mid-flight (~$60 during the 25-min window). Six 35–51KB reports read whole
  at deep context cost ~$3–4 each and were worth it (the weave's 13 entries +
  convergence detection needed full reads). REVIEW seat opens with the
  iteration at ≈ $95 spent of the $120 cap — grade-first is forced arithmetic,
  not judgment.

## 24.15 filing-seat process facts

- **First zero-debt close**: filing debt, probe debt, and ungraded debt all
  zero at REVIEW close — the no-fan-out consolidation shape (PREPARE's
  brief + parent 230ED899 file-first approval) did exactly what it priced.
- **Corpus filing mechanics learned**: tape-family claim dirs are
  `L686_tape_form_g2p_horn`, `L687_tape_form_g1_horn_minimal`,
  `L688_tape_form_horn_partition`, `L689_tape_form_conjecture`; L402 is at
  `wall/wallb/connector/`; L614 is `L614_supply_side_positional_saturation`
  — guessing slugs from claim nicknames produced 6 stale links, all caught
  by `wiki lint --path math` (run it BEFORE booking the seat done). Descs
  must be < 500 chars (lint note); frontmatter descs overwrite index link
  rows on `wiki update`.
- **EXPERIMENT seat contract worked**: BRIEF.md composed at SURVEY
  (complete-at-dispatch, carve-out first line, absolute paths, per-probe
  specs in row language) → 8/8 probed, zero custody incidents, mandatory
  SUMMARY.md with one headline number per probe, REPRODUCE.sh + SHA256SUMS
  + byte-identical rerun. Keep this brief shape.
- **Probes ran ~$21-24 for 8 probes with deepening legs** (detached seat,
  vs $18 nominal booked +17% pad — within pad). SURVEY verify-only ~$4.

## 24.16 SURVEY operational findings

- **Width-5 fable fan-out, 5/5 clean, zero errors/retries — but billed HOT**:
  wf_279a4a39-e13, launch 12:47:03Z, complete T+30.0 min, 922,810 subagent
  tokens, 242 tool uses. Session spend ≈ $73 by weave open (fan-out ≈ $65
  launch→completion, ~$2.2/min at width 5 — audit angles with heavy
  exact-arithmetic scratch computation bill like literature angles; the 24.4 hot
  rule generalizes: price width-5 at $65 nominal / $75 worst when ≥ 2 angles
  carry mandatory machine-check legs). FLEX LAW FIRED at the $70 trigger:
  EXPERIMENT cut to 2 probes/$10 (BRIEF.md composed at SURVEY with allowlist
  in opening lines), REVIEW ordered grade-first thin-seat — both recorded in
  the weave's flex-status block.
- **Pin record (rule 6AEE2E31)**: plan §4 wrote model:'fable'; request
  meta.json fable ×5; served claude-fable-5 on every assistant row, all five
  transcripts. Sixth consecutive full-agreement iteration.
- **Skeleton-first forcing: 5/5 compliance again** (skeletons on disk T+2,
  incremental growth visible all run) — second consecutive fully-clean run
  under the 24.11-designed forcing with no pure-derivation angle posed.
- **Both 24.15 audit candidates SURVIVED their independent fresh-context
  passes** (tracking dictionary: walked whole, one repair a3 —
  identification with tape_bit_dictionary, same bit stream; chain-discharge:
  no fifth repair, /3 exponent pointwise and order-exact). Four of five
  agents independently converged on the same end-to-end gap (Strassmann/
  hit-recurrence on the carry-seed alignment, census as finite shadow) —
  convergence recorded on the weave, signal not verdict.

## 24.17 SURVEY operational findings

- **Width-5 fable fan-out, 5/5 clean, zero errors/retries, billed HOT at the
  top of the priced band**: wf_8330c483-7d8, launch 14:59:13Z, complete
  15:41Z (40.3 min), 973,424 subagent tokens, 203 tool uses. Fan-out ≈ $72
  launch→completion (~$1.8/min at width 5; all five angles carried mandatory
  machine legs — the 24.16 hot rule held at its worst edge). SURVEY close
  through the weave ≈ $82-84. FLEX LADDER TOP RUNG FIRED (> $80): EXPERIMENT
  stood down WHOLE (docket P-A..P-G carried in the weave), REVIEW ordered
  grade-first thin-seat with fd1-fd3 only, new filings deferred
  ledger-inlined. Stand-down order written as tmp/survey/BRIEF.md with the
  empty-allowlist purge rule in the opening lines (the 24.9 seam rule).
- **Pin record (rule 6AEE2E31)**: plan §4 wrote model:'fable'; request
  meta.json fable ×5; served claude-fable-5 on every assistant row, all five
  transcripts (78/58/91/60/97 rows). Seventh consecutive full-agreement
  iteration.
- **Skeleton-first forcing: 5/5 compliance** (skeletons on disk T+2 min,
  incremental growth visible all run; reports complete T+27..T+42). Third
  consecutive fully-clean run under the forcing.
- **Pricing note for the next PLAN**: five machine-heavy angles at width 5
  bill ≈ $72 fan-out + ≈ $10 weave/verification — when ALL angles carry
  mandatory machine legs, price width-5 SURVEY at $80 nominal / $90 worst,
  or drop one machine leg to hold the $65/$75 band. The flex ladder's $80
  stand-down rung fired for the first time; the two-rung design (cut at $70
  / stand down at $80) worked as intended — no mid-grade death risk.
- **24.16 survey scratch archived** to tmp/archive/survey_24_16/ before
  launch, copy diff-verified (COPY-VERIFIED) pre-delete.

## Filing rung is graded, not quoted (24.18)

The 24.18 PREPARE brief and plan both carried "leads/ entries" as the fd4
destination shorthand; the step canon's rung rule (worth-a-note → leads/,
worth-a-node → routes/) is what actually governs, and all five fd4 rows
were worth-a-node → filed at routes/. Rule for future briefs: name the
TARGET LADDER only (claim + fd item), never the rung — REVIEW reads the
rung off the grade at filing time. Also: wiki CLI must run from the
worktree root (a cwd inside math/ errors with "Path is inside the wiki");
and new-entry cross-links need the /_index suffix on folder targets or
lint flags them (8 flagged and fixed this seat, one repair cycle ~$0.3).

## 129.3 operational record (filing-first consolidation)

- **Archive custody**: tmp/survey/ (129.2 weave, byte-verified against
  the REVIEW receipts) copied to tmp/archive/survey_129_2/ and
  tmp/experiment/SUMMARY.md to tmp/archive/experiment_129_2/, both
  `diff -r` clean; originals left in place. Next fan-out's scratch
  reset may now proceed without filing risk.
- **No-launch SURVEY worked as designed**: verification + archive only,
  ~$3 seat; the LEADS.md angle manifest needed no amendment.
- **EXPERIMENT (detached) ran the full docket** (P-HIT, P-STU, N1(ii))
  within its $20 cap: pre-registered formulations, preserved failure
  receipts (two auxiliary-bound failures + one falsified preliminary
  constant on P-STU — corrected and rerun from scratch), byte-identical
  final reruns (verification.log). The seat's operational quality was
  high; the docket-first shape (plan overrides survey-wide probe
  ordering) is worth repeating.
- **B3 evidence durability**: the two load-bearing P-STU scripts were
  copied into sturmian_corridor_annex/evidence/ and RERUN from the
  corpus home (both exit 0) — grading rule honored: numbers only booked
  from artifacts read/re-run this seat.
- **REVIEW seat protection worked**: seat opened with ample allowance;
  the whole wave (6 filings + 2 sharpenings + probe grading + gates)
  landed in one seat at roughly the planned $25 line.
- **Pin-evidence surface gap (COMMIT finding)**: `fractal node activity`
  rows carry no model column for the detached EXPERIMENT seat, so the
  gpt-5.6-sol pin cannot be read off the row directly. 129.3's pin
  check rested on (a) the row profile matching the pinned line's
  historical shape (1869.7s/$8.76 vs 24.19's 1902s/$8.10) and (b) the
  decisive artifacts being deterministic exact arithmetic re-run
  independently at REVIEW (B3 scripts, exit 0 from the corpus home) —
  model-independent evidence. Surface gap worth surfacing to the
  operator at the next retune; not a regrade trigger absent contrary
  evidence.

## 129.4 SURVEY seat record

- **Fan-out**: wf_38936bdc-1ce, width 5, all landed (0 errors, ~50 min,
  1.13M subagent tokens). Pins: request meta `fable` x5, 5 result rows
  (ruling 6AEE2E31 pattern). Seat held with 10-min timeout-bounded
  sleep-30 poll loops (ops 149 pattern) — 6 cycles.
- **Calibration datum (next PLAN prices from this)**: width-5 all-fable
  effort-max with 2 literature-heavy + 2 machine-heavy angles ran the
  SURVEY session to ~$97 (agents' burn bills to the seat; polls
  negligible). The $58-65/$72-75 band is stale for this mix — use
  ~$85-95 nominal / $105 worst, or trim width/effort mix.
- **Flex event**: cumulative iteration spend ~$102 at SURVEY close →
  plan §5 flex rung fired: EXPERIMENT stands down to docket; recorded in
  the LEADS.md header. REVIEW protected (fresh seat). Same shape as
  129.2's $103; two data points say: at width 5 all-max, EXPERIMENT
  effectively never fits — next PLAN should either price it out
  explicitly or cap two angles at effort high.
- **Weave shape under thin tail**: pointer-faithful weave (closers +
  receipts + section labels, quoted verbatim; no full-report re-read at
  the seat) — canonical sheet at tmp/survey/LEADS.md, pointer stub at
  tmp/survey/129_4/LEADS.md (plan-registered path). REVIEW must read the
  five reports whole from its own fresh seat.

## 129.5 consolidation seat record (pricing recalibration, per the 129.4 note)

- **Corrected priors (recorded rows, both shapes now twice-measured):**
  full fan-out iteration at width-5 all-fable effort-max = ~$115-120
  (129.2 $103+, 129.4 $116.12 — the seed's $78 prior is STALE for this
  mix); SURVEY alone ~$85-98 nominal / $105 worst. Consolidation
  iteration (no fan-out, filing-heavy REVIEW) = ~$45-55 (129.3 $47.79;
  129.5 tracking ~$45-50 at REVIEW close). At width 5 all-max,
  EXPERIMENT never fits the $120 cap alongside the fan-out — a future
  PLAN prices it out explicitly or caps two angles at effort high.
- **This iteration's shape held its plan**: PREPARE 5.42 + SYNC 0.42 +
  PLAN ~2.2 + SURVEY(verify-only) ~1.8 + EXPERIMENT(detached 03-P5)
  ~$6 + REVIEW (3 filings + B3 + folds + gates) ~$16-20 — inside the
  $28 REVIEW line with floor protected. The detached probe (gpt-5.6-sol,
  cap $10 booked $12) came in under cap with a six-leg artifact set and
  its own audit chain — the cover-pricing kill-test-before-construction
  brief shape earned its keep; reuse it for any covering/census probe.
- **Filing-wave datum**: 1 flagship map (route, ~330 lines) + 2 leads
  (~160 lines each, evidence trees with re-run legs) + 1 open-item
  block + ledger + gates ran ~$14 of the REVIEW seat — the 24.12
  runner pattern (copy probe as evidence/main.py, re-run at the seat,
  quote decisive numbers in prose) held; wiki desc <500 chars and
  non-empty evidence-index bodies are the two recurring lint notes to
  pre-empt when filing.
