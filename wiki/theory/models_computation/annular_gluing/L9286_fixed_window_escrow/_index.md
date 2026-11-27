---
name: theory/models_computation/annular_gluing/L9286_fixed_window_escrow
title: "A fixed compatibility-window escrow bound"
desc: "The proposed fixed-window bank is refuted by a positive return on the actual original 6631675."
tags: []
sources: []
id: L9286
statement: "For every positive odd original m, let K0=bit_length(m)+3 and B0=2*3^K0+K0. On every finite list of actual completed annular charts starting at m, with all required climbs finite, the cumulative L5000 signed debit sum(tau+beta(E)-beta) is at most B0."
status: refuted
tier: 0
depends_on: [L5000]
created: 2026-10-28T02:33:48Z
updated: 2026-10-28T02:33:48Z
---

# A fixed compatibility-window escrow bound

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9286_fixed_window_escrow/_refutation|_refutation]]: An exact positive-orbit counterexample separates the valid initial compatibility window from the false all-window bank.

[[theory/models_computation/annular_gluing/L9286_fixed_window_escrow/evidence/_index|evidence/]]: Reconstruct the exact counterexamples from exact retained inputs.

***

## Refutation

For m=6631675, K0=26 and B0=5083731656684. The actual downward chart
from 8951251949 at t=40 to 3356719481 is followed by a climb whose final
port is 20114203639877 at t=71, with A=91. Its signed debit is
35167192219679, and the cumulative signed debit through that chart is
35184355311686>B0. The [_refutation](_refutation.md) gives the scope and
the surviving finite-window implication.

**Dependency role.** [[theory/models_computation/annular_gluing/L5000_cardinality_escrow/_index|L5000]] supplies the exact beta,
chart and climb definitions used by the witness. Its conditional theorem
is not refuted; the failure is the proposed bound across later windows.

## Standing and verification

Refuted, author-recorded tier 0, by an actual positive integer orbit. No
independent review or Lean warrant. From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9286_fixed_window_escrow/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|shared evidence]] recomputes the
chart, climb and signed debit from the retained original, rather than
trusting cached success output.

## Roadmap

The stated bank is false. The
[[research/models_computation/annular_gluing/coupled_payment/_index|coupled reserve sketch]] instead keeps matched
exchange liabilities; its uniform positive net balance remains open.
