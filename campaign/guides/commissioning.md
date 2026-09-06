---
name: commissioning
desc: |
  Start one useful assignment: choose a station, supply reachable inputs
  and authority, set limits, inspect the rendered node, and launch it.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# commissioning

A station supplies a complete operating chain. A commission supplies the actual
problem, authority, inputs, resources, and completion condition. Begin with one
leaf when one worker can do the job; use an [[stations|admiral]] when
coordination itself earns the effort. This guide commissions no work and
supplies no budget.

Choose among admiral, scout, crew, surveyor, shipwright, and engineer by the
commissioned product. Crew and scout can use early Lean and computation;
shipwright owns dedicated formalization of independently examined mathematics,
and engineer owns a specified computational product or execution. Their separate
recipes do not require splitting one useful assignment across nodes. Use the
[station contracts](../stations/README.md) for the exact sequence and cuts.

## Write the commission

Use concise prose that a cold worker can act on. Include:

- **Problem and value.** State the target, why the requested work matters, and
  the starting mathematical record. A sustained attack has an editable proof
  route; a scout may be seeking the first route. State whether each proposed
  implication is held, conditional, or open. Read [[research]] for the working
  method.
- **Authority and boundaries.** Supply the applicable user instruction and
  delegated discretion, the authored surfaces, and any prohibited actions.
  Separate source edit sites from generated views that must be checked.
  Publication and external communication require their applicable authority; a
  template is not a grant. Existing authorization remains valid for its task.
- **Inputs and product.** Name reachable files, exact subjects when frozen, the
  expected output, its consumer, and a checkable completion condition. Include
  necessary data and environment requirements. A path in the parent's private
  scratch is not a child input unless the child can read it.
- **Resources and contact.** Supply the whole-work allowance, time limits,
  reserves, permitted descendants, reporting route, and reasons to stop or
  escalate. Include evaluation, synthesis, integration, and closeout in the cost
  of delegated work. No node must infer a spending grant from an available slot.
- **Any opt-outs.** Start with the station's complete chain. Explain a material
  omission briefly and use its README's supported `--exclude` recipe. Both
  PREPARE and COMMIT stay; the surviving source already owns the omitted step's
  necessary duties, so do not paste a replacement workflow into the commission.
  The parent makes structural changes before launch or at a fully stopped
  boundary, under [[templates]].

An acceptance condition tests the mathematical question or usable artifact; it
does not reward a count of pages, claims, or audits. A bounded experiment can
complete with a precise negative result. Sustained work may continue through
many iterations without minting a claim in each. Revisit the commission when the
target or required resources materially change.

