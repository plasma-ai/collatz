---
name: research/models_computation/automatic_order_compatibility/centre_renewal/evidence
title: "Exact return and renewal evidence"
desc: "Portable exact-integer replays cover literal return corrections, bounded ray catalogues, indexed budgets and the partial checkpoint comparison."
tags: []
sources: []
created: "2026-10-28T04:00:00Z"
updated: 2026-10-28T04:13:44Z
---

# Exact return and renewal evidence

[[research/models_computation/automatic_order_compatibility/centre_renewal/_index|..]]

[[research/models_computation/automatic_order_compatibility/centre_renewal/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/centre_renewal/evidence/main.py
```

The repository Python environment and shared `tools.Checker` are the only
driver dependencies. All arithmetic is integral or rational. Failed
obligations produce nonzero exit status, including under `python -O`.
Runtime is normally under two minutes. The default is the full check;
`--quick` explicitly omits the ray enumeration and its all-depth bin bound.
Generated reports go only into ignored `output/` and are not evidence inputs.

`assets/literal_witnesses.json` holds exact return paths, the six-bit
unequal-depth pair and the first expanding renewal with its rank values.
They are constructed by the displayed affine formulas and native replay,
and are read and checked afresh. The other all-parameter families have
their exact deterministic constructors and parameter grids in `util/`;
no private files or cached success report is needed.

- `util/checks.py` checks the contracting up-return, incorrect extra
  depth factor, missing patched-boundary guards, literal controls,
  permutation tests and all 212853 eligible words through length twenty
  at depths two through 128. It obtains 282 up and 470 down hits, and
  covers later depths by exact carry bounds and dyadic bins. The bands
  and their finite-depth exclusions are stated in the return tests.
- `util/interfaces.py` reads the existing `return_compatibility/evidence`
  inputs and utilities: all 306 clique paths, the first-bit latch
  conflict, the fixed sparse tuple at 67 and 97 and its 191-source
  packet, both literal merger families and precision traps one through
  four. Those inputs remain in their canonical corpus homes.
- `util/transport.py` constructs thirty one-source families with
  $r\in\{1,2,3,8,16,64\}$, $s\in\{1,2,7,32,64\}$, replaying
  up to 448 native steps and every transported centre budget.
- `util/renewal.py` constructs twenty-four phase renewals with the same
  $r$ values and $s\in\{1,2,7,32\}$, up to 423 native steps.
  It checks the compressed labels, rebuilt signed/quinary blocks,
  actual control cycles, exact height-charge witnesses and tail
  inequalities, and primitive-label lower bounds through index 128.
- `util/checkpoint.py` checks 5000 halving edges and 157 included
  return edges through top 10000, their native phase lift, 15471
  required payments for exit patches of depths one, two and three,
  the explicit omitted arithmetic progression, and repeated expansions
  for $j\in\{1,2,3,8,32,64\}$, up to 1216 native steps.

The retained general proofs establish the all-parameter scope; these
finite replays are author checks of formulas, boundary cases and
interfaces. No independent verification, total rank, synchronous
presentation, comb certificate or Collatz solution is claimed.
