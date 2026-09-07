# scout

Discover, probe, and synthesize directions that could change a mathematical
research decision: routes, constructions, source applications, and scoped
obstructions, with an editable sketch once a lead becomes an attack. Choose crew
for a sustained attack on an established target, surveyor for independent
examination, and engineer for a specified computational product.

Supply one literal `commission` string through a private TOML values file (see
[station inputs](../README.md) and
[commissioning](../../guides/commissioning.md)). The template's one default is
`work_timeout = "6h"`, the ceiling on the substantive steps; lower it at launch
with `--set 'work_timeout="4h"'`.

## Steps

| Step | Runs as | Ceiling | Module | Keep when | Exclude |
| --- | --- | --- | --- | --- | --- |
| `steps/00-PREPARE.md` | Astra, node session | node | core | always | |
| `steps/01-PLAN.md` | Fable xhigh, Claude session | node | optional | the next useful move is not already clear | `--exclude=steps/01-PLAN.md` |
| `steps/02-SURVEY.md` | Astra, node session | work_timeout | core | always | |
| `steps/03-PROBE.md` | Astra, node session | work_timeout | optional | a computation, search, or exploratory Lean could decide the question | `--exclude=steps/03-PROBE.md` |
| `steps/04-INTEGRATE.md` | Astra, node session | node | optional | children exist, are permitted, or returns are pending | `--exclude=steps/04-INTEGRATE.md` |
| `steps/05-CHALLENGE.md` | Fable xhigh, Claude session | node | optional | the commission names a pivotal inference or fidelity question to test | `--exclude=steps/05-CHALLENGE.md` |
| `steps/06-SYNTHESIZE.md` | Astra, node session | work_timeout | core | always | |
| `steps/07-COMMIT.md` | Astra, node session | node | core | always | |

## Routing

The preset in `config.json` runs the node as Codex `gpt-6-astra` at `max`, with
sync off and no descendants until the commission grants them; every Astra step
inherits that route. PLAN and CHALLENGE pin Claude `claude-fable-5-1` at
`xhigh` in their own frontmatter. Never override the node agent at launch:
`--agent` would fold the Fable steps into the owner's session. A launch
`--model` or `--effort` moves only the Astra steps; a bounded node may launch
with `--effort=high`.

## Recipes

Each recipe applies the keep-when tests above to one commission shape; append
its flags to the `fractal node init` command in
[commissioning](../../guides/commissioning.md).

**Source survey.** The commission asks what a paper or a corpus area actually
establishes and whether it applies to a target. The next move is clear, no
computation could decide the question, no children are permitted, and no
pivotal inference is named. PREPARE, SURVEY, SYNTHESIZE, and COMMIT remain:

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-PROBE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md
```

**Prescribed diagnostic.** The commission supplies the inputs and the check
whose outcome decides the question; SURVEY confirms the inputs and the
diagnostic's applicability before PROBE runs it. PREPARE, SURVEY, PROBE,
SYNTHESIZE, and COMMIT remain:

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md
```

**Route kill.** The commission asks whether a named route escapes a recorded
obstruction and names that inference as the pivotal one to test. PROBE searches
for the counterexample or derivation and CHALLENGE attacks the escape claim
before SYNTHESIZE rules. PREPARE, SURVEY, PROBE, CHALLENGE, SYNTHESIZE, and
COMMIT remain:

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/04-INTEGRATE.md
```

**Open discovery with delegated probes.** The commission asks for routes into an
open target, permits children, and leaves the first move to the scout. PLAN
advises, PROBE and the children test, and INTEGRATE takes in their returns; no
pivotal inference is named yet. Every step but CHALLENGE remains:

```sh
--exclude=steps/05-CHALLENGE.md
```
