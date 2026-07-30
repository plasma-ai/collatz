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