Read the selected [station's input contract](../stations/README.md) and keep
filled values in ignored `tmp/` or private external storage. Reusable examples
are inert. The ordinary input is a top-level TOML string:

```toml
commission = '''
The actual authorized problem, inputs, boundaries, resources, and completion
condition go here. This example authorizes nothing.
'''
```

The sole required template value is `commission`. Include specialized terms,
such as an independent [[verification|surveyor]]'s subject and allowed read set,
in that prose. Apply engine controls such as `--pin`, isolation flags, and
resource caps through their actual CLI or configuration fields as well.

## Check the environment

Use the dependencies and repository checks in [AGENTS](../../AGENTS.md). Install
a Fractal release or development checkout that supports this repository's Jinja
station contract. Check the executable actually invoked, its package location,
and the command interface before the first launch:

```sh
command -v fractal
python -c 'import fractal; print(fractal.__file__)'
fractal node init --help
fractal node reseed --help
fractal node merge --help
```

The `python` above must be the interpreter serving that executable. Resolve a
shim or differing environment before trusting the result. The required init
interface includes `--template`, `--values`, `--set`, and `--pin`; independent
review also uses `--blind`, `--sealed`, and `--no-sync`. The merge interface
must support the explicit `--validate` script used in [[runtime]] to gate the
actual destination before committing. A version string alone does not establish
compatibility. For an editable installation, record its revision and dirty state
privately. Recheck provenance after environment changes.

Activate the intended environment before starting a node. Station setup checks
the required commands on `PATH`; lint and test put the worktree's `tools/` on
`PYTHONPATH` before running the repository gate. Inspect that actual resolution.
Verify that mathematical checks import the tree under test, including a frozen
extraction, rather than a different editable checkout. Run the baseline
`tools gate --lean` before launching a new campaign; inspect any failure instead
of sending every child to rediscover it. A gate that did no required work is not
a successful baseline.

Inspect every retained step's effective agent, provider, model, effort, context,
instructions, tools, and configuration. Main attack and completion steps inherit
Astra max; explicit Fable PLAN, Crew FIRST_PASS, and research CHALLENGE steps
keep their own route when the node model is overridden. Fable steps share one
Claude session within the iteration; Astra uses a separate session. Surveyor
uses its isolated continuous node route; shipwright and engineer CHALLENGE are
detached and inherit the node route. Validate the deployed inventory rather than
inferring this from a station name.

Stations use native harness instructions plus explicit repository reading in
their charters and steps. Check that owners and advisers can read the applicable
documents from their own worktree, within any frozen read set. Inspect each
agent's deployed settings and applicable worktree/user settings; configuring
Codex does not configure Claude. Follow [[templates]] when moving away from a
custom base: a resumed session can retain its previous instructions. Confirm the
current `claude` / `claude-fable-5-1` / `xhigh` route, authentication, accepted
effort, tools, and loaded instructions in the actual launch environment. Inspect
available served-model evidence before attributing work to that model.
Successful source rendering and Astra startup do not establish Fable
availability: the loop's startup provider preflight covers the node's default
route, not every step override. Use only an authorized bounded availability
check; repair or prune an unavailable adviser before launch, and apply
[[operations]] if it fails live.

## Render and launch one leaf

These commands are a recipe, not an executable commission. Replace `TASK`,
`CAP`, `ITERATIONS`, `RUN_LIMIT`, `STEP_LIMIT`, and `RESERVE` with the
authorized name and limits. Use the fully qualified branch returned by init
wherever `NODE` appears. The station source must already be committed on the
fork branch; append `@REF` to the template path to select another committed
source explicitly.

From the intended campaign checkout, initialize Fractal if needed and latch
local operation before creating children:

```sh
fractal init --agent codex
fractal node config set local=true
fractal node config get local
```

Inspect an existing setup before changing it. Local mode keeps node commits
private and is inherited by children; [[runtime]] explains the publication
boundary. Then render the assignment without starting it:

```sh
fractal node init TASK \
  --template=campaign/stations/crew \
  --values=tmp/commission.toml \
  --local \
  --max-cost=CAP --reserve-budget=RESERVE \
  --max-iters=ITERATIONS --timeout=RUN_LIMIT --step-timeout=STEP_LIMIT \
  --max-depth=0 --max-children=0 --max-descendants=0
```

Prefer a new node for a new role or materially different contract. For a
compatible stopped-node refresh, follow [[templates]] and inspect its entire
deployed inventory: reseed does not delete obsolete extra steps, and a recorded
selection can omit a required new producer. Preserve predecessor returns and
unfinished obligations before changing the operating chain.

Choose time limits that permit the planned mathematical work and its checks. The
tightest run, iteration, and step deadline wins. A timeout bounds hangs; it is
not a demand for a short proof attempt. Price reserve from actual filing and
integration work, including unfinished useful results. Each launch arms a
per-run cost cap; authorized campaign totals and restart accounting remain
private responsibilities of the parent.

Fractal's run total already includes its descendant runs; count their spend
once. Codex costs are token-price estimates, and an invocation can overshoot the
remaining cap before its usage settles. Startup model-acceptance probes run
outside the step ledger, so include them separately in campaign accounting,
including repeated probes. Leave headroom for delayed usage and those extra
costs. Resolve warnings about unpriced steps before relying on the displayed
balance: their unknown costs are excluded from its sum. Distinguish these
estimates from actual provider billing.

Use init's returned locations to inspect the node's `NODE.md`, `config.json`,
`_template.toml`, complete `steps/` inventory, scripts, and agent instructions.
Check the task against the user instruction, every input's reachability, actual
caps and locality, required repository reading, and the final product expected
by the consumer. Reading material comes from the child's repository, which can
differ from a template selected with `@REF`; inspect both source revisions and
confirm that the effective agent config retains native instructions. Run the
station's real preflight and inspect:

```sh
fractal node diff NODE
```

Exit 0 means the recorded template outputs match, 1 means drift, and 2 means a
command error. Diff does not judge mission meaning, unexpected extra files, or
changes to referenced repository guidance. Do not launch with unresolved scope
conflicts, omitted inputs, an unavailable required skill, or gates that silently
skip commissioned work. A full check is not implemented as `quick || full`: a
successful quick run would skip the full one.

With supervision ready, start and observe the node:

```sh
fractal node start NODE
fractal node status NODE
fractal node list --all --json
```

For a headless launch, replace the start line with
`fractal node start NODE --headless`. This runs in a detached process group
without tmux; `--tmux` explicitly selects tmux instead.

For `start`, including `start --continue`, selection is: explicit flag, then
`FRACTAL_HEADLESS`, then the node's recorded backend (tmux initially). Without a
flag, the variable accepts only `true` (headless) or `false` (tmux),
case-insensitively; other values refuse the launch. Successful launches record
the choice: unsetting the variable does not reset a headless node to tmux.
Fractal exports the running node's backend to its agent seats, so child starts
inherit it unless overridden. `fractal node resume NODE` uses each paused node's
recorded backend, not the caller's environment.

A headless launch reports its `headless.log` path. Follow that file with
`tail -f`; it appends across launches. `fractal node attach NODE` cannot attach
to a headless node.

Confirm the actual process and first useful work, not only an active row. Follow
[[operations]] through interruption, review, finish, and integration. Successful
rendering is a preflight result; it is not evidence that a research run
occurred.

## Add a small fleet only when useful

Split work into necessary components, alternative routes, or narrow probes. Give
siblings disjoint authored surfaces and identify who reconciles shared
mathematics. A parent remains responsible for the target, child supervision, and
the integrated argument. It does not merely relay the mission downward.

The default leaf has no descendant allowance. A parent may explicitly grant
bounded autonomous probes, with their questions, allowances, output homes, and
intake owner. Reserve enough capacity to read and integrate returns before
launching the next wave. A child that supplies an artifact its parent never
reads has not completed useful delegation. Scout scope can end after a useful
survey; every manager need not maintain a permanent scout.

Coordinate new claim IDs with maintainers before parallel allocation. Generated
ledgers and wiki navigation are regenerated from merged sources. A frozen
surveyor follows [[verification]] instead of ordinary parent synchronization.
Test a newly changed launch environment on one authorized assignment before
widening it; a documentation change alone does not authorize a paid canary.
