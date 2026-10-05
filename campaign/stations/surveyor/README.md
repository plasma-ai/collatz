# surveyor

Independently examine one frozen subject, or grade one frozen report, under a
single commission charged to refute rather than to agree. The product is a
complete report with its keeper evidence, frozen at the commissioned delivery
surface for the parent to adopt. The commission selects the required product:

- A stand-alone focused review answers its exact decision question under stated
  assumptions and awards no tier.
- Whole-statement verification attempts refutation under the complete neutral
  checklist and report contract; an eligible separate grader assesses its tier
  warrant.
- A kernel fidelity examination compares the statement with its named Lean
  declaration and axiom audit, distinguishing whole-statement coverage from a
  partial kernel warrant.
- Independent grading checks a frozen report, including reviewer eligibility,
  and records pass or void per claim.

These products use the same three steps. An author's checks or a research
station's internal challenge cannot establish independent verification. Read the
[verification standard](../../../wiki/verification.md) and its
[Fractal adapter](../../guides/verification.md) for eligibility, exact subjects,
source fidelity, grading, and durable evidence.

Supply one literal `commission` string through a private TOML values file (see
[station inputs](../README.md) and
[commissioning](../../guides/commissioning.md)); `--pin` supplies the other
required value. The only template default is `work_timeout = "6h"`, adjustable
under the commission with, for example, `--set 'work_timeout="4h"'`.

## Steps

| Step | Runs as | Ceiling | Module | Keep when | Exclude |
| --- | --- | --- | --- | --- | --- |
| `steps/00-PREPARE.md` | Astra, node session | node | core | always | |
| `steps/01-ATTACK.md` | Astra, node session | work_timeout | core | always | |
| `steps/02-COMMIT.md` | Astra, node session | node | core | always | |

Every step runs in the same isolated node session within an iteration. ATTACK
owns attack design, examination, required independent reproduction, the coherent
report, and exact keeper evidence. There are no optional modules or exclusion
flags. COMMIT checks and freezes the commissioned delivery, which may be a
private handoff with no Git commit.

The node ceiling is the preset `step_timeout` of 2h or its `--step-timeout`
override; it applies to PREPARE and COMMIT. ATTACK's `work_timeout` replaces it.
At the defaults, the three step ceilings sum to 10h. This is a possible sum,
not an expected runtime or a requirement to use the allowance; the run and
iteration deadlines still cap every step.

## Routing

The preset runs the whole node as Codex, `gpt-6-astra`, effort `max`, with
`sync: false` and every child cap at zero. No step pins another agent, so a
node `--model` or `--effort` flag moves every step, and a bounded examination
may launch with `--effort=high`. The sanctioned whole-node Fable alternative is
chosen when a reviewer from another model family is wanted:

```sh
--agent=claude --model=claude-fable-5-1 --effort=xhigh
```

`--effort=max` is the other level for that route. The bundle's
`agents/claude/settings.json` supplies the Claude permissions, thinking, and
environment for it and pins no model, so the flags above are the only place the
Fable route is set. Its deny rules refuse matching Bash command forms of `ps`,
`pgrep`, `pkill`, `killall`, `top`, and `htop` in the surveyor's Claude route,
including matching subcommands within pipelines. The charter governs equivalent
constructions; these Claude settings do not constrain other harnesses and do not
guarantee isolation. A different model does not establish independence.

Size step and total allowances under the cost guidance in
[commissioning](../../guides/commissioning.md).

## Recipes

**Independent examination or separate grading.** Keep PREPARE, ATTACK, COMMIT
for each commissioned product above: 10h possible at the default ceilings.
No selection flags are needed. From the intended campaign checkout, initialize
Fractal if needed and latch local operation; inspect an existing setup before
changing it:

```sh
fractal init --agent codex
fractal node config set local=true clone_dirs=lean/.lake
fractal node config get local
```

Commit the inspected setup baseline under [runtime](../../guides/runtime.md)
before children fork. Render without starting. Replace `TASK`, `REF`, `COMMIT`,
and the resource placeholders with the authorized name, committed template
revision, full frozen subject commit sha, and limits. The private values file
states that same subject revision and its exact read and write boundaries.

```sh
fractal node init TASK \
  --template=campaign/stations/surveyor@REF \
  --values=tmp/commission.toml \
  --pin=COMMIT --blind --sealed --no-sync \
  --local \
  --max-cost=CAP --reserve-budget=RESERVE \
  --max-iters=ITERATIONS --timeout=RUN_LIMIT
```

For a bounded Astra assignment, the following optional configuration flags lower
ATTACK to 4h, PREPARE and COMMIT to 1h each, and effort to high. The possible
ceiling sum becomes 6h with the same three steps:

```sh
--set 'work_timeout="4h"' --step-timeout=1h --effort=high
```

For Fable, append its complete route flags from Routing to the init command.
Inspect the rendered charter, pin, complete step inventory, config, scripts, and
both applicable agent and repository instructions before launch, and run
`fractal node diff NODE` using init's returned node name. These examples grant
no launch authority; [commissioning](../../guides/commissioning.md) owns
preflight, authorized limits, and supervised start.

## Launch notes

`--pin`, `--blind`, and `--sealed` are required. `--pin` fills the charter's
column-zero `pin:` line, which Fractal validates at init: the value must be a
commit sha that resolves, and init fails without it because the template gives
`pin` no default. The pin does not choose the worktree's checkout: the child
starts at its ordinary base, and PREPARE reads the commission's prepared
extraction, whose stated revision must match the pin. Check the commissioned
instruction and environment sources as well as the subject; template selection
does not select the child's repository guidance revision.

The preset already sets `sync: false` and zero child caps, so `--no-sync` only
makes the isolation explicit in the launch record. `--blind` and `--sealed`
remove channels only; the charter's read boundary applies through every tool.
`agents/codex/config.toml` turns Codex web search off without itself providing
isolation. General preparation, intake, and delivery procedures do not permit
upstream merges, message reads, child launches, broader reading, or gates
outside the commission's allowed set. Only its named narrow dependency-standing
read, permitted hooks, and commissioned delivery are available under the
[verification procedure](../../guides/verification.md).

Keep runtime and handoff private under [runtime](../../guides/runtime.md).
Before publication or a tier assertion, the parent preserves the exact report,
subject, keeper code, and required inputs in their durable homes; a private
node ref is not the evidence citation.
