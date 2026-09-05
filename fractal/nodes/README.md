# nodes

Node templates for `fractal node init --template=fractal/nodes/<kind>` — one folder per
node kind, read by fractal at the child's fork commit. The catalog and the law
are the wiki's: `fractal/manual/nodes/node_types.md` names each kind and points here, and
the pages under `fractal/manual/nodes/` carry the doctrine each step file serves.

- `crew/` — the attack role at every depth; a leaf is spawned
  `--exclude=steps/07-MANAGE.md`.
- `scout/` — the persistent lead-hunter; carries the `workflow` fan-out skill.
- `steward_verify/`, `steward_kernel/`, `steward_compute/`,
  `steward_general/` — the steward loop with its profile fills baked in.

## Commission inputs

Each kind's `README.md` lists its required inputs and mission-specific terms.
The template's `_template.toml` is the home for literal `[values]` defaults;
these commission inputs have no defaults. Supply them before init in a TOML
`--values=<file.toml>` file or as `--set` overrides. Defaults, the values file,
and the overrides merge in that order. An override replaces its whole key.

The values file contains top-level keys, without a `[values]` header. TOML
multi-line literal strings (`'''`) suit authored prose. `--set` also takes TOML
values: `--set 'role="corpus steward"'` supplies text. These templates expect
text inputs. Fractal renders Jinja once; a supplied string is literal data,
even when it contains braces. `NODE.md` and step files own the headings,
formatting, and fixed law.

Every kind requires these seven inputs:

| Input | What the parent supplies |
| --- | --- |
| `go` | The sponsor's applicable authorization, verbatim, supplied from this run's private commission. A historical grant is not a new commission. Supply the words alone; the template frames the blockquote. |
| `mission` | The target, the door it pushes on, the escalated-deliverable contract where the corpus bounds it, and every commission-specific term. |
| `role` | The role at this node's altitude. |
| `budget` | The cap as a share of the spawner's remaining budget, the iteration shape it covers, wind-down, and reserve. |
| `foundations` | Markdown list entries naming the ledger rows the node stands on: id, slug, tier, reason, and owner page. The heading and ledger sentinel belong to the template. |
| `radio_wiring` | Subscriptions, tandem partner, and escalation route. |
| `completion` | Numbered requirements, checkable on disk, binding to REVIEW or AUDIT on the final text as the charter requires. |

Every steward also requires four text inputs for its EXECUTE charge:

| Input | What the parent supplies |
| --- | --- |
| `work_statement` | The step-scoped work statement, including its target subject. The template supplies bold framing. |
| `execution_brief` | What one EXECUTE pass does with PLAN's posed target, ending with its own punctuation. |
| `write_surface` | The exact write surface, closed with the out-of-jurisdiction sentence. |
| `artifact_requirements` | The artifact discipline, delivered shape, and what RECORD.md must point to for AUDIT. |

Their rendered charge follows
`fractal/manual/nodes/steward/steward__profiles.md`: second person, `--` dashes, one to
three flush-left paragraphs of roughly 8–20 lines, inline code only, in-repo
paths only, and no restatement of loop law. Verify and compute also require
`pin`: pass `--pin=<sha>` so it fills the input and gates the charter. An
explicit `pin` in a values file or override must agree with `--pin`.

Actual values files and rendered node records are private run material. Keep
values in ignored repository `tmp/` or outside the repository; do not add a
populated commission to this template tree. Local node branches may retain
Fractal's snapshots, but published contribution branches contain only durable
work. The commissioning procedure is `fractal/manual/commissioning.md` and
the runtime boundary is `fractal/manual/runtime.md`.

## Seeding and verification

Use `fractal node init <name> --template=fractal/nodes/<kind> --values=<file.toml>`
with the commission's caps and other required flags. Template edits must be
committed on the fork branch first; `--template=fractal/nodes/<kind>@main` selects the
root's committed copy. Missing required inputs refuse before a worktree exists.
The generated node `_template.toml` records the source path, commit, selection,
and complete resolved values; it is not a live binding to the generated text.

Read the completed seed and run `fractal node diff <child>` before start.
Literal braces alone are not a defect; the diff compares the actual generated
bytes with their recorded source and inputs. A stopped node can receive step,
script, skill, and agent-file changes through `fractal node reseed`; it
preserves NODE.md, config, and memory. A refresh therefore does not convert an
existing charter to a new input contract. Existing node seeds are not migrated
by editing these templates.

These templates supply the deployed instructions; the pre-commit formatter is
kept off this tree.
