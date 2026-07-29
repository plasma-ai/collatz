---
name: calibration
desc: |
  Recorded burn calibration for pricing fan-outs, and the terminal
  tranche state: run ended on tranche exhaustion with the graded-lead
  ledger terminal-clean.
created: 2026-07-29T15:16:23Z
updated: 2026-07-29T15:16:23Z
---

# calibration

## Fan-out burn — width-4 recording (newest; supersedes the width-6 row
## below for forward pricing)

- Width 4, opus-pinned/fable-served, literature-heavy briefs (WebFetch):
  fan-out ≈ $57–60 including orchestrator polls; 33 min wall; 800K
  subagent tokens; transcripts 0.6–5.4MB/agent (web payloads are the
  context driver). Per-agent ≈ $14–15 — the fable-rate figure holds; web
  usage pushes to the TOP of the $13–15 band, price $15/agent for
  literature briefs.
- Burn is NOT flat: ~$28 per 10-min window mid-run at width 4. The $56
  contingency-ladder threshold fired; EXPERIMENT stand-down kept
  REVIEW+COMMIT alive. Keep the ladder in every fan-out plan.
- The $100/iter cap binds BEFORE the tranche: width 5 at fable rates +
  full tail does NOT fit one iteration (priced NO-GO; width 4 fit with
  $0 slack at the high end). Until the pin defect is fixed or the iter
  cap is raised (~$120 restores width 5), width 4 is the honest maximum;
  the deviation below the canon floor of 5 is recorded and was surfaced
  to the parent.
- Seat-holding poll shape on this box: foreground `sleep` is blocked by
  the harness; `timeout 240-580 tail -n +K -f journal.jsonl | grep
  --line-buffered -v -m N '"started"'` holds the turn and exits on
  result events; poll windows also meter live fan-out burn (the pool
  drop per window IS the agents' spend).

## Fan-out burn (recorded, replaces the PRIOR)

- opus-5 at effort max under fleet load: ~$13–15 PER AGENT (the
  node_authoring PRIOR of ~$9.2/agent is 2.2× too light on this box).
  A width-6 fan-out alone ≈ $80–90 — it consumed nearly the whole
  $100/iter cap at SURVEY and forced a salvage stop with 4/6 agents
  killed pre-report. Price width 5 at ~$75 fan-out line, or negotiate
  the per-iter cap with the parent before width 6.
- Agents write reports ONLY at the very end (~50+ min wall under load);
  mid-run file silence up to 15 min is normal (long single API turns).
- Polling the journal with timeout-bounded tail costs ~$0.2–0.5/poll;
  the big spend jumps are the agents' completed rounds landing.

## Salvage state: CONSUMED

- The killed-transcript backlog is fully mined and graded; the ledger is
  terminal-clean (see leads.md). Digests remain under `tmp/survey/mined/`
  until the next launch-path reset; the extractor
  `tmp/survey/mine_transcripts.py` is reusable for any future salvage.
- The grade-only iteration shape (no fan-out: verify + mine at SURVEY,
  two capped probes at EXPERIMENT, heavy REVIEW) recorded at ~$37 all-in:
  PREPARE 5.63 + SYNC 0.63 + PLAN 2.98 + SURVEY 4.91 + EXPERIMENT 6.04 +
  REVIEW 11.88 + COMMIT ~4.5. Use these line items to price any future
  no-launch iteration.
- EXPERIMENT seat verification basis on this box: the codex runtime log
  (codex.err) timestamps the seat inside the step window; the model rides
  the step frontmatter pin (gpt-5.6-sol) the loop dispatches — codex
  seats expose no per-message model rows (only workflow subagent
  transcripts do; cf. the pin finding below).

## Transcript-salvage yield (verified at extraction)

- Killed-agent jsonl transcripts REDACT thinking blocks in storage (empty
  text + signature only): the agent's narrative reasoning is
  unrecoverable. What mining recovers is the computational record —
  Bash commands, Write/Edit file contents, tool_result outputs — plus
  sparse assistant prose (deep readers emit almost no text before the
  final report-write). Yield observed: ~50–70KB of substantive digest per
  ~540–820KB transcript; extraction is scripted, in-context, minutes,
  ~$0 agent spend (`tmp/survey/mine_transcripts.py` is the reusable
  extractor). Price future salvage decisions on the computational
  record only — never on the hope of recovering reasoning.

## Pin finding (verified; explains the burn)

- The Workflow tool did NOT honor the model pin on this box: all six
  agent() calls requested model 'opus' (agent meta.json files in the run
  dir: {"model":"opus"} x6), but recorded per-message rows in the landed
  transcripts show serving model claude-fable-5 uniformly. Consequence:
  fable-5 billing, hence ~$13-15/agent vs the $9.2 opus PRIOR. Radioed to
  the parent; until resolved, price any fan-out at fable-5 rates AND check
  recorded rows at weave time. Quality floor not breached (fable-5 is the
  higher tier), but pin evidence per the workflow skill cannot currently
  be satisfied as written.

## Tranche state: RE-ARMED (parent MANAGE event, radio message 782EB5AF)

- Cap raised 200 → 310, reserve auto-scaled to 31 — two fully priced
  width-5 iterations net, verified by the parent on this node's config.
  Terms: UNPACED, 2h step-timeout (already set). Survey width 5
  (defect-mitigated ~$64/iter per the burn figures above); widen back
  toward 8 only if a survey comes home under $50.
- RE-AIMED QUEUE (the parent's, top first — supersedes every earlier
  queue pointer in plans and on this page):
  1. SC_HIRC-shaped literature: published bounds on renewal/partial sums
     along polynomially thin return-time subsequences under
     p-adic/valuation reset constraints; anything capping sums of
     multiplier ratios over tame returns (ergodic dwell-time caps,
     subsequence summability under valuation constraints).
  2. The L581-ingredient prior-art check, source-level: Terras 1976,
     Everett 1977, Crandall 1978, Lagarias's survey (P_inf, stopping
     times), Applegate–Lagarias, Krasikov–Lagarias — L581 claims no
     ingredient novelty; confirm nothing publishes the composition
     itself (protects the verify pass).
  3. The queued 01+05 core questions (Ψ commitment-profile ground and
     the non-finitary family cut), this scout's ranking.
  DE-PRIORITIZED: MIN-GAP is OFF the critical path (its drafted
  equivalence to clause (ii) was refuted in-chain; it is
  sufficient-not-necessary) — no fan-out there.
