# shipwright

Build a faithful kernel construction of an independently examined mathematical
argument, with the generators, certificates, exact prechecks, and evaluator
optimization it needs; a mixed Python and Lean product is one node. Choose
engineer when the deliverable is a specified computational instrument or
execution, and crew or scout for an evolving mathematical attack, including
early Lean discovery.

Supply one literal `commission` string through a private TOML values file (see
[station inputs](../README.md) and
[commissioning](../../guides/commissioning.md)). The template's one default is
`work_timeout = "6h"`, the ceiling on the substantive steps; lower it at launch
with `--set 'work_timeout="4h"'`. A shipwright commission names the argument,
the independent assessment that covers it with its scope, the promised kernel
scope, reachable inputs, and the completion condition; readiness is examination
of the actual argument, not a `tier >= 1` cell.

## Steps

| Step | Runs as | Ceiling | Module | Keep when | Exclude |
| --- | --- | --- | --- | --- | --- |
| `steps/00-PREPARE.md` | Astra, node session | node | core | always | |
| `steps/01-TRANSLATE.md` | Astra, node session | work_timeout | optional | no complete clause correspondence is supplied | `--exclude=steps/01-TRANSLATE.md` |
| `steps/02-PLAN.md` | Fable xhigh, Claude session | node | optional | the next useful move is not already clear | `--exclude=steps/02-PLAN.md` |
| `steps/03-FORMALIZE.md` | Astra, node session | work_timeout | core | always | |
| `steps/04-INTEGRATE.md` | Astra, node session | node | optional | children exist, are permitted, or returns are pending | `--exclude=steps/04-INTEGRATE.md` |
| `steps/05-CHALLENGE.md` | Astra, fresh thread | node | optional | the commission names a pivotal inference or fidelity question to test | `--exclude=steps/05-CHALLENGE.md` |
| `steps/06-REVISE.md` | Astra, node session | work_timeout | core | always | |
| `steps/07-COMMIT.md` | Astra, node session | node | core | always | |

## Routing

The preset runs Codex `gpt-6-astra` at `max` in a continuous node with
`sync: false` and zero child allowances; Astra owns every substantive step.
PLAN pins Claude `claude-fable-5-1` at `xhigh` in its frontmatter. CHALLENGE is
Astra in a fresh thread (`detached: true`) with the short reading list in its
own step. Never override the node agent at launch: it would fold PLAN into the
owner's session. `--model` and `--effort` at launch move only the Astra steps,
and a bounded commission may launch with `--effort=high`.

## Recipes

Each recipe names a commission shape and the exact flags appended to the
authorized `fractal node init` command.

**Supplied-correspondence lemma.** FORMALIZE validates the supplied
correspondence itself. PREPARE, FORMALIZE, REVISE, COMMIT.

```sh
--exclude=steps/01-TRANSLATE.md \
--exclude=steps/02-PLAN.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md
```

**Settled proof needing clause translation.** A small supplied argument whose
exact formal interfaces still need stating. PREPARE, TRANSLATE, FORMALIZE,
REVISE, COMMIT.

```sh
--exclude=steps/02-PLAN.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md
```

**Certificate and kernel construction with a named fidelity question.** As in
an L261-style extension: one owner builds the generators, proves evaluator
equivalence, retains exact inputs, and reconciles finite Python and kernel
coverage with the claim. PLAN weighs the encoding; CHALLENGE tests the
reduction the commission names. PREPARE, TRANSLATE, PLAN, FORMALIZE,
CHALLENGE, REVISE, COMMIT.

```sh
--exclude=steps/04-INTEGRATE.md
```

## Launch notes

The commit hook runs the Lean legs whenever the prospective `lean/` tree
changed; on a cold cache it fails fast with the cache remedy before any build
and never compiles mathlib. `scripts/setup.sh` fetches the mathlib cache when
no compiled root object is present; setting `clone_dirs=lean/.lake` on the root
node clones the launch checkout's cache at node creation instead, which is
faster and needs no network.
