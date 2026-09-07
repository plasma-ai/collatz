# engineer

Build or execute a specified computational product: a reusable tool, an exact
search or finite census, a certificate and checker pair, an evidence harness, or
a bounded production job, owning algorithm design as well as reliable execution.
Choose crew or scout for computation inside an evolving mathematical attack, and
shipwright for a faithful kernel deliverable with the generators it needs; the
programming language does not choose the station.

Supply one literal `commission` string through a private TOML values file (see
[station inputs](../README.md) and
[commissioning](../../guides/commissioning.md)). The template's one default is
`work_timeout = "6h"`, the ceiling on the substantive steps; lower it at launch
with `--set 'work_timeout="4h"'`.

## Steps

| Step | Runs as | Ceiling | Module | Keep when | Exclude |
| --- | --- | --- | --- | --- | --- |
| `steps/00-PREPARE.md` | Astra, node session | node | core | always | |
| `steps/01-SPECIFY.md` | Astra, node session | work_timeout | optional | no exact contract exists | `--exclude=steps/01-SPECIFY.md` |
| `steps/02-PLAN.md` | Fable xhigh, Claude session | node | optional | the next useful move is not already clear | `--exclude=steps/02-PLAN.md` |
| `steps/03-BUILD.md` | Astra, node session | work_timeout | optional | no supplied tool implements the contract | `--exclude=steps/03-BUILD.md` |
| `steps/04-INTEGRATE.md` | Astra, node session | node | optional | children exist, are permitted, or returns are pending | `--exclude=steps/04-INTEGRATE.md` |
| `steps/05-EXERCISE.md` | Astra, node session | work_timeout | core | always | |
| `steps/06-RUN.md` | Astra, node session | work_timeout | optional | a separately material production computation is commissioned | `--exclude=steps/06-RUN.md` |
| `steps/07-CHALLENGE.md` | Astra, fresh thread | node | optional | the commission names a pivotal inference or fidelity question to test | `--exclude=steps/07-CHALLENGE.md` |
| `steps/08-REVISE.md` | Astra, node session | work_timeout | core | always | |
| `steps/09-COMMIT.md` | Astra, node session | node | core | always | |

## Routing

The node preset is Codex `gpt-6-astra` at `max`, continuous, `sync: false`, with
zero child allowances; Astra owns every substantive step. PLAN is pinned to
`claude` / `claude-fable-5-1` / `xhigh` in its own frontmatter; CHALLENGE runs
on the node model in a fresh Astra thread (`detached: true`). Never override
the node agent: `--agent=claude` would fold the Fable adviser into the owner's
session. A bounded commission may launch with `--effort=high`, which moves the
Astra steps and leaves the PLAN pin in place.

## Recipes

Each recipe names a commission shape and the exact exclude list appended to
the authorized `fractal node init` command.

**Exact tool repair, such as an enclosure API.** Callers, boundary behavior,
and cap failures are exercised; no production job exists. PREPARE, SPECIFY,
BUILD, EXERCISE, REVISE, COMMIT.

```sh
--exclude=steps/02-PLAN.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/06-RUN.md \
--exclude=steps/07-CHALLENGE.md
```

**Production census with a supplied tool and contract.** EXERCISE validates the
contract, tool, consumers, and pilot before RUN spends the production
allowance. PREPARE, EXERCISE, RUN, REVISE, COMMIT.

```sh
--exclude=steps/01-SPECIFY.md \
--exclude=steps/02-PLAN.md \
--exclude=steps/03-BUILD.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/07-CHALLENGE.md
```

**Certificate replay on retained witnesses.** EXERCISE runs the full scoped
checker on the retained inputs; there is no build, pilot, or repeated
discovery search. PREPARE, EXERCISE, REVISE, COMMIT.

```sh
--exclude=steps/01-SPECIFY.md \
--exclude=steps/02-PLAN.md \
--exclude=steps/03-BUILD.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/06-RUN.md \
--exclude=steps/07-CHALLENGE.md
```

**New census whose finite-to-general reduction the commission asks to test.** A
leaf without children. PREPARE, SPECIFY, PLAN, BUILD, EXERCISE, RUN, CHALLENGE,
REVISE, COMMIT.

```sh
--exclude=steps/04-INTEGRATE.md
```
