# crew

Own a sustained mathematical attack and its editable proof sketch: derive,
construct, compute, and use early Lean to advance the argument, and replace the
decomposition when the mathematics warrants it. Choose scout when the route is
still to be found, admiral when several workers need direction and intake,
shipwright for dedicated formalization of independently examined mathematics,
and engineer for a specified computational product.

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
| `steps/02-INVADE.md` | Fable max, Claude session | work_timeout | optional | a Fable construction or derivation could open the route | `--exclude=steps/02-INVADE.md` |
| `steps/03-ATTACK.md` | Astra, node session | work_timeout | core | always | |
| `steps/04-INTEGRATE.md` | Astra, node session | node | optional | children exist, are permitted, or returns are pending | `--exclude=steps/04-INTEGRATE.md` |
| `steps/05-CHALLENGE.md` | Fable xhigh, Claude session | node | optional | the commission names a pivotal inference or fidelity question to test | `--exclude=steps/05-CHALLENGE.md` |
| `steps/06-RESOLVE.md` | Astra, node session | work_timeout | optional | a retained CHALLENGE, INVADE, or intake must be acted on | `--exclude=steps/06-RESOLVE.md` |
| `steps/07-COMMIT.md` | Astra, node session | node | core | always | |

The core chain is PREPARE, ATTACK, COMMIT. Answer each optional module's test
from the commission and append its flag when the answer is no; the selection
procedure is in [commissioning](../../guides/commissioning.md).

## Routing

The node preset is Codex, `gpt-6-astra`, `max`, continuous, with `sync: false`
and zero child caps. PLAN and CHALLENGE pin `claude` / `claude-fable-5-1` /
`xhigh` and INVADE pins the same route at `max`, in step frontmatter. Do not
override the node agent: `--agent=claude` would fold the Fable steps into the
owner's session. A launch `--model` or `--effort` moves only the Astra steps,
and a bounded node may launch with `--effort=high`.

## Recipes

Each recipe names a commission shape, the retained steps, and the exact
exclusions to append to the init command.

**Bounded repair.** A specified task with no children, no Fable turn, and no
named inference to test. PREPARE, ATTACK, COMMIT.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/02-INVADE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Open next move.** A leaf whose next useful move is not clear from the
commission; Astra carries the attack after Fable's plan. PREPARE, PLAN, ATTACK,
COMMIT.

```sh
--exclude=steps/02-INVADE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Stuck route.** A route where a Fable construction or derivation could open
the way; RESOLVE follows through on the handoff. PREPARE, PLAN, INVADE, ATTACK,
RESOLVE, COMMIT.

```sh
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md
```

**Probes and a named inference.** The commission grants bounded child probes
and names a pivotal inference to test; launch with the child caps it grants.
PREPARE, PLAN, ATTACK, INTEGRATE, CHALLENGE, RESOLVE, COMMIT.

```sh
--exclude=steps/02-INVADE.md
```
