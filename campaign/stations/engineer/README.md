# engineer

Build or execute a specified computational product: a reusable tool, an exact
search or finite census, a certificate and checker pair, an evidence harness,
or a bounded production job, owning algorithm design as well as reliable
execution. Choose crew or scout for computation inside an evolving
mathematical attack, and shipwright for a faithful kernel deliverable with the
generators it needs; the programming language does not choose the station.

Supply one literal `commission` string through a private TOML values file (see
[station inputs](../README.md) and
[commissioning](../../guides/commissioning.md)). The template's one default is
`work_timeout = "6h"`, adjustable under the commission with, for example,
`--set 'work_timeout="4h"'`.

## Steps

| Step | Runs as | Ceiling | Module | Keep when | Exclude |
| --- | --- | --- | --- | --- | --- |
| `steps/00-PREPARE.md` | Astra, node session | node | core | always | |
| `steps/01-PLAN.md` | Fable max, Claude session | node | optional | the next useful move is not already clear | `--exclude=steps/01-PLAN.md` |
| `steps/02-WORK.md` | Astra, node session | work_timeout | core | always | |
| `steps/03-MANAGE.md` | Astra, node session | node | optional | children exist, are permitted by the launch grant, or returns are pending | `--exclude=steps/03-MANAGE.md` |
| `steps/04-INTEGRATE.md` | Astra, node session | work_timeout | optional | children exist, are permitted, or returns are pending | `--exclude=steps/04-INTEGRATE.md` |
| `steps/05-CHALLENGE.md` | Astra, fresh thread | node | optional | the commission identifies a consequential concern worth the additional perspective | `--exclude=steps/05-CHALLENGE.md` |
| `steps/06-RESOLVE.md` | Astra, node session | work_timeout | optional | CHALLENGE is retained for that concern | `--exclude=steps/06-RESOLVE.md` |
| `steps/07-COMMIT.md` | Astra, node session | node | core | always | |

Select CHALLENGE and RESOLVE together or exclude both. PLAN or intake alone
does not require RESOLVE: WORK consumes advice and early intake, MANAGE follows
WORK at the node ceiling and owns the children's commissions, launch, census,
supervision, and dispositions, and INTEGRATE owns its selected returns and
affected checks. MANAGE kept requires INTEGRATE kept, and a positive child
grant with MANAGE excluded is an error. Ordinary product checks and promised
execution remain in the core.

The node ceiling is the preset `step_timeout = "2h"` or its actual
`--step-timeout` override. The default core sums to 10h (one work ceiling and
two node ceilings); the full superset sums to 28h (three work and five node
ceilings). These are possible ceiling sums, not expected runtimes or
allowances to consume; run and iteration limits still apply. A step reaching
its ceiling ends the iteration's remaining steps; see
[operations](../../guides/operations.md).

## Routing

The node preset is Codex `gpt-6-astra` at `max`, continuous, `sync: false`,
with zero child allowances; Astra owns every substantive step. PLAN is pinned
to `claude` / `claude-fable-5-1` / `max` in its own frontmatter; CHALLENGE
runs on the node model in a fresh Astra thread (`detached: true`). Never
override the node agent: `--agent=claude` would fold the Fable adviser into
the owner's session. Node model or effort overrides change the Astra steps and
leave the PLAN pin in place; a bounded commission may use `--effort=high`.
Check the served route before attributing work to a configured model.

Size step and total allowances under the cost guidance in
[commissioning](../../guides/commissioning.md).

## Recipes

Each recipe names a commission shape and the exact exclude list appended to
the authorized `fractal node init` command. These examples are leaves with no
children permitted or pending returns. Their sums use the 6h work and 2h node
defaults; recalculate when either ceiling changes.

**Exact tool repair, such as an enclosure API.** The next move is clear; WORK
repairs the contract and implementation and exercises actual callers,
boundaries, and cap failures. No additional review concern is named. PREPARE,
WORK, COMMIT: 10h.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**New computational instrument.** The next useful algorithm or representation
choice is unclear, so retain PLAN. WORK establishes the contract, builds,
checks, and performs the promised execution; the commission names no separate
review concern. PREPARE, PLAN, WORK, COMMIT: 12h.

```sh
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Production with a named preproduction concern.** The next useful coverage
strategy is unclear, so PLAN advises. The commission asks CHALLENGE to test
the coverage reduction before the full census. WORK prepares the reviewable
instrument and argument with bounded checks; RESOLVE addresses the findings
and owns the deferred full authorized execution when its conditions are met.
PREPARE, PLAN, WORK, CHALLENGE, RESOLVE, COMMIT: 20h.

```sh
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md
```

**Production with a named output-dependent concern.** The next useful
diagnostic or comparison is unclear, so retain PLAN. WORK executes the
promised scope; CHALLENGE tests the named inference from the resulting output,
and RESOLVE adjudicates it and reruns any invalidated execution. PREPARE,
PLAN, WORK, CHALLENGE, RESOLVE, COMMIT: 20h.

```sh
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md
```

**Certificate replay on retained witnesses.** The supplied contract and
checker make the next move clear, with no separate review concern. WORK
validates them and performs the full scoped replay. No new instrument, pilot,
or repeated discovery search is required. PREPARE, WORK, COMMIT: 10h.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```
