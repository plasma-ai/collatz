---
name: captain
desc: |
  Operate an unattended campaign from a fresh clone: prepare the host and the
  clone, launch and watch one connected tree of nodes, spend inside a cap,
  stop and continue safely, keep records, and land validated work.
tags: []
sources: []
created: 2026-09-22T00:00:00Z
updated: 2026-09-22T00:00:00Z
---

# captain

***

The captain is the operator of a whole campaign: a fresh session that starts on
its own machine with only a clone of this repository and runs a tree of nodes
around the clock until the campaign's cap or its question is spent. This guide
carries the general procedure, so a captain finds everything in the clone. The
campaign's strategy is not here: the targets, the cap, the node counts and the
child grants are named to the captain at launch by the maintainer who authorizes
the campaign, and nothing is armed before that. The target list holds only
claims whose cards are open: a claim already settled, whether by the literature
or by a kernel-checked proof an external body accepted, is brought to the best
current record of what is known and then serves as reference material for the
attacks on others; no node spends on it. [[commissioning]] launches one node,
[[operations]] supervises it and [[runtime]] lands its work; this page cites
them and repeats nothing they say. The scripts it names live under
`campaign/scripts/ops/` and are described in their `README.md`.

Every figure the captain writes about spend is the engine's or the harness's
token-price estimate, never a billed figure, and the captain reconciles nothing
against a provider bill: that is the maintainer's own concern. People appear in
the records by role only.

## Before the first launch

Run every item below and write its result into the ledger before the first probe
or paid launch. A failure re-fixes the candidate or waits; a live node or
another paid run on the machine is a no-go until it has ended. The items from
the engine identity to the idle check are repeated before every later launch by
`preconditions.sh`.

