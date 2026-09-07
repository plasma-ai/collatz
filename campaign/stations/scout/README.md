# scout

Discover, probe, and synthesize directions that could change a mathematical
research decision. Choose scout when the route or source application is still
being discovered; choose crew for a sustained attack with an established
working target. Scout can develop an editable sketch as a lead matures, use
ordinary computation or exploratory Lean, and deliver a useful obstruction as
well as a promising route.

Supply one `commission` string in a private TOML values file. See
[station inputs](../README.md), [role selection](../../guides/stations.md), and
[commissioning](../../guides/commissioning.md). The commission supplies the
actual target, scope, resources, delegation and commit authority, and required
result. It is not a reusable template default.

The complete chain is:

| Ordered file | Model and context |
| --- | --- |
| `00-PREPARE.md` | Inherited Codex / gpt-6-astra / max, continuous |
| `01-PLAN.md` | Claude / claude-fable-5-1 / xhigh, continuous adviser |
| `02-SURVEY.md` | Inherited Astra, continuous |
| `03-PROBE.md` | Inherited Astra, continuous |
| `04-INTEGRATE.md` | Inherited Astra, continuous |
| `05-CHALLENGE.md` | Claude / claude-fable-5-1 / xhigh, continuous adviser |
| `06-SYNTHESIZE.md` | Inherited Astra, continuous |
| `07-COMMIT.md` | Inherited Astra, continuous |

The substantive steps inherit node routing. A node model override changes those
inherited steps, not the explicit Fable routes. The preset disables sync and
permits no descendants until the parent supplies an authorized allowance. A
separate context or model does not establish independent verification.

PREPARE leaves a short current frontier and delta privately. PLAN and CHALLENGE
inherit continuous context and share one Claude session within each iteration,
separate from Astra's. A new iteration starts fresh sessions, so retain needed
continuity in private notes. On first entry Fable reads the repository guidance
listed in `NODE.md` from its own worktree, then the commission, current
artifacts, and relevant private continuation. CHALLENGE rereads actual artifacts
after Astra's work; its conversation is not inherited. Both phases are advisory
only and write `$NODE_DIR/tmp/plan.md` or `$NODE_DIR/tmp/challenge.md` and
necessary private scratch. The header identifies `$ITER_REF`, question, relevant
input identity (including dirty bytes where relevant), artifact paths, and complete or partial
status. SURVEY or SYNTHESIZE checks applicability, accepts, repairs, or rejects
material findings with reasons, and does the work. No obligatory new plan,
criticism, or fixed report form is imposed.

Check actual served-model availability at preflight; valid source routing does
not prove availability. An exhausted Fable failure stops the remaining
iteration tail and may force-save. It does not automatically fall through to
Astra. The parent preserves partial work and repairs or prunes at a fully
stopped boundary before continuation.

## Supported pruning

Apply only the task-appropriate exclusions below before launch or at a fully
stopped boundary, then inspect the full deployed inventory. These are exact,
repeatable `--exclude` arguments to append to the normal `fractal node init`
command in [commissioning](../../guides/commissioning.md). No downstream prompt
rewriting or pasted workflow duties in the commission is needed. Retain
PREPARE and COMMIT, plus all NODE, config, agent, and hook surfaces. These
recipes do not promise that arbitrary subsets work.

| Remove | Remove when |
| --- | --- |
| `steps/01-PLAN.md` | The question and next investigation are already sufficiently specified. |
| `steps/03-PROBE.md` | Source reading and analytic development can answer the commission without a separate diagnostic. |
| `steps/04-INTEGRATE.md` | There are no existing or allowed children and no outstanding return obligations. |
| `steps/05-CHALLENGE.md` | Additional internal criticism is not useful for this bounded assignment; author checks remain. |

A source-only leaf retains
`PREPARE → SURVEY → SYNTHESIZE → COMMIT`:

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-PROBE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md
```

A prescribed diagnostic leaf retains
`PREPARE → SURVEY → PROBE → SYNTHESIZE → COMMIT`. SURVEY briefly checks the
supplied inputs and diagnostic's applicability:

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md
```

A leaf benefiting from both advisers retains
`PREPARE → PLAN → SURVEY → PROBE → CHALLENGE → SYNTHESIZE → COMMIT`:

```sh
--exclude=steps/04-INTEGRATE.md
```

A source survey with both advisers retains
`PREPARE → PLAN → SURVEY → CHALLENGE → SYNTHESIZE → COMMIT`:

```sh
--exclude=steps/03-PROBE.md \
--exclude=steps/04-INTEGRATE.md
```

Omitting an adviser does not require a new advice file and does not erase prior
unresolved objections. SYNTHESIZE develops and checks the actual result from
the retained artifacts; no missing experiment or child report is presumed.
COMMIT checks the final scope and evidence, invokes authorized local
`fractal commit "<summary>"` for project changes, and inspects the result and
hook rewrites. A private-only commission receives its permitted handoff. Finish
requires the actual deliverable and necessary child disposition; the parent or
operator observes completion and handles any returns arriving after the final
seat.
