# librarian

Make a bounded body of literature usable: inventory the relevant holdings,
acquire permitted primary text, extract complete source statements, and connect
canonical results to their actual consumers. The product is a frozen author
candidate with precise source and version provenance, reading coverage, access
limitations, and consumer links for the parent's independent review. It is not
a new mathematical attack or a general scientific audit.

Supply one literal `commission` string through a private TOML values file (see
[station inputs](../README.md) and
[commissioning](../../guides/commissioning.md)). Name the source list or bounded
search, permitted acquisition and any public-release scope, consumer and write
scope, expected coverage, parent contact and delivery surface, commit authority,
and actual resources. A node that needs a scope clarification writes it to the
parent's inbox with `fractal radio send --parent` and continues or stops with a
stated limitation; no user-input tool is answered in a headless run. The
template's only default is `work_timeout = "6h"`. Holdings follow the policy in
[the library index](../../../collatz/library/_index.md).

## Steps

| Step | Runs as | Ceiling | Module | Keep when | Exclude |
| --- | --- | --- | --- | --- | --- |
| `steps/00-PREPARE.md` | Astra high, node session | node | core | always | |
| `steps/01-INVENTORY.md` | Astra high, node session | work_timeout | core | always | |
| `steps/02-EXTRACT.md` | Astra high, node session | work_timeout | core | always | |
| `steps/03-INTEGRATE.md` | Astra high, node session | work_timeout | core | always | |
| `steps/04-COMMIT.md` | Astra high, node session | node | core | always | |

All five steps always run; there are no optional modules or exclusion flags.
INVENTORY includes authorized source acquisition and explicit provenance;
EXTRACT owns full hypotheses, definitions, dependencies, source locations, and
read coverage. INTEGRATE composes library pages and consumer links, so it
remains core for this leaf. COMMIT checks and freezes an author candidate; a
private handoff can complete without a project commit when so commissioned.

The node ceiling is the preset `step_timeout = "2h"` or its actual
`--step-timeout` override; it applies to PREPARE and COMMIT. INVENTORY,
EXTRACT, and INTEGRATE use `work_timeout`, which replaces the node ceiling.
The default chain sums to 22h: three 6h work ceilings and two 2h node ceilings.
These are possible ceilings, not expected runtimes or grants; run and iteration
deadlines still apply, and a step reaching its ceiling fails. The separate
review and parent integration require their own authorized allowance.

## Routing

The node preset is Codex `gpt-6-astra` at `max`, continuous,
`sync: false`, with every child cap zero. All five ordinary steps explicitly
set `effort: high` and share the same Codex session within an iteration.
Their step effort overrides the node's `max` preset and any node `--effort`
flag. Retain this Astra author route; there are no Fable steps, detached author
challenges, or independent reviewers in the chain. A stronger independent
statement-fidelity examination runs in a separate Astra/max Surveyor
commissioned by the parent.

Both agent configurations are retained to prevent accidental inheritance of a
parent's instruction overrides. `agents/codex/config.toml` keeps the native
Codex harness instructions; `agents/claude/settings.json` supplies only
permissions, thinking, memory, and environment settings and pins no model or
effort. Its presence does not add a Claude step. Inspect resolved dispatch
before attributing work to the configured route.

## Recipes

Every recipe keeps PREPARE, INVENTORY, EXTRACT, INTEGRATE, COMMIT with no
selection flags. Size the source set and actual allowances under
[commissioning](../../guides/commissioning.md); the complete default author
chain has a possible 22h sum.

**Source packet and consumer readiness.** Commission a bounded set of primary
sources, named consumer pages, and the exact statements needed. INVENTORY
locates existing canonical homes and obtains permitted missing text; EXTRACT
records the complete statements; INTEGRATE reconciles the selected consumers
and reading routes; COMMIT freezes the review subject. No `--exclude` flags.

**Access and extraction gaps.** Commission specified unread cards or missing
holdings with an explicit completion condition for access failures. Reachable
statements receive the same extraction and integration checks. An inaccessible
source receives its public reference, inspected coverage, access limitation,
and remaining obligation; it stays unread. EXTRACT and INTEGRATE still reconcile
those facts without inventing missing text. If the commission requires that
missing extraction, report partial delivery rather than completion. No
`--exclude` flags.

**Bounded author repair after independent findings.** The parent supplies the
frozen candidate, exact findings, permitted repair surface, and next review
owner. PREPARE identifies the subject; INVENTORY rechecks affected source
identities; EXTRACT and INTEGRATE correct only the authorized product and repeat
affected author comparisons; COMMIT freezes a new candidate. Unchanged sources
need no new acquisition. Earlier review is not retargeted to the correction.
No `--exclude` flags.

For a smaller assignment, these optional ceiling values make the possible sum
14h while retaining all five steps at high effort:

```sh
--set 'work_timeout="4h"' --step-timeout=1h
```

## Launch notes

From the intended campaign checkout, initialize Fractal if needed and latch
local operation; inspect an existing setup before changing it:

```sh
fractal init --agent codex
fractal node config set local=true clone_dirs=lean/.lake
fractal node config get local
```

Commit the inspected setup baseline under
[runtime](../../guides/runtime.md) before children fork. Render without
starting. Replace `TASK`, `REF`, and resource placeholders with
the authorized name, committed template revision, and actual limits. The private
values file contains the full authorized assignment:

```sh
fractal node init TASK \
  --template=campaign/stations/librarian@REF \
  --values=tmp/commission.toml \
  --local --no-sync \
  --max-cost=CAP --reserve-budget=RESERVE \
  --max-iters=ITERATIONS --timeout=RUN_LIMIT \
  --max-depth=0 --max-children=0 --max-descendants=0
```

Inspect the rendered charter, complete five-step inventory, actual step effort
and timeout values, node and both agent configs, repository guidance revision,
and real scripts. Run `fractal node diff NODE` using init's returned name.
These examples grant no launch authority; follow
[commissioning](../../guides/commissioning.md) for preflight and supervised
start and [runtime](../../guides/runtime.md) for private operation. No child
launch belongs inside this station.

The setup and check scripts use the real repository environment. `setup.sh`
syncs `.venv/` with the test, lint, and type groups and checks launch tools and
Lean-cache readiness. It checks local Git LFS availability without installing or
hydrating objects. INVENTORY distinguishes LFS pointers from readable source
bytes and requests only authorized, scoped acquisition. `lint.sh` checks
`campaign/guides/` with wiki update in check mode and wiki lint, then runs
`uv run --no-sync collatz gate --path . --lean-if-changed --strict`, forwarding
extra arguments to the gate. `test.sh` delegates to that lint hook without a
commit. `validate.sh` runs
`uv run --no-sync collatz gate --path . --lean --strict`, the full battery, for
parent integration. Mechanical success does not establish statement fidelity or
verify a source proof; author comparisons must apply to the final bytes after
any hook rewrites.

The parent follows the
[fidelity handoff](../../guides/commissioning.md#librarian-fidelity-handoff).
