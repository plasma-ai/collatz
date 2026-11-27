---
name: research/models_computation/automatic_order_compatibility/return_compatibility/evidence
title: "Exact return and sparse-construction evidence"
desc: "Portable witnesses, model parameters and fresh bounded solver replays accompany the author arguments without upgrading their standing."
tags: []
sources: []
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# Exact return and sparse-construction evidence

[[research/models_computation/automatic_order_compatibility/return_compatibility/_index|..]]

[[research/models_computation/automatic_order_compatibility/return_compatibility/evidence/main.py|main.py]]: ...

[[research/models_computation/automatic_order_compatibility/return_compatibility/evidence/produce.py|produce.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/return_compatibility/evidence/main.py
```

The default checks exact integer paths, the 18-word clique, the complete
7243-state diagonal table against its 37158 listed pair inequalities,
the three-way cycle, 31 weak coordinates, both five-state candidates,
the old and new terminal-row identities, missing-final halving inequalities,
the direct LSB ordinal comparator, and literal arithmetic calibrations.
The L5266 equal/unequal-clock families are checked symbolically for every
nonnegative family parameter, with clocks (21,21) and (34,5). L5267's
precision trap is replayed for M=1,2,3,4; no stronger all-continuation
statement is inferred. Every EOO divisibility budget and sparse-avoidance
segment uses one integer throughout. Native signed and quinary cycles
are reconstructed separately.

Full mode also reconstructs and reruns two complete scalar infeasibility
cores and three fixed-support cores with no fixed minimizing policies.
The fixed-support inputs distinguish the 191 unit sources, a stronger raw
nonunit composition test, and the corrected unit-entry composition test.
It uses the repository environment's z3 and the `kissat` executable.
Solver timeouts fail the replay. No independent solver proof object is
retained. Typical runtime is under three minutes. `--quick` omits only
these solver checks; `python -O` preserves every mathematical obligation.
Products are written only under ignored `output/`.

The compact arrays in `assets/` are the inputs. Large discovery transcripts,
generated CNFs and cached success banners are not required. The older
min-plus model arrays and 191-source packet are read by repository-relative
path from their existing owner; they are not duplicated. The ordinal and
affine calibrations reconstruct their exact integer inputs from formulas.

The finite pair inequalities are preserved as the test input; their
separation is checked, while the 153 opposed-return witnesses of the
18-clique are independently recalculated edge by edge. Passing the finite
pair test is not claimed to satisfy all possible return constraints.

The optional discovery command is:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/return_compatibility/evidence/produce.py --active 3 --packet compositions --seconds 45
```

It permits all absent paths and finite costs to change on the exact 43
native unit edges plus the paths 263->+251, 446->+425 and 500->+244.
The separate `raw_compositions` choice includes nonunit 297 instead of its
unit entry 446, and imposes a stronger obligation. SAT assignments are replayed;
unknown remains unknown. A successful finite fit still needs the all-input
certificate. The replay does not independently verify the general
sparse-deletion proof, the conditional sufficiency theorem or Collatz.
