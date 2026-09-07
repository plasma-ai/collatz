# engineer

Build or execute a specified computational product: a reusable tool, exact
search or finite census, certificate/checker pair, evidence harness, or bounded
production job. Engineer owns algorithm design as well as reliable execution.
Ordinary construction has no independent-verification entrance requirement.
Select crew or scout for computation within an evolving mathematical attack;
select shipwright for a faithful kernel deliverable, including any generators
and optimization that deliverable needs. Language does not set the boundary.

Supply one `commission` string in a private TOML values file. See
[station inputs](../README.md), [role selection](../../guides/stations.md), and
[commissioning](../../guides/commissioning.md). Supply the actual product or
execution, consumer, reachable inputs, authority, resources, and acceptance
condition. The source owns the reusable specification and checking duties.
Execution-only recipes require an existing exact contract and supplied tool;
the surviving steps assess them directly.

The complete ordered source chain is:

| File | Owner and context | Work |
| --- | --- | --- |
| `steps/00-PREPARE.md` | Astra max, continuous | Recovery, authority, inputs, current delta. |
| `steps/01-SPECIFY.md` | Astra max, continuous | Domain, arithmetic, consumer, coverage, and acceptance. |
| `steps/02-PLAN.md` | Fable xhigh, continuous | Advice on consequential design choices. |
| `steps/03-BUILD.md` | Astra max, continuous | Algorithms, tools, certificates, and exact checkers. |
| `steps/04-INTEGRATE.md` | Astra max, continuous | Eligible returns and actual interface composition. |
| `steps/05-EXERCISE.md` | Astra max, continuous | Consumer and failure checks, applicable pilot or short full execution. |
| `steps/06-RUN.md` | Astra max, continuous | Separately material production computation. |
| `steps/07-CHALLENGE.md` | Astra max, detached | Coverage, arithmetic, witness, and inference challenge. |
| `steps/08-REVISE.md` | Astra max, continuous | Substantive repair and checks of final changed work. |
| `steps/09-COMMIT.md` | Astra max, continuous | Checked authorized commit or private handoff. |

Node defaults are Codex `gpt-6-astra` at `max`, continuous context, `sync: false`,
and zero child allowances. A node model override changes inherited steps,
including CHALLENGE, but not PLAN's explicit `claude` / `claude-fable-5-1` /
`xhigh` route. PLAN inherits continuous context and uses a Claude session separate
from Astra's; CHALLENGE remains detached on the inherited model. Each new
iteration starts fresh sessions, so private notes preserve needed continuity.
Confirm actual served-model availability during preflight.
Detached context and author checks confer no independent tier. Neither sharing
the product nor completing a run triggers an automatic audit.

PLAN writes `$NODE_DIR/tmp/plan.md`; CHALLENGE writes
`$NODE_DIR/tmp/challenge.md`, with current `$ITER_REF`, question, input identity,
paths, and complete/partial status. Each reads the repository guidance listed
in `NODE.md` from its own worktree and the actual current artifacts; another
agent's conversation is not inherited. Both phases are advisory only, limited
to the named note and necessary private scratch; they cannot mutate the
product, steer, delegate, commit, or communicate for the owner.
The next substantive owner assesses applicable advice and then works. Fable
failure exhaustion may stop the iteration tail and force-save; there is no
automatic same-iteration Astra fallback. Repair or prune at a fully stopped
boundary while preserving partial work and unresolved findings.

Start from the full source. The following cuts are supported before launch or
at a fully stopped boundary, without editing downstream steps or putting
workflow duties into the commission. PREPARE and COMMIT always remain; these
recipes retain EXERCISE and REVISE. Never exclude NODE, config, hooks, or an
entire deployment surface. Inspect actual deployed steps; arbitrary subsets
are not promised safe.

| Remove when | Exact repeatable argument |
| --- | --- |
| An existing exact contract supplies the actual domain, inputs, consumer, and acceptance semantics; EXERCISE validates it. | `--exclude=steps/01-SPECIFY.md` |
| Design is settled or advice would add little. | `--exclude=steps/02-PLAN.md` |
| The supplied tool already implements the requested contract; EXERCISE checks applicability. | `--exclude=steps/03-BUILD.md` |
| No existing or allowed children and no outstanding return obligations. | `--exclude=steps/04-INTEGRATE.md` |
| No separate material production run is needed; EXERCISE executes any full scoped check required for delivery. | `--exclude=steps/06-RUN.md` |
| Separate challenge adds no useful scrutiny; ordinary checks and prior objections remain in REVISE. | `--exclude=steps/07-CHALLENGE.md` |

Concrete leaf recipes, appended to the authorized init command:

- **API-only repair, such as an exact enclosure tool:** PREPARE → SPECIFY →
  BUILD → EXERCISE → REVISE → COMMIT. Actual callers, boundary behavior, and
  cap failures remain part of EXERCISE; no production job is required.

  ```sh
  --exclude=steps/02-PLAN.md \
  --exclude=steps/04-INTEGRATE.md \
  --exclude=steps/06-RUN.md \
  --exclude=steps/07-CHALLENGE.md
  ```

- **Supplied tool and exact contract for a production census:** PREPARE →
  EXERCISE → RUN → REVISE → COMMIT. EXERCISE checks input identity, coverage,
  witness and exhaustion semantics, actual consumers, resources, and the
  applicable pilot before RUN.

  ```sh
  --exclude=steps/01-SPECIFY.md \
  --exclude=steps/02-PLAN.md \
  --exclude=steps/03-BUILD.md \
  --exclude=steps/04-INTEGRATE.md \
  --exclude=steps/07-CHALLENGE.md
  ```

- **Supplied short certificate check, such as an L432-style replay:** PREPARE →
  EXERCISE → REVISE → COMMIT. EXERCISE runs the actual full scoped checker on
  retained inputs; quick-only coverage and cached success are insufficient.
  There is no fictional build, pilot campaign, or repeated discovery search.

  ```sh
  --exclude=steps/01-SPECIFY.md \
  --exclude=steps/02-PLAN.md \
  --exclude=steps/03-BUILD.md \
  --exclude=steps/04-INTEGRATE.md \
  --exclude=steps/06-RUN.md \
  --exclude=steps/07-CHALLENGE.md
  ```

- **New census with material production work:** PREPARE → SPECIFY → PLAN →
  BUILD → EXERCISE → RUN → CHALLENGE → REVISE → COMMIT. Algorithm design,
  consumer checks, coverage accounting, pilot validity, and final correction
  all remain with one owner.

  ```sh
  --exclude=steps/04-INTEGRATE.md
  ```

All recipes preserve exact inputs and useful witnesses, honest finite scope and
any consumed reduction, affected checks after repairs, and the authorized local
`fractal commit "<summary>"` or permitted private handoff. See the
[evidence contract](../../../wiki/anatomy.md#evidence). Runtime completion alone
is not checked or integrated completion; late returns still need an owner.
