---
name: nodes/workflow
desc: |
  The scout fan-out skill — the seed surface at
  $NODE_DIR/skills/workflow/ whose SKILL.md owns how SURVEY launches
  its priced width of opus-pinned ultracode agents and where the run
  is recorded. The fenced block is the deployed file, byte-for-byte:
  the root's copy is installed at operator stand-up, and each scout's
  copy is placed by its spawner between node init and node start.
tags: []
sources: []
created: 2026-07-26T19:40:55Z
updated: 2026-07-26T19:40:55Z
---

# nodes/workflow

The scout fan-out skill — the seed surface [[nodes/node_types|node_types]] names
at `$NODE_DIR/skills/workflow/`: its `SKILL.md` owns HOW the SURVEY fan-out is
launched and where its run is recorded, and
[[nodes/scout/scout__03_survey|scout__03_survey]] binds the scout to it — a seed
missing that directory is defective, and the step's answer is the no-launch path
plus a radio to the parent, never an improvised, unpinned fan-out. The ownership
split is exact: the plan owns the width, the angles, and the price; the SURVEY
step owns the briefs, the weave, and the verification; this skill owns only the
launch mechanics and the run record. The stock node seed does not include it, so
it propagates by copy: the root's copy is installed at operator stand-up, and
the spawner copies its own vetted copy into each scout's `skills/` between
`node init` and `node start`, verifying the directory exists before starting the
scout. Everything outside the fence below is documentation; the fence content is
the deployable file, extracted verbatim to `$NODE_DIR/skills/workflow/SKILL.md`
— never edit the fence except by sponsor-ruled revision, and never let a
formatter touch it (the marker is four backticks so the skeleton's inner fence
rides within; extraction matches the opening fence's own length):

````sh
awk '!f && /^```+markdown$/ {n=length($0)-8; f=1; next} f && /^`+$/ && length($0)>=n {f=0} f' wiki/nodes/workflow.md
````

````markdown
---
name: workflow
description: >
  The scout fan-out mechanics: how SURVEY launches its priced width of
  deep parallel agents, pinned and verifiable. Owned by the seed; SURVEY
  invokes this skill and never improvises an unpinned fan-out.
---

# workflow — the pinned fan-out

This skill owns the mechanics of the scout's SURVEY fan-out. The plan owns
the width, the angles, and the price; the SURVEY step owns the briefs, the
weave, and the verification; this skill owns only HOW the agents are
launched and where their run is recorded. Provenance: the canonical bytes
are the fenced block of `wiki/nodes/workflow.md`, serving the SURVEY
fence's contract (`wiki/nodes/scout/scout__03_survey.md`); every deployed
copy at `$NODE_DIR/skills/workflow/SKILL.md` extracts from there.

## Call form

One `Workflow` tool invocation carries the whole fan-out. The script shape
is fixed:

- `parallel()` over the plan's angles — one `agent()` call per angle, never
  more than the priced width.
- EVERY `agent()` call pins `model: 'opus'` (claude-opus-5) and
  `effort: 'max'` explicitly on the call — never a session default, never a
  workflow default. A call without both pins is a seed defect: stop and fix
  the script, do not launch.
- Each agent's prompt is its brief, verbatim, self-contained per the SURVEY
  step's brief contract (absolute report path, one angle, tier-0 law), and
  carries the ultracode directive as its opening line: the agent is charged
  to run at full depth — exhaustive, correct, token cost no constraint.
- The agent's instruction is to WRITE its report to the absolute path its
  brief names and return only `{"report": "<path>", "strongest_lead":
  "<one line>"}` — the report file is the product; the return value is a
  receipt, never the content.
- `label` each call `survey:<NN>_<angle_slug>` so recorded rows map to
  angles one-to-one.
- The briefs ride inside the script body as a literal constant, composed
  and fully resolved BEFORE the call — never through workflow `args`: the
  args channel delivers its payload stringified and escaped on this
  surface, so an args-fed script reads `undefined` and dies in
  milliseconds with zero agents run.

Skeleton (adjust angles/paths only; never the pins):

```javascript
export const meta = {
  name: 'scout-survey-fanout',
  description: 'One deep agent per planned angle',
  phases: [{ title: 'Survey' }],
}
const BRIEFS = [ /* one {slug, brief} per angle, fully resolved literal text */ ]
const results = await parallel(BRIEFS.map((b) => () =>
  agent(b.brief, {
    label: `survey:${b.slug}`, phase: 'Survey',
    model: 'opus', effort: 'max',
  })))
return { results }
```

## Holding the seat

A launched fan-out lives only as long as the launching turn: a background
workflow is orphaned — every agent killed mid-flight — the moment the
orchestrator's assistant turn ends, and deep agents write their reports at
the END of their runs, so an orphaned fan-out burns its full depth and
leaves zero reports on disk. Hold the turn open until the fan-out
completes, polling from inside it; end-turn-and-wait on a completion
notification is a killed fan-out, not a launch. Poll the run's journal
with cheap shell reads — never blocking `TaskOutput` waits, which re-bill
the session's full context on every wait and are ruinous at long contexts.

## Where the run is recorded

The tool result names the run id and the persisted script path — the
relaunch vehicle under the failure law below. The run's transcript
directory holds `journal.jsonl` — per-agent rows naming the model and
effort that actually served each `agent()` call, and its cost. Those
recorded rows — never the calls you wrote — are the pin evidence the
SURVEY step's check 3 reads. `/workflows` shows live progress; a run with
zero recorded agent rows or zero cost is a launch that died in flight,
whatever its exit status said. The converse proves nothing: recorded rows
and real cost only show agents RAN — a killed or orphaned run carries live
rows and zero reports — so only the report files on disk prove delivery.

## Failure law

An errored or interrupted workflow is never resumed on this surface: stop
it (`TaskStop`), then relaunch a FRESH call for exactly the failed angles —
same briefs, new agents: the persisted script path relaunches the whole
shape when every angle failed; a partial redo is a fresh script carrying
only the failed angles' briefs. Redos are new `agent()` calls under the
same pins; a `resumeFromRunId` replay can serve cached rows and
impersonate a live fan-out, so it is banned here.
````
