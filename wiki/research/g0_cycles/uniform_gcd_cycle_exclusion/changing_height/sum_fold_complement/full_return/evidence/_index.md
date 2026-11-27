---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/evidence
desc: "Exact checks of residual-height local lifts, finite graph controls, ratio identities, and complete bounded-denominator magnitude orbits."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:20:05Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/evidence/main.py
```

The default is the complete declared check. `--quick` reduces only the
denominator range to 20000. `--section local`, `graphs`, `ratios`,
`denominators`, or `controls` selects a stated component and is not the
full evidence run. Arithmetic uses Python arbitrary-precision integers
and `fractions.Fraction`; the shared `tools.Checker` remains active under
`python -O`. Exceptions and exhausted caps give nonzero exit status.

The only mathematical code dependency is the retained positive-source
constructor in `sum_fold_complement/evidence/util/exact_tools.py`, resolved
relative to this entry point. The project environment supplies the harness.
All exact inputs below are explicit constants or deterministic constructions
in `main.py`; no scratch data, cached success, network access or private
filesystem input is needed.

| Component | Checked domain and clauses | Limitation |
| --- | --- | --- |
| Local | H37, actual denominators 1777 and 616318177, parameters 0, 1, 19; all six ordinary inverse phases, literal exponents, cone, order and enlarged grid | The infinite family is proved in L2015; no full closure is asserted |
| Graphs | Complete seed-reachable H1 graphs for d=5 and d=31; ceiling certificate, normal delays, expanding loop and length-21 odd loop | Both fail the forcing-one height divisor condition |
| Mixed source | $A^{139}Q^{99}$, primitive full word and all 5826 inverse phases, exact sum and difference denominator checks | A rational source, not an integral residual |
| Ratios | Fixed seed 54022, 400 sampled words with the stated positive-total filter; 4026 phases, 1474 run starts, 94 large outputs; exact negative-entrance witness | Tests identities, not a universal profile bound |
| Denominators | All 33332 odd three-free d in 5 through 100000; every seed orbit closed, every eligible output evaluated | Gives no statement beyond the finite range |
| Literal controls | Seven specified sign/multiplier cycles and $(213,35)\to(5,53)$ | Controls test scope; they do not certify a residual exclusion |

For the ratio sample, heights are 1 through 6, half lengths 3 through 17,
odd reversal counts at most seven, and letters are 1 through 3 plus the
height at reversal positions. All randomness is deterministic. The denominator
certificate has a five-million-vertex cap per denominator, and the two
small graph certificates have a 20000-vertex cap; hitting either is failure.
Each normal magnitude set is checked for closure after construction. It
therefore certifies every future iterate of every specified seed.

The finite denominator maxima are $\Lambda=16$ first at $26777$ in full
mode, and $\Lambda=13$ first at $4933$ in quick mode. The explicit size
countercontrol at $d=3949$ has 2808 vertices and maximum 6372904817.
These values are recomputed and checked, not read from an execution log.

The denominator component dominates runtime; allow several minutes for full
mode and tens of seconds for quick mode on a single process. Other components
take a few seconds. These are author checks, not independent verification
or a certificate for the full constant-height target.
