---
name: research/g0_cycles/prime_support_verification/evidence/verify/fixed_template_classification/subject
desc: Frozen subject inventory, independence read boundary, and exact replay commands for the L7858 examination.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T13:22:44Z
---

# research/g0_cycles/prime_support_verification/evidence/verify/fixed_template_classification/subject

***

The mathematical packet was frozen on 2026-10-27 and examined on
2026-10-27. Its two subjects are L7856 and L7858. Each statement extraction
contains only the statement; each proof extraction contains the whole supplied
mathematical proof. L7857 and L7859 were supplied as premise statements with
their frozen standing rows. No subject card's standing, earlier review,
notebook, assessment, or live mathematical file was read.

The files below identify the exact reading set within the supplied mathematical
packet. Each payload is retained under `assets/frozen/` at the same relative
path. A Markdown filename has the additional suffix `.txt`; its contents are
unchanged. This keeps the snapshots outside wiki processing. Python paths and
contents retain their original layout for execution. The two-row
`premise_standings.md` is supplied contextual data, rather than an original
corpus page. Its frozen rows are not substituted for the filing-time check.

- `premise_standings.md`
- `wiki/theory/g0_cycles/unit_support/L7850_integral_completion/evidence/util/fixtures.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index.md`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_proof.md`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/main.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util/__init__.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util/checks.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util/closure_repairs.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util/common.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util/completion_tests.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util/cyclic_transport.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util/literal_closure.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util/pell_count.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util/product_lattice.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util/quintic_tests.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util/template_tests.py`
- `wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util/ternary_tests.py`
- `wiki/theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_index.md`
- `wiki/theory/g0_cycles/unit_support/L7858_fixed_template_finiteness/_index.md`
- `wiki/theory/g0_cycles/unit_support/L7858_fixed_template_finiteness/_proof.md`
- `wiki/theory/g0_cycles/unit_support/L7859_ratio_congruence_obstruction/_index.md`

The supplied manifest was read to establish this inventory. The operative
review rules were `docs/verification.md` in full, the statement, review and
local-executable-evidence sections of `docs/evidence.md`, and relevant page
mechanics in `docs/math_authoring.md`. Shared `tools` support was inspected
only as mechanical harness infrastructure. Operational instructions supplied
no additional mathematical premise. Both supplied proofs and every Python
file listed above were read in full. Mathematical verdict coverage is stated
in the report; replaying the additional shared evidence does not commission
new claim verdicts.

## Rerun

From the repository root with the prepared repository environment:

```sh
uv run --no-sync python wiki/research/g0_cycles/prime_support_verification/evidence/verify/fixed_template_classification/main.py
uv run --no-sync python wiki/research/g0_cycles/prime_support_verification/evidence/verify/fixed_template_classification/reproduce.py
```

The first command is the independent exact leg. The second copies the frozen
packet into disposable storage, runs its complete author entry point, reruns
the independent leg, and compares the freshly generated mathematical sets.
It never accepts an old success summary. The full author entry point is
`wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/main.py`
inside the staged packet. Its original documented command was also executed
from a scratch copy retaining this repository-relative layout.

The independent leg uses exact Python integers and fractions with the shared
`Checker` and `evidence_parser`; the retained author evidence also uses SymPy
from the existing repository environment. A full reproduction normally takes
less than one minute. All failures raise or return a nonzero exit, including
with Python optimization enabled. Generated files live only in `output/`.
No generator reads a saved result as a substitute for execution.

The universal proofs are the mathematical warrant. The finite programs supply
adversarial instances, complete finite enumerations where the report proves
the reduction, and reproducibility checks. They make no cycle-exclusion or
standing-promotion claim.
