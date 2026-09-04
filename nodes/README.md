# nodes

Node templates for `fractal node init --template=nodes/<kind>` — one folder per
node kind, read by fractal at the child's fork commit. The catalog and the law
are the wiki's: `wiki/nodes/node_types.md` names each kind and points here, and
the pages under `wiki/nodes/` carry the doctrine each step file serves.

- `crew/` — the attack role at every depth; a leaf is spawned
  `--exclude=steps/07-MANAGE.md`.
- `scout/` — the persistent lead-hunter; carries the `workflow` fan-out skill.
- `steward_verify/`, `steward_kernel/`, `steward_compute/`,
  `steward_general/` — the steward loop with its profile fills baked in.

Slots (`--values` sheet or `--set`): `go`, `mission`, `completion` on every
kind; `charge` on the stewards; `pin` on `steward_verify` and `steward_compute`
(also supplied by `--pin`, which gates the charter). Example sheets live in
`nodes/values/`. These files are deployed bytes: the pre-commit formatter is
kept off this tree.
