---
name: theory/models_computation/pair_trace/L7815_record_clock_bellman
desc: "Open global record-clock Bellman inequality for the prescribed source schedule."
tags: []
sources: []
id: L7815
statement: |
  For every noncyclic positive integer x, the record-clock kernel f_R
  of L7808 with A_y=2^y and q_y(j)=A_y/(A_y+j) satisfies
  f_R(Tx)>=g(x)^8 f_R(x).
  Equivalently D_R(x)<=x^2 B_R(x)/g(x)^2+(1-g(x)^6)x^2 f_R(x).
  This is open, sufficient for L529 using L6000, and not claimed
  necessary or strictly weaker than L529.
status: open
depends_on: [L7808, L7814]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:03:58Z
---

# theory/models_computation/pair_trace/L7815_record_clock_bellman

[[theory/models_computation/pair_trace/_index|..]]

***

This assertion is open. No verification tier is claimed.

The complete record demand is finite by first-exit localization.
[[theory/models_computation/pair_trace/L7810_exponential_record_boundary/_index|The exponential boundary bound would pay it]]
even without own slack. If that supplier fails, full sibling contributions
and marked age denominators remain available.

**Dependency roles.** [[theory/models_computation/pair_trace/L7808_odd_record_clock_transfer/_index|L7808 defines the exact demand and proves coercivity and the finite envelope]]; [[theory/models_computation/pair_trace/L7814_computable_clock_schedules/_index|L7814 proves the conditional no-divergence consumer for a valid schedule]].

## Verification

Read the statement and its hypotheses. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence reconstructs the exact finite inputs and source-tail enclosures]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The executable checks do not establish a global Bellman inequality or an
asymptotic no-divergence statement.

## Roadmap

Prove or refute the exact full-source demand beyond the certified finite envelope; retain the original source, full parity guard and physical history.
The [[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch identifies the remaining no-divergence input]].