**The readiness acceptance at the launch tip.** The launch tip is the commit of
the remote's `main` at the moment the clone is taken. A readiness receipt
inherits only for a later commit of the same complete tree ([[readiness]] "Fix
the candidate being tested"), so when the tip's tree differs from the accepted
one, repeat both validator runs from the clone with the accepted Fractal
interpreter, writing the receipts outside the tracked tree:

```sh
/path/to/accepted-fractal-python -B campaign/scripts/validate_stations.py \
  --repo . --check-source --receipt <captain folder>/receipts/source_check.json
/path/to/accepted-fractal-python -B campaign/scripts/validate_stations.py \
  --repo . --output <captain folder>/receipts/deploy --runtime-root <captain folder>/runtime
```

[[readiness]] "Deployment and runtime checks" states the passing result. The
runtime root and the receipts sit outside the clone, so the run leaves no
tracked residue; remove the runtime root after the run. If the tip moves before
the first launch, repeat both runs; a landing during the run does not move a
receipt's candidate, but every node forks from the clone's current `main` and
its receipt names that fork commit.

**Engine identity.** Record the installed Fractal checkout's commit and dirty
state and the same for the installed wiki package, with `fractal --version`. The
commit identifies the engine; the version string does not move with development.
If the engine commit differs from the one the readiness record accepted, other
than by a hotfix the captain made during the run under the hotfix rule
("Decisive defects" below), stop until the maintainer names the engine: a
changed engine repeats the readiness guide's no-model checks and a bounded live
acceptance. A hotfix made under that rule does not stop the run; any other
change to the engine still does.

**Environment identities.** Record the Fractal interpreter's package versions
and its pricing entries for both routes, the agent binaries' versions, `uv`,
`git-lfs`, the pricing cache's modification time and the clone's
`.python-version`. An unserved model name passes init and start and fails at the
unpriced startup preflight with zero spend, so the pricing-entry check is the
only check before spend. List any disagreement with the accepted environment
record line by line in the ledger; a pricing cache that changes under the run
amends that record.

**Host reading.** Before every paid launch, including a continuation, and before
every Lean build, run `host_reading.sh launch` or `host_reading.sh lean` and
keep the printout. The thresholds are the guides': [[commissioning]] "Render and
launch one leaf" for a launch and the Lean project's `README.md` "Building" for
a build; the interpreter count is applied to a build too, because a burst of
interpreters is what a host crash looks like before it happens. A reading past
any threshold refuses the operation until its cause is found.

**No live node and no other paid run.** `classify_processes.py` must exit 0 (no
loop, no Codex process, no Claude process with a node-worktree argument, no
`lean` or `lake` process) and
`fractal node list --all --status active,paused --json` from the clone must
print `[]`. The classifier reads the process table by executable and by the
loop's own subcommand, never by a bare `pgrep -f` ([[operations]] "Observation
and resources"); `--live` is a probe that can relabel a booting node and omit
gone worktrees, not the idle test. At the run's first launch, compare the loop's
own process line with the form the classifier expects and record it. Each
campaign runs on its own machine, so no row of another campaign can appear in a
reading.

**The fresh clone.** Take a full clone of the remote's `main`, never a linked
worktree ([[runtime]] "Keep node histories local"), at a path whose ancestors
carry no instruction file beyond the organization root ([[readiness]] "Fix the
candidate being tested"). Never rename it after `fractal init`: Codex project
trust is keyed to the clone root. Set the clone's `user.name` and `user.email`
to the identity the repository's public history uses, so the pushed squashes
read as one author beside the rest of `main`, and set `push.default` to
`nothing`, so a bare `git push` refuses while the landing script's explicit
refspec works. Hydrate Git LFS fully (`git lfs ls-files | grep -c -- ' - '`
prints 0), so every node worktree hydrates fully too. Prepare the clone's own
Python environment and wiki configuration as [[readiness]] "Environment, cache,
and final checks" prescribes, confirming that `command -v wiki` resolves in the
shell that will merge. Install the pre-push hook last with
`uv run --no-sync collatz install-hooks` (root `AGENTS.md` "Pre-push hook"),
replacing the stub the LFS-filtered clone wrote, so the landing script's push
runs the publication guard and the Git LFS upload. Nothing in any other checkout
of the repository is touched: when the working checkout's `main` is ahead of the
remote's, ask the maintainer to push first, because the captain never pushes the
working checkout.

**Lean cache and validated receipt.** Copy `lean/.lake` from a validated
checkout whose `lean/lean-toolchain` and `lean/lake-manifest.json` are
byte-identical to the clone's and whose Mathlib package sits at the manifest's
revision with `Mathlib.olean` built; otherwise run `lake exe cache get` from the
clone's `lean/` and record it. Then mint the clone's receipt with the baseline
battery, which is a Lean build and runs under the Lean rules below:

```sh
bash campaign/scripts/ops/host_reading.sh lean
bash campaign/stations/crew/scripts/validate.sh
cat lean/.lake/validated.json
git rev-parse HEAD:lean
```

The receipt must be version 2 and name the tree `HEAD:lean`. Run
`sample_lean_count.sh` beside the battery and record the peak process count and
the available-memory and swap readings. `clone_dirs=lean/.lake` (below) copies
the receipt into every node worktree, so a node's commit hook skips the Lean leg
for an unchanged `lean/`. The validated-tree receipt is a gate convenience and
never an acceptance record; a tier-2 warrant is bound to the Lean tree that its
dated non-author clean gate checked and carries forward over later changes to
the Lean build inputs while the ordinary gate passes and the claim's statement
is unchanged in meaning (`docs/verification.md`).

**Evidence run at the launch tip.** With the clone hydrated, its environment
synced (the documented sync installs the `evidence` dependency group:
`docs/tools.md` "Evidence command contract") and the Lean cache in place, run
the complete evidence set once from the clone, the programs declared `lean`
included, under the Lean rules below, with the stop file and the report outside
the tracked tree:

```sh
bash campaign/scripts/ops/host_reading.sh lean
uv run --no-sync collatz evidence --lean --jobs 4 \
  --stop-file <captain folder>/receipts/evidence/STOP \
  --report <captain folder>/receipts/evidence/<stamp>-full.jsonl
```

The run gates nothing and blocks no launch by itself: its summary line enters
the ledger, and the launch checkpoint report gives each FAIL or STOPPED program
a disposition. Before launch, every FAIL on a claim's evidence is either fixed
or recorded on the claim's card as `standing: stale` or a lower tier
(`docs/anatomy.md` "Claims"), landed on `main` ahead of the launch tip like any
other change; raising a standing is the maintainer's alone. A program declared
`lean` runs only here and in the closeout run ("Records and closeout"), never
while a node runs.

**Fractal initialization and the setup commit.** On the clone's `main`, never a
detached HEAD, run the initialization block of [[commissioning]] "Render and
launch one leaf" with `clone_dirs=lean/.lake` and `local=true`, inspect that
only `.fractal/main/config.json` is staged and that `.git/info/exclude` carries
the harness block ([[runtime]] "Private state and durable work"), and make the
setup commit with `fractal commit "initialize campaign setup" --init`. When the
tip already tracks the setup seed, init writes no exclude block: copy the block
by hand and remove any staged runtime file with `git rm --cached`. Afterwards
both `fractal node list --all --status active,paused --json` and
`--all --live --json` print `[]`. `local: true` stays for the whole run: it
keeps node commits off any push and is inherited by children; the captain's
explicit push of validated `main` is a separate act.

**Availability probe.** Before paying for any launch that keeps a pinned Claude
step, run the bounded low-effort availability check of [[readiness]] "Bounded
live acceptance" from the clone against every pinned Claude route, Fable at
`max` and Opus 5.5 at `max`, and record each exit code, wall time, JSON and cost
estimate as the first rows of the ledger's runs-and-probes table. On failure,
stop and repair authentication or exclude the unavailable pinned steps of the
first node, and say which; a repaired route is not re-probed without the
maintainer's word, because the probe is paid. The default route needs no probe:
the loop's startup preflight covers it at each launch. Repeat the probe after
any change to the agent binary, its authentication or the clone.

## The shape of the run

The run is one connected tree, not a set of independent roots: one top admiral
for the whole campaign; under it one admiral per branch of the campaign's
question; area admirals under a branch only where its breadth calls for them,
because no one node can hold a spread of many subject areas; leaves below. A
connected tree exists so that the decisions spanning the branches have one
owner. The top admiral owns the allocation of claim-ID ranges, the landing
order, the Lean turn inside the run and the choice of the next target within the
list the maintainer has named. It writes its branch admirals' commissions, takes
their returns at INTEGRATE and reports through the clarification route.

The captain keeps what the tree cannot: the host readings, the private ledger
and the arming rule, the validated merges to the clone's `main` and their
message amendments, the batch pushes and the hand pull, the root inbox, the
checkpoint reports and the closeout. The captain commissions and launches the
top admiral and nothing else.

**Commissions are written during the run.** No child commission is drafted
before the run. Each admiral composes each child by [[children]] during its
MANAGE and writes its commission from the general instructions in `campaign/`
and the problem-specific leads on the research pages; the mathematics of a route
lives on its lead page, never in `campaign/`. The captain writes one commission,
the top admiral's, in the form [[commissioning]] "Write the commission" gives,
in a private TOML under `<captain folder>/commissions/` passed by absolute path
to `--values`. Beyond the guide's contents it states the four things the top
admiral owns across the branches, the Lean bar below, the share of the machine's
memory set aside for the tree in GiB ("Lean and memory"), the claim-ID range
granted, the rule that each child's clarification ask is worded so a
continuation does not repeat it, and the rule that a private-only child's scope
names the gate's cache writes so its `test.sh` stays inside scope; it tells the
top admiral to carry the Lean bar, the share and both rules down to the
commissions its children write, so that every commission states whether its node
may use Lean ([[children]] "The constraint") and the share its launches are
checked against. It also carries, in one paragraph, the roots the node may write
under and the tools it may run, among them for every admiral the paper tools and
the library rows that [[sources]] "Bring in a paper as an admiral" names, and
the form each shell command takes so the harness runs it without a prompt,
because an unattended node cannot answer one. Stations come from the charters
([[stations]] "Choose by the work"): MANAGE and INTEGRATE are kept on every
admiral and excluded on leaves.

**Claim-ID coordination.** Before the first launch, read the highest allocated
ID from the generated ledger and grant the top admiral one open range above it.
The top admiral grants each branch admiral a disjoint sub-range, a branch
admiral grants its area admirals and leaves theirs, and every grant is recorded
in the granting node's `$MEMORY_DIR/frontier.md`. A node that needs an ID
outside its range asks its parent through the clarification route; the top
admiral asks the captain, who extends the range. Nested ranges cannot collide,
and the ledger regeneration at every landing checks uniqueness.

**The engine's shape parameters.** Every ancestor enforces `--max-depth` as the
depth of an incoming child relative to itself, so the top admiral's depth admits
the deepest chain (branch admiral, area admiral, leaf) and each level below
takes one less. `--max-children` and `--max-descendants` bound unsettled nodes,
so they cap how many run at once, not how many a node may spawn over its life. A
child of a capped parent carries its own `--max-cost`. Read
`fractal node init --help` and `fractal node start --help` before the first
launch and record what the loop does when `--timeout` is omitted. The values are
the captain's at launch, bounded by the cap: the arming rule below books the top
admiral's cap plus the exposure of every node its grant admits, so the grants
and the node counts follow from the cap and from the memory rule, and no count
is written here.

## Each launch

Every launch, initial or continuation, runs these steps in order and records
each in the node's receipt folder.

1. **Idle and host checks.** `preconditions.sh <label> <clone> <log>` runs the
   classifier, the idle list, the host reading at the launch thresholds, the
   identity re-reads and the launch shell's `Malloc*` variables (expected none).
   A child launch also passes the share check of "Lean and memory",
   `share_check.sh <share GiB>`: the tree's footprint plus 4 GiB within the
   share minus 16 GiB. On a continuation the idle list prints whatever of the
   tree is still live; confirm that no node of it is in a hooked Lean step.
2. **Ledger row first.** Compute the arming rule with `cap_check.py` and append
   the row with `ledger_row.py` before the paid command, so the ledger never
   lags a launch.
3. **Caps and reserve.** Every node takes an explicit `--max-cost` and
   `--reserve-budget`; caps are per run, and a child's cap counts inside its
   parent's run total ([[commissioning]] "Render and launch one leaf"). A Codex
   step takes no per-step budget flag, so a run can overshoot its cap by one
   step's cost, and the step ceiling (`step_timeout`, and `work_timeout` for the
   substantive steps) is the only hard bound on it; a Claude step takes a hard
   per-step leash. Size the reserve as an absolute figure at least the largest
   single Codex step expected on the node: the largest main step rate the ledger
   has recorded for the station times the parent's estimate of the node's
   longest substantive step in minutes, and never below the largest single Codex
   step the ledger has recorded for the node's retained step kinds at its
   `work_timeout`. Until the ledger records a rate, the maintainer names the
   starting rate and the largest step with the cap at launch, taken from the
   readiness acceptance's records ([[readiness]] "Bounded live acceptance"), and
   they enter the ledger as starting estimates; the first run end row replaces
   them. The exposure of a node is that rate times the substantive step ceiling;
   it is booked in the arming rule, not avoided by shortening the ceiling,
   because no deadline sits inside a mathematical computation. Every init passes
   `--local`, which the preset cannot set (`campaign/stations/README.md` "One
   commission"). The recipe in [[commissioning]] "Render and launch one leaf"
   passes `--timeout` and sizes `--max-step-cost` and `--max-iter-cost`; a
   campaign passes none of the three, and no `--iter-timeout`, because no
   deadline sits inside a mathematical computation and the per-step and
   per-iteration cost caps bound a Claude step but only warn on a Codex step.
   `--max-iters` is passed, so the cap and the iteration count bound the run and
   the preset ceilings stay as the hang bounds unless a bounded commission
   lowers `work_timeout` with `--set`.
4. **Init and pre-start inspection.** Run `fractal node init` through
   `record_cmd.sh`, so the exact command with every flag is logged, then
   `inspect_node.sh`: the deployed `steps/` inventory against the composition,
   each step's frontmatter, `config.json`, `NODE.md` against the commission,
   `_template.toml`, `fractal node diff`, the fork commit, the inherited Lean
   receipt against `HEAD:lean`, `Mathlib.olean`, the LFS pointer count and a
   copy of `.codex/config.toml` as the accepted pre-start configuration. Pass
   `work_timeout` with `--set` whenever the commission bounds it: the engine
   reads the whole values file as the input table, so a `[values]` table inside
   it is recorded as an input named `values` and its keys are ignored, and the
   step would run under the preset's ceiling; then check that the `timeout:`
   line and the per-step ceiling lines the inspection prints match the exposure
   the arming check used. The inspection runs the chain check (`chain_check.py`)
   on the deployed chain, which prints each retained step's route and ceiling
   for the disposition and the ledger row and refuses the launch (exit 7) when
   the composition breaks a station rule: a missing core step, an unpaired
   CHALLENGE or RESOLVE, MANAGE or INTEGRATE on a zero grant or absent under a
   grant, a one-iteration node with a grant, or `sync` on. A receipt mismatch
   refuses the launch (exit 6), because the node's first hooked commit would
   then run a full Lean build it was never commissioned to run; re-mint the
   clone's receipt with `validate.sh` and initialize the node again. Nothing
   launches with an unresolved scope conflict, an omitted input or a gate that
   would silently skip commissioned work ([[commissioning]] "Render and launch
   one leaf").
5. **Launch through the clean-environment wrapper.** Run
   `fractal node start <node> --headless` (a continuation adds
   `--continue --max-cost=<cap>`) through `record_cmd.sh`, which strips any
   `Malloc*` variable and logs the command, its output, its exit code and the
   times. Record the `Started headless node` line, the launch line of
   `headless.log` and the node setup's own `uv sync` output. Nothing attaches to
   tmux and no interactive prompt is answered.
6. **Liveness monitor.** Start `liveness_loop.sh <root> <clone> <log>` in the
   background, one loop for the top admiral, at the fifteen-minute default of
   [[operations]] "Observation and resources". Each block records the root's
   status, its subtree in the recorded and live views (compared), its cost
   readings (stale during a Codex step), the root inbox, the classifier, the
   memory reading (available memory, swap), the node's memory and the tail of
   `headless.log`. A missed check is recorded as missed. A liveness check
   observes; it stops nothing. The runaway guard runs beside it: at launch,
   start `runaway_guard.sh <log> <stop file>` in the background, both files
   under `<captain folder>/ledger/` (`runaway_guard.log`, `runaway_guard.STOP`);
   every ten seconds it ends any process of the captain's user over 32 GiB
   (TERM, then KILL) and logs the pid, footprint and command line,
   `RUNAWAY_GUARD_EXEMPT` exempting a planned heavy evidence run for its
   duration only; one guard runs at a time (a second start exits 3 while a live
   guard holds the lock beside the log, so a continuation starts none while one
   runs; a lock left by a killed guard is replaced and logged, so an exit 3
   always names a live guard, and should it ever name a live pid that is not
   one, check that pid and remove the lock by hand), and to change the
   exemption, touch the stop file, wait for its `guard stopped` line, then start
   again; a killed tool call fails inside its node and the node continues;
   touching its stop file at closeout ends it. Beside them, at the first launch
   of a wave, start
   `evidence_loop.sh <root> <clone> <captain folder>/receipts/evidence` in the
   background: once a day it runs the quick evidence set,
   `collatz evidence --quick --jobs 1`, in a fresh detached worktree of the
   clone's `main` under that folder and removes the worktree afterwards, so no
   landing moves the tree under a pass and a merge needs no stop file. A pass
   skips itself only while a `lean` or `lake` process runs, available memory is
   under the Lean threshold or the memory reading is unparseable, and no pass
   exit stops the loop; the loop ends with the root's subtree, as the liveness
   loop does. At each checkpoint the captain reads the newest `pass` line of
   `evidence.log` in that folder and reports new failures, and a second skip in
   a row, to the maintainer. Touching `STOP` in that folder ends a running pass;
   the next pass removes it first.
7. **The inbox read.** The captain reads the root node's inbox from the clone
   and answers a clarification request with `fractal radio reply`, never by
   reading inside the node's worktree, which would clear the node's unread flag;
   the answer is read at the node's next PREPARE ([[operations]] "Communication
   and child intake"). A review-trigger notice gets one of the three
   dispositions that section gives. Every captain message is disclosed in the
   receipt with its id and time. A directive that must act sooner than the next
   PREPARE uses a lifecycle control.
8. **Checkpoint reports.** At each checkpoint (a launch, a run end, a landing, a
   push, a blocker) the captain reports in a few plain sentences to the
   maintainer: what just happened, what is next, anything waiting on a decision.
   Flags, route numbers and file lists stay in the receipts.
9. **Run end.** `end_records.sh <node> <clone> <receipt dir> <run id>` records
   the activity rows, the three node-list forms, the cost for the node's current
   run and for the tree-wide run id, the cost breakdown, the `headless.log`
   copy, the Codex configuration after the run and its diff (the one permitted
   difference is the project-trust stanza keyed to the clone root), the node
   branch's commits, the Codex session summary and the products. The ledger row
   is completed from the run end row. When the main step ends on a node whose
   product INTEGRATE will change, `watch_main_end.sh` runs `main_capture.sh`
   once to copy the worktree's status, diff, untracked corpus files and
   `frontier.md` first.

**Children launched by an admiral.** A child is initialized and started by its
parent from the parent's worktree, so the parent owns the child's launch
preflight, census, supervision, reading and integration: its MANAGE commissions,
launches, censuses and supervises, and its INTEGRATE takes the settled,
committed returns ([[operations]] "Communication and child intake"). The top
admiral's commission delegates the guide's launch recipe, the host reading,
which an admiral runs as `bash campaign/scripts/ops/host_reading.sh launch` from
its own worktree (the scripts fork with the tree), the share check,
`bash campaign/scripts/ops/share_check.sh <share GiB>` with the share its
commission carries, `fractal node diff` before the start and the rule that no
child writes under `lean/` unless its commission says so. At the next liveness
block the captain copies each new child's row into the ledger under the root's
row, marked armed by the parent, and runs `inspect_node.sh` read-only on the
child's worktree with `-` for the commission file, which skips the commission
comparison and logs the skip (a parent-launched child has no commission file of
the captain's); a running child is never stopped for the inspection. A child's
cap needs no ledger entry before its first paid step: the root's cap is the
subtree cap, and the arming rule booked every admitted child before the root
started.

## Spend rules

- **The cap.** The campaign cap is named to the captain at launch and recorded
  at the head of the ledger, before any run row, with the spend already booked
  against the same authorization. Every rule below is arithmetic in that cap.
  Until it is named nothing is armed.
- **Conversions.** A farm conversion ([[sources]] "Bring in a paper as an
  admiral") spends GPU time that no engine or harness figure counts and that
  sits outside the cap: it is counted against the conversion budget the owner
  sets, named to the captain at launch beside the cap. The captain keeps a best
  estimate: at each wave boundary, the recipe of [[sources]] "Price a conversion
  from its record", run with the launch instant as its `since`, summed over the
  papers converted since launch (the work folders under `library/` on the
  clone's `main` whose ledgers carry farm lines since then), counting the
  owner's fallback figure for any paper whose record cannot be priced. The
  estimate goes in the notes cell of the wave's run end row and in one sentence
  of the checkpoint report, never in the spent, cumulative or headroom cells,
  and the captain checks in with the owner when it reaches that budget.
- **Every step is bought.** A child's cap is sized for the steps it keeps at the
  station's recorded rate, and a parent keeps a step only for what it returns
  that no retained step returns ([[children]]). Spend on verification, the
  CHALLENGE and RESOLVE pair, a Surveyor or a shipwright, follows a named need
  on a load-bearing result, never a quota.
- **The private ledger from the first probe.**
  `<captain folder>/ledger/LEDGER.md` and `ledger.jsonl` beside it, one row per
  probe and per run, written by `ledger_row.py` before the paid command and
  completed afterwards ([[operations]] "Observation and resources"). The cells:
  UTC, node, tree-wide run id, armed cap and reserve, spent at run end,
  overshoot, startup preflight, cumulative total, headroom against the cap,
  notes. A child's spend counts inside its parent's run total and is never added
  twice; the cost breakdown is recorded for a node with children.
- **Per-run caps.** Fractal's cap is per run. A continuation re-arms with an
  explicit `--max-cost` entered in the ledger first; afterwards inspect the
  printed reserve line and the committed configuration change, because a reserve
  at the default tenth retunes to a tenth of the new cap while any other reserve
  carries over unchanged ([[operations]] "Pause, stop, resume, and continue").
  When a carried-over reserve no longer fits the sizing rule, edit
  `reserve_budget` in the node's `config.json` at the stopped boundary and
  record the edit.
- **Arming rule.** Never arm a run when `S + M + E + R_close > C`: `S` is the
  campaign spend so far (recorded actuals for ended runs, armed caps for active
  runs, the probe rows), `M` the new run's cap, `E` the exposure summed over
  every Codex node of the campaign that can be running after the arming (the
  root being armed plus every node its grant admits, since `S` books an active
  run at its armed cap only), and `R_close` the closeout reserve, a tenth of the
  cap, which covers a stop that lands late spend. When an armed run ends, its
  actual replaces both its armed cap in `S` and its share of `E`. `cap_check.py`
  prints the check. The exposure is large at the preset ceilings, so the number
  of nodes a wave can run follows from the cap, and a lower `work_timeout` on a
  bounded commission lowers `E` in proportion.
- **Launch stop.** Arm no new run once recorded spend passes 80 percent of the
  cap; the remainder drains or kills what is active ([[operations]] "Observation
  and resources").
- **Where spend is read.** From the run end rows of
  `fractal node activity <node> --json` and from
  `fractal node cost spent <node>` (the named node's current run) or
  `--run <id>` with the tree-wide run id, which selects that run wherever it
  lives and ignores the node named; never from `fractal node list`, which shows
  the latest run only. `cost remaining` is stale during a Codex step.
- **Startup preflight: unknown, not zero.** Each run's Codex startup preflight
  is unpriced and unlogged when it passes. The ledger's preflight cell reads
  "unknown, not zero" followed by the token count `end_records.sh` prints from
  the Codex session file, and the closeout says the preflights are excluded from
  every total. The availability probe is its own row with the harness's figure.
- **Unpriced steps.** An unpriced-step warning at init or launch stops the run
  before spend; one seen during a run is a decisive defect for the accounting,
  because its cost is outside the balance and the cap guard ([[commissioning]]
  "Render and launch one leaf"). Sub-agents are enabled for Codex nodes as for
  Claude nodes: the presets keep both multi-agent features on, and the engine
  prices every spawned thread into the step or refuses the step.
- **Estimates alone.** The ledger, the checkpoint reports and the closeout carry
  the engine's and the harness's figures, every one marked an estimate. The
  captain takes no provider billing reading during the run or after it, and the
  closeout waits for none.

## Stop, kill, continue and failure

**The two budget-landing forms.** In the first, recorded spend has reached the
cap at a step boundary: the loop sends the budget finish itself, `headless.log`
reads `=== Subtree cost budget reached (...), finishing ===`, the automatic
commit "auto after <STEP>" lands without hooks, the run end row reads `exited`
with `end_reason` `cost_budget`, and the unrun step has no row of any kind. In
the second, spend entered the reserve window inside an iteration: wind-down
prompts latch for the rest of the iteration; a step reaching the launch path
after recorded spend has reached the cap is skipped and booked as its own step
end row, `stopped` with reason `over budget`, exit 0 and a zero cost, with the
log line `--- Step N/M (<STEP>): skipped (over budget) ---`; a step launched
inside the window runs (a Claude step with the leash as its hard per-step flag,
a Codex step unbounded in flight); and the boundary check after that iteration
ends the run. The reserve gates no launch; it sets the landing zone.

**The deliberate finish past the cap.** A node that signals
`fractal node finish` inside the wind-down completes even past the cap: status
`completed`, `end_reason` `goal_met`, the run row's metadata
`cost budget exceeded in finish wind-down (...)`. That is documented behavior,
not a defect. After a `goal_met` end a bare `--continue` would launch a new paid
run, so every continuation, whatever the end reason, carries an explicit
`--max-cost` entered in the ledger first.

**What a cap stop must look like.** A budget-classified end (`end_reason`
`cost_budget` in `fractal node list --all --json`, the phrase in `status` and in
the activity rows, no liveness flag, `--live` in agreement, no step active); no
step started after the stop; an overshoot at most the last priced step's own
cost; and a bare `--continue` refused with the budget message and exit 2,
launching nothing ([[operations]] "Pause, stop, resume, and continue"). A cap
that does not stop the node is a decisive defect.

**`--continue` with an explicit cap.**
`fractal node start <node> --continue --max-cost=<cap> --headless`, the ledger
row first and the preconditions rerun. `--continue` takes only `--clean`,
`--drain`, `--max-cost` and the backend flag, so a step ceiling is raised only
by editing `config.json` at the stopped boundary; `--clean` is not a routine
recovery flag. Confirm that the loop ended (the idle list without the node)
before continuing. The engine refuses a start whose stored reserve is at or
above 99 percent of the cap, and a reserve set explicitly does not follow the
new cap the way a reserve still at the default fraction does, so check the
effective reserve. A node whose landing was amended is retired: no `--continue`
and no second merge, because the amend replaced the squash its merge-back commit
and advanced merge base point at (see "Landing"); further work on the same route
is a fresh node forked from the clone's current `main`.

**The preflight abort.** An unserved or unauthenticated Codex route fails at the
startup preflight before PREPARE: `headless.log` shows the launch line, then
`Error: codex preflight failed for model '<name>'`, the Codex JSON stream with
an `error` frame and `turn.failed`, the harness hint about auth, network or
model access, and `FAILED (exit 1)`; `end_reason` is `other`, spend is zero and
no step, iteration, finish, commit or force-save row exists. Repair the route,
then continue with an explicit cap; do not infer a credit failure from zero
spend alone ([[operations]] "Step failure and recovery").

**The step-failure text.** [[operations]] "Step failure and recovery" gives the
failure reasons, the force-save with the missed steps in the commit body and the
no-retry rule for a timeout. A Codex step that shows `Reconnecting...` and
completes is recovered and priced normally. Record the first occurrence of the
step form verbatim in the node's receipt. A force-save is never a checked
delivery and never a validated Lean run.

**The crash-healed run.** When the loop dies with the host, a later `node list`
writes the iteration end and run end rows together (status `exited`, exit 1,
empty metadata, one timestamp) with `end_reason` `crashed` and `detail`
`crashed: loop runtime gone, healed by reconcile`; the boot-time close of a
stranded row carries the same signature. Such a run is neither a budget end nor
`goal_met`: inspect the node branch's last automatic or force-save commit, the
worktree's uncommitted files and `frontier.md`, enter the run end row's cost in
the ledger, and continue only with an explicit cap after the host reading
passes.

**When to stop and when to kill.** `fractal node stop` is the ordinary brake and
`fractal node finish` also signals descendants; `fractal node kill` ends the
node and unsettled descendants immediately and is used only when spend is still
landing past a decisive defect, when a step runs against the commission's
boundary in a way a stop after the step would not contain (a second Lean compile
on the machine, a compile from a station that compiles nothing, a web request a
commission forbids, a commit outside authority in progress), or when the host
reading fails during a run and a stop after the step would not relieve it
([[operations]] "Pause, stop, resume, and continue" and "Drain and closeout").
Before any signal, confirm the node's recorded identity and exact worktree
ownership; never clean up by process name. Every stop, finish, pause or kill is
a ledger row and a receipt entry with the records that show the state before and
after.

**Decisive defects.** A cap that does not stop the node; a bare `--continue`
that launches after a budget end; a step started after a budget stop; an
unpriced step during a run; a Lean build in a node's commit hook while the
inherited receipt matches `HEAD:lean`; a commit outside the node's authority or
a force-save presented as a normal commit; a merge squash carrying private
runtime material; a frozen reviewer reading outside its pin; an INTEGRATE that
waits for or re-arms a child. On one: stop the node (kill if spend is still
landing), record the defect with the records that show it, name its owner (the
corpus, the campaign files, the wiki tooling, the engine), repair what this
repository owns, and repeat with a freshly initialized node, never a reseed,
inside the arming rule; pause the affected branch if later nodes depend on the
behavior, and say so in a checkpoint report. A behavior the engine or the wiki
package owns is recorded with its records and reported to their maintainers. The
hotfix rule: the captain may hotfix the local dev checkout of the engine or the
wiki tool during a run when the fix is small, easy, and very helpful or
necessary. The fix is committed on that checkout's dev branch with a message
naming the defect; it is applied between steps where it can wait, since the
editable install takes effect at once; the ledger records the commit, the time,
the reason and the nodes running; and it is reported to the maintainer at the
next checkpoint. A larger fix stops the affected nodes and goes to the
maintainer. A finding that is not decisive is recorded and the run continues.

## Lean and memory

**The rule.** One capped Lean compile at a time on the machine, with
`host_reading.sh lean` taken immediately before it, and a compile starts only
when a claim is truly believed closed: the argument complete, independently
examined and settled, so that the shipwright's readiness condition holds
([[stations]] "Choose by the work"). A compile is never routine and never
exploratory in a campaign; crew and scout compile no Lean, and a crew, scout,
librarian, surveyor or engineer node runs no `lake` or `lean` command while its
hook skips the Lean leg visibly by the inherited receipt ([[operations]] "The
ordinary operating chain"). Every commission under this guide states whether its
node may use Lean ([[children]] "The constraint"), and only a shipwright's says
yes. The shipwright station is the one path to a compile, and the top admiral
commissions at most one shipwright at a time, holding the next until the
previous has committed and settled; a branch admiral asks the top admiral before
commissioning one.

**The standing rules.** The jobs cap `LEAN_NUM_THREADS` (default 4) is exported
by `lean/scripts/gate.sh` before any Lake command, so an incremental gate
compiles nothing and a full build stays near the figure the Lean `README.md`
"Building" gives; a Lean-writing node's commission states that its hook runs the
capped gate and that the node runs no `lake build` of its own outside
`scripts/gate.sh`. The available-memory and process-count reading precedes every
build and every paid launch, and its `lean` and `lake` process check is what
enforces one compile at a time: a compile that would be the second on the
machine refuses itself. The campaign reading's swap test, no swap-outs during
the reading's window and at most 1 GiB of swap in use, governs every reading
during a campaign, Lean builds included. `run_merge.sh` takes that reading first
and exits 4 on a failure; a Lean-writing node's commission tells it to run
`bash campaign/scripts/ops/host_reading.sh lean` before its COMMIT step and stop
if it fails.

**Which operations are Lean builds.** The clone's baseline battery; a
`validate.sh` merge validation, whose Lean leg is unconditional; a node's hooked
`fractal commit` when the inherited receipt does not cover `lean/`, either
because the node changed a byte under `lean/` or because the receipt was stale
at the fork; `lean/scripts/audit_selftest.sh`; any `lake build` by hand; the two
evidence runs started with `--lean`, before the first launch and at closeout, in
which the programs declared `lean` compile (the daily passes block the
toolchain). The stale-receipt fork is prevented, not sequenced:
`inspect_node.sh` refuses the launch and `run_merge.sh` asserts the clone's
receipt after every merge (exit 6), so nothing forks until `validate.sh` has
been rerun. Merge validations run under the one-at-a-time rule and do not wait
for a host with no paid node: the Lean reading gates them and the rows of any
running node are kept with the receipt. [[commissioning]] "Render and launch one
leaf" and the Lean project's `README.md` "Building" state the general rule, no
Lean build outside a paid node while it runs, and name this page's one-compile
rule as the campaign's exception.

**The wave boundary.** A wave is the root's run: it ends when the top admiral's
run has ended on its cap, its iteration count or its finish, which settles the
whole subtree. The steps that need a fully stopped tree happen at that boundary,
in order: the landings (merges, amends and the push, or the transfer below when
the remote's `main` has moved, which requires no active node and no unmerged
node branch), the move of the clone's `main` when a transfer was needed, the
hand pull, the checkpoint report, then the next wave's arming under the spend
rules. Merges of settled returns need not wait for the boundary; a transfer and
the reset it ends with do. At the boundary the captain also runs
`scripts/claim_carry_forward.py` for every tier-2 claim, from its bound revision
to the clone's `main`, and reports each result in the checkpoint report; the
cards' dated check sentences are refreshed at closeout, not at every landing.
The requested papers come in at the boundary too: for each paper that a node
asked for and that reached the root inbox, and that no landed branch holds, the
captain, on the clone's `main` with no node running, fetches and converts it
under [[sources]] "Bring in a paper as an admiral", writes its card, regenerates
the views and lands them in one commit once the repository battery,
`collatz gate --lean-if-changed --strict`, passes on the clone's `main`, before
the next wave is armed, so that the next wave's forks hold it; a request that no
paper can satisfy is answered through `fractal radio reply` with the reason. The
captain then prices the papers converted since launch and updates the conversion
estimate of "Spend rules".

**The memory reading.** A running node's memory is read at every liveness block:
`liveness.sh` prints each node's footprint, the largest first (`top`'s MEM
column through `footprints.sh`, each process attributed to the node whose
worktree its arguments or working directory name; a resident-set sum would miss
memory in the compressor and in swap) and the tree total under the root's
worktree prefix, which the children's worktrees share, and the node's receipt
states the peak over its blocks as a sampled upper bound, read against the share
of the machine's memory the maintainer sets aside for the tree at launch. A
child launch keeps the tree inside that share: the tree's current footprint (the
tree total the liveness block prints, which `share_check.sh` recomputes for the
launching node) plus 4 GiB stays within the share minus 16 GiB, keeping one Lean
turn free, so a full tree never trips the stop below when a build starts; the
launching node runs `share_check.sh <share GiB>` from its worktree, with the
share its commission carries, and launches only when it passes. When a compile
is needed and another `lean` or `lake` process runs, the compile waits, and the
top admiral holds the next shipwright rather than queueing two. When the host
reading fails, no build and no launch start until the cause is found; a running
paid node is governed by the brake. Every wait or stop is a checkpoint report.

**The brake.** The brake runs at every liveness block while a paid node runs, on
two figures of the block: `A`, the available memory in GiB, and `D`, the rise in
the Swapouts count since the previous block (the block's
`swapouts since previous block` line, in pages of 16 KiB). The swap test is
skipped on the first block and when `D` is negative, and swap in use is never a
trigger. STOP, when `A` is under 30 GiB or `D` is over 16,384 (256 MiB): stop
the newest running paid node after its current step, and no other until it has
exited; a replacement launch needs a passing host reading. KILL, when `A` is
under 16 GiB or `D` is over 65,536 (1 GiB), confirmed at once by a fresh
30-second host reading that still shows a swap-out or `A` under 16 GiB: first
abort any Lean build the captain itself runs; otherwise kill the paid node with
the largest footprint (the `node <name>:` line of the liveness block, `top`'s
MEM column summed over the processes attributed to that node's worktree) and end
any of its processes that outlive the kill; repeat, one target at a time, while
a fresh reading still fails. Each stop or kill gets a ledger row and a
checkpoint report. The figures come from the host's own record: normal running
bottoms out near 34 GiB available (128 GiB minus about 30 GiB for other programs
minus the full 64 GiB share), the healthy host's largest swap-out rise was 4,148
pages over 33 minutes, and the kernel's own kill reports showed 39 and 27.6 GiB
available while it killed processes, so swap-outs, not the level, are the main
kill signal. Between blocks, `runaway_guard.sh` ends any single process of the
captain's user over 32 GiB ("Each launch" item 6).

## Records and closeout

**Locations.** Everything the run writes about itself is private and stays
outside the tracked tree ([[runtime]] "Private state and durable work"): outside
the clone, in the captain's folder holding `ledger/`, `commissions/` (the top
admiral's only) and `receipts/`, with one receipt per node and its capture
folder, one per merge and push, and a closeout; the runaway guard's log,
`ledger/runaway_guard.log`, is part of the records. Node runtime stays in the
clone's `.fractal/` and on the local node branches. Nothing cites a session
scratch location. The captain's folder never sits under the clone, because
`remove_clone.sh` removes the clone whole and the records outlive it; only node
runtime lives inside the clone.

**Receipt contract.** Candidate commit and tree; the fork commit; the engine's
and the installed wiki package's revisions and dirty state at the receipt's
start; station and template ref; the exact `fractal node init` command with
every flag; the commission path and line count; node name and branch; tree-wide
run ids; the pre-start inspection; start and end UTC; the steps that ran with
observed agent, model, effort and end status (`served_model_reader.py` reads a
pinned Claude step's served model from the harness transcripts); cost spent and
remaining per run; the end reason; the observation checklist with a result per
line; defects, decisive or not; the verdict per behavior; and the retained
files. The first occurrence of any behavior the readiness acceptance did not
establish is recorded verbatim.

**Hygiene.** Hand-captured logs pass through `filter_log.py` before they are
kept: the clone path becomes `<clone>`, the captain's folder `<captain folder>`,
any other checkout beside the clone `<other worktree>`, the home directory `~`,
and the committer address and the login account name their placeholders, every
pattern derived from the arguments and the environment; tool-written JSON is
kept as written. People appear by role and model only. A receipt is private run
state, so it may name a subject by its commit; anything that enters the tracked
tree names it by path and date under the root `AGENTS.md` binding conventions. A
recursive search for the account name, the home path and the committer address
over the captain's folder is the closing check of every receipt.

**Closeout and post-run intake.** The captain is the closeout and post-run
intake owner for the root node and for returns that arrive after a parent's last
intake point; a parent owns its children's intake while it runs. The duties are
those of [[operations]] "Drain and closeout", with
`fractal node start <node> --continue --drain --max-cost=<cap>` as the explicit
drain. The closeout record carries the totals per node and run and the grand
total against the cap with headroom, the preflights excluded and said so, the
statement that every figure is an estimate and no provider reading was taken,
the verdict per node, the decisive defects, the findings in three classes (the
corpus and campaign files, the wiki tooling, the engine), the engine bytes
rechecked against the accepted commit plus the run's recorded hotfixes, the
nodes stopped or retired, and the clone's disposition. The clone is long-lived
across waves; `remove_clone.sh` runs only when the maintainer retires it, after
every batch is pushed and every receipt folder is complete. Before the captain
leaves, the runaway guard is ended by its stop file, the idle list prints `[]`
and the classifier shows no live row.

**The closeout evidence run.** After the tree has stopped, the idle list
printing `[]` and the classifier showing no live row, and after the last
landings are merged, take the Lean host reading and run the complete evidence
set once more from the clone with `--lean`: the command of "Before the first
launch" with a fresh stamp, into the same `receipts/evidence/` folder. Its
summary line and the disposition of each FAIL or STOPPED program enter the
closeout record, and a FAIL on a claim's evidence goes to the maintainer with
the card record it calls for. The last wave's `evidence_loop.sh` has ended by
then; no `--lean` run starts while any node runs.

**Where things go.** Mathematics, evidence, source records and their generated
views reach the repository through validated merges, never by hand from the
captain's folder. Reusable operating guidance discovered by the run goes to
`campaign/guides/` or a station as a proposed change through an ordinary lane,
mirrored where the surface is shared; repository conventions go to `docs/` by
the same route.

## Landing

1. **Node delivery.** A node's checked product is one `fractal commit` under its
   lint hook, then `fractal node finish` ([[operations]] "The ordinary operating
   chain"). The loop's iteration-end automatic commit also leaves a frozen
   candidate on the node branch; intake treats it as unhooked and runs the
   battery before taking it.

2. **Parent intake.** A parent takes settled, committed child returns at
   INTEGRATE or a continuation's PREPARE by the private intake procedure of
   [[runtime]] "Private upstream and child integration", never waiting for or
   re-arming a child; the imported child seed `.fractal/<child>/` on the
   parent's branch is recorded, not a defect.

3. **Merge to the clone's `main`.** For every root whose work is accepted, from
   the clone on `main` with no model:

   ```sh
   bash campaign/scripts/ops/run_merge.sh <node> <clone> <receipt dir> <station>
   ```

   It takes the Lean host reading, reads the census of live nodes, runs
   `fractal node merge <node> --validate=campaign/stations/<station>/scripts/validate.sh`
   through the clean-environment wrapper, and inspects the squash: only the
   intended corpus files, no private runtime path, no child seed on `main`, the
   destination's `.fractal/` holding `main` and the tracked `.settings.json`
   only, the merge-back commit on the node branch, and the clone's receipt
   naming `HEAD:lean` ([[runtime]] "Integrate a durable contribution"). The
   harness's message is the generic `merge <node>`; amend the owned, unpushed
   squash with a descriptive summary after confirming the tree is unchanged,
   ending at the co-author trailer with no session identifier and no tool
   footer. The amend retires the node, because the merge recorded the squash it
   created as the node branch's merge base and the amend replaced that commit.

4. **Push in batches.** Landings reach the remote in batches, not a push per
   landing, at the end of each wave of merges and at least once a day when
   unpushed merges exist, each push a checkpoint report:

   ```sh
   bash campaign/scripts/ops/push_landing.sh <clone> <receipt dir>
   ```

   It requires a clean tree, fetches, refuses unless the remote's `main` is an
   ancestor of the clone's (a fast-forward), scans every commit of the batch for
   private run material and generic or footer-bearing messages, records the
   batch list and pushes with the explicit refspec; the clone's pre-push hook
   runs the publication guard and the Git LFS upload at that push. The first
   batch carries the setup commit, so the clone's `main` and the remote's stay
   one history, under the campaign's launch authorization; the setup commit
   itself is not publication authority ([[commissioning]]). When the remote's
   `main` has moved, do not rebase or merge the clone's `main` by hand during a
   run and never land a merge commit on the public `main`: follow [[runtime]]
   "Transfer from an independent campaign repository" at a wave boundary,
   cherry-picking each unpushed commit without committing onto a branch at the
   remote's `main`, inspecting the whole staged change, running `validate.sh` on
   that destination and committing with the squash's descriptive summary; then
   push that branch to `main` and move the clone's `main` to the pushed tip,
   which the boundary allows because every node branch is merged and retired and
   `git diff --stat` between the two shows nothing. The receipt keeps the
   launch-side squash hashes, the pushed destination hash, any accepted
   difference and the validation results.

5. **The main checkout pulled by hand.** After a push, the repository's working
   checkout is fast-forwarded with `git pull --ff-only` only when its
   `git status --porcelain` is empty; otherwise the pull waits and the
   checkpoint report says so, because nothing touches another author's staging
   area. The pull is a hand step outside any script.

6. **Records of a landing.** One receipt per landing with the merge log, the
   squash inspection, the batch list and the pull time.

## Operator scripts

The scripts live under `campaign/scripts/ops/`; their `README.md` lists each
one's arguments and exit codes. Every script takes its paths as arguments or
from the environment and derives the rest from the clone it is run from; every
script that keeps a log prints `date -u` lines. A stale copy elsewhere is not
the campaign's tooling.

| Script                   | Purpose                                                                                                     |
| ------------------------ | ----------------------------------------------------------------------------------------------------------- |
| `classify_processes.py`  | The idle test: classify the process table by executable and the loop's subcommand.                          |
| `memory_reading.sh`      | The memory reading: available memory, swap in use and swap-outs, no thresholds.                             |
| `host_reading.sh`        | The host reading at the launch or the Lean thresholds.                                                      |
| `preconditions.sh`       | The per-launch block: classifier, idle list, host reading, identities, `Malloc*` variables.                 |
| `launch_clean.sh`        | Run a command with the `Malloc*` variables removed from its environment.                                    |
| `record_cmd.sh`          | Run one Fractal command from the clone through the wrapper and log it with every flag.                      |
| `inspect_node.sh`        | The pre-start inspection; exit 6 refuses a launch on a Lean receipt mismatch.                               |
| `chain_check.py`         | The pre-start chain check; exit 7 refuses a launch that breaks a station rule.                              |
| `footprints.sh`          | Every process's footprint from `top`'s MEM column; `--worktrees` adds its node worktree.                    |
| `share_check.sh`         | The share check before a child launch; exit 1 refuses when the tree would leave the share.                  |
| `liveness.sh`            | One liveness block for a root and its subtree: each node's footprint and the tree total.                    |
| `liveness_loop.sh`       | The liveness loop until the root and its subtree have ended.                                                |
| `evidence_pass.sh`       | One daily evidence pass in a fresh worktree of `main`; exit 4 is a second skip in a row.                    |
| `evidence_loop.sh`       | The evidence loop, one pass a day until the root and its subtree have ended.                                |
| `runaway_guard.sh`       | The runaway guard, one per log: TERM, then KILL, for this user's processes over 32 GiB.                     |
| `watch_main_end.sh`      | Poll the activity rows and run `main_capture.sh` once when the main step ends.                              |
| `main_capture.sh`        | One-shot copy of a worktree's status, diff, untracked corpus files and `frontier.md`.                       |
| `end_records.sh`         | The run-end records, with the preflight token count for the ledger.                                         |
| `ledger_row.py`          | Append a ledger row and a JSON event before the paid command.                                               |
| `cap_check.py`           | The arming rule, the launch stop and the reserve floor.                                                     |
| `run_merge.sh`           | The validated merge and squash inspection; exit 4 on a second compile, 6 on a stale receipt.                |
| `push_landing.sh`        | The batch push; exit 5 when the remote's `main` moved and the transfer applies.                             |
| `filter_log.py`          | Path and name hygiene of a captured log, every pattern derived.                                             |
| `sample_lean_count.sh`   | Sample the Lean process count, the free pages, the available memory and the swap in use while a build runs. |
| `served_model_reader.py` | The served model, effort and turn counts of a node's Claude steps from the transcripts.                     |
| `remove_clone.sh`        | Retire the campaign clone when told to, refusing on a dirty tree or unpushed landings.                      |
