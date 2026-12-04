---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/exit_charge/evidence
desc: "Exact fixed-original unblocking and payment witnesses, complete finite banks, run-rank identities and native control checks."
tags: []
sources: []
created: "2026-10-28T21:45:00Z"
updated: 2026-10-28T21:45:58Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/exit_charge/evidence

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/exit_charge/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/exit_charge/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/exit_charge/evidence/main.py
```

The full deterministic run takes about a minute and uses exact Python integers,
fractions and the shared Checker. Every obligation has an explicit failure
path that remains active under optimized Python. No private path, paper,
external service or Lean build is needed; the program writes no files.

The assets were obtained by finite native searches. They are exact inputs and
expected witnesses, not trusted success reports:

- `unblocking.json` specifies the frozen original, its 63-bit prefix, exact
  first crossing, rank bounds, first-center resonance values and literal
  control outcomes. The finite construction is repeated and independently
  replayed from the fixed power. The first-center inputs are read from
  `continuation/coupling/evidence/assets/first_centers.json` relative to the
  code, so the same mathematical inputs are not duplicated.
- `full_bank.json` retains six j values and their complete first-merging
  offset lists. Every donor in the proved short-clock interval is replayed;
  equality of coefficients and constants and original affordability are
  checked. The six first times are 226,129,2536,3012,3423,6165.
- `native_exits.json` specifies the seven finite block lifts, the same frozen
  original's actual payment at 121, its d=13 departure states, the three
  complete two-sided compact-pair searches, and the native exit controls.
  Exact replay recomputes all of these data, including the source-rank
  inequalities, without selecting later bits of the frozen original.

The checker also tests the run-rank and valuation identities for all 50,000
odd x<100001, cross-checks affine formulas with 36,540 literal donor steps,
and compares 10,454,448 small clock pairs with 466 literal meetings under
the short-clock hypothesis. It checks 2666 positive compact-pair departures
and replays the disjoint positive control cycles. These counts describe
finite coverage and are not an independent verification tier.

The complete short-clock interval and rigidity reduction, the guard-wide
compact rule, and the cumulative telescoping identity have separate prose
proofs on the owning page. No finite check establishes universal payment,
general entry, an all-original charge, or a positive block exclusion.
