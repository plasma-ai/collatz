# shipwright

Build a faithful kernel construction of an independently examined mathematical
argument. Shipwright owns its supporting generators, certificates, exact
prechecks, and algorithm or evaluator optimization; a mixed Python/Lean product
does not require two nodes. Select engineer when the deliverable is a specified
computational instrument or execution, and crew or scout for an evolving
mathematical attack, including early Lean discovery.

Supply one `commission` string in a private TOML values file. See
[station inputs](../README.md), [role selection](../../guides/stations.md), and
[commissioning](../../guides/commissioning.md). Supply the actual argument,
independent assessment and its scope, reachable inputs, promised kernel scope,
authority, resources, and completion condition. Readiness depends on examination
of the actual argument, not `tier >= 1` metadata. Conditional arguments retain
their assumptions; a review of one premise does not cover a surrounding proof.
A scope mismatch is surfaced without launching an automatic review queue.

The complete ordered source chain is:

| File | Owner and context | Work |
| --- | --- | --- |
| `steps/00-PREPARE.md` | Astra max, continuous | Recovery, authority, examined subject, current delta. |
| `steps/01-TRANSLATE.md` | Astra max, continuous | Clause correspondence and formal interfaces. |
| `steps/02-PLAN.md` | Fable xhigh, continuous | Advice on consequential construction choices. |
| `steps/03-FORMALIZE.md` | Astra max, continuous | Faithful proof and supporting computation. |
| `steps/04-INTEGRATE.md` | Astra max, continuous | Eligible returns and mathematical composition. |
| `steps/05-CHALLENGE.md` | Astra max, detached | Construction and fidelity challenge. |
| `steps/06-REVISE.md` | Astra max, continuous | Substantive repair, final author fidelity, build and audit. |
| `steps/07-COMMIT.md` | Astra max, continuous | Checked authorized commit or private handoff. |

Node defaults are Codex `gpt-6-astra` at `max`, continuous context, `sync: false`,
and zero child allowances. A node model override changes inherited steps,
including CHALLENGE, but not PLAN's explicit `claude` / `claude-fable-5-1` /
`xhigh` route. PLAN inherits continuous context and uses a Claude session separate
from Astra's; CHALLENGE remains detached on the inherited model. Each new
iteration starts fresh sessions, so private notes preserve needed continuity.
Confirm actual served-model availability during preflight.
Detached context is not independent verification. Author correspondence checks
do not confer tier 2; the separate whole-statement fidelity warrant remains
required for that standing.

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
workflow duties into the commission. PREPARE and COMMIT always remain, and these
recipes retain REVISE's final construction and checking duties. Never exclude
NODE, config, hooks, or an entire deployment surface. Inspect the actual
deployed inventory; arbitrary subsets are not promised safe.

| Remove when | Exact repeatable argument |
| --- | --- |
| Supplied correspondence already identifies the commissioned clauses and interfaces; FORMALIZE validates it. | `--exclude=steps/01-TRANSLATE.md` |
| Construction choices are settled or advice would add little. | `--exclude=steps/02-PLAN.md` |
| No existing or allowed children and no outstanding return obligations. | `--exclude=steps/04-INTEGRATE.md` |
| Separate challenge adds no useful scrutiny; ordinary author checks and prior objections remain in REVISE. | `--exclude=steps/05-CHALLENGE.md` |

Concrete leaf recipes, appended to the authorized init command:

- **Short supplied-correspondence lemma:** PREPARE → FORMALIZE → REVISE → COMMIT.
  FORMALIZE checks the supplied correspondence itself; no translation or advice
  file is assumed.

  ```sh
  --exclude=steps/01-TRANSLATE.md \
  --exclude=steps/02-PLAN.md \
  --exclude=steps/04-INTEGRATE.md \
  --exclude=steps/05-CHALLENGE.md
  ```

- **Settled proof needing explicit clause translation:** PREPARE → TRANSLATE →
  FORMALIZE → REVISE → COMMIT. Useful for a small supplied argument whose exact
  formal interfaces still need stating.

  ```sh
  --exclude=steps/02-PLAN.md \
  --exclude=steps/04-INTEGRATE.md \
  --exclude=steps/05-CHALLENGE.md
  ```

- **Mixed certificate and kernel construction, as in an L261-style extension:**
  PREPARE → TRANSLATE → PLAN → FORMALIZE → CHALLENGE → REVISE → COMMIT.
  One owner builds the generators, proves evaluator equivalence, retains exact
  inputs, and reconciles finite Python and kernel coverage with the claim.

  ```sh
  --exclude=steps/04-INTEGRATE.md
  ```

All recipes preserve final signature and definition inspection, full build and
axiom audit, affected evidence, manifest/dependency alignment, exact scope, and
the authorized local `fractal commit "<summary>"` or permitted private handoff.
Useful incomplete Lean stays outside accepted imports as required by
[Lean authoring](../../../wiki/lean_authoring.md). Runtime completion alone is
not checked or integrated completion; late returns still need an owner.