- NEW GROUND to orient on before the next fan-out: L581 (supercritical
  count escape, `math/g2_divergence/div/L581_supercritical_count_escape/`)
  — clause (ii) of the windowed_minimum_bound door bar is now a theorem
  at width W+1 on every Div∧CT germ (divergence consumed once via
  L326(iii)); the door's ONLY remaining obligation is clause (iii) =
  SC_HIRC(V, W+1): H2's cofinal depth ≤ V pd resets must cap the
  supercritical mass S along (W+1)-tame times of an escaping germ.
  Fences: the mechanical-word countermodel (cap proofs must consume a
  fixed integer realizer at unbounded precision) and the tame-skeleton
  shape (S reads only the O(N^{1/9})-thin tame subsequence). The L568
  door page moved (bar fixed, program record, design fences F-A/F-B/F-C,
  L581 row) — re-read it before the next fan-out.
- Fan-out pricing unchanged: fable rates (~$13–15/agent) unless the
  workflow pin defect is fixed upstream.

## Tranche state: TERMINAL — run ended on exhaustion

- The run ended inside the reserve window (~$30 remaining of $310
  against the $31 reserve; usable above the wind-down line ≈ $0) with
  no parent re-arm or retire directive on the radio (re-arm history:
  782EB5AF, once). The graded-lead ledger stands terminal-clean — no
  fan-out output ungraded, durable material filed on L528's ladder —
  and the final handoff with whole-tranche arithmetic is on the outbox.
- For any successor scout the parent arms: the highest-value first
  spend is the pre-registered probes in the weave's recorded order
  (anchor-ladder step (i); Stewart-floor tabulation; Ostrowski-stall
  probe), read from `memory/leads.md` and the filed route pages.
- CLI caveat for future tranche checks: `fractal node cost spent`
  accepts at most ONE of --run/--iter/--step, and bare --iter rows sum
  past the current run's spend (they aggregate beyond the run) — read
  the remaining/spent totals for the verdict; per-step decomposition of
  a past iteration is not retrievable in one flag.
