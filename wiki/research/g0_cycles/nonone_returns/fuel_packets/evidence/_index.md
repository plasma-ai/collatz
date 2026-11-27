---
name: research/g0_cycles/nonone_returns/fuel_packets/evidence
desc: "Re-runnable exact inputs, finite components, ordinary lifts, complete packets and auxiliary path exclusions."
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:56:48Z
---

# research/g0_cycles/nonone_returns/fuel_packets/evidence

[[research/g0_cycles/nonone_returns/fuel_packets/_index|..]]

[[research/g0_cycles/nonone_returns/fuel_packets/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonone_returns/fuel_packets/evidence/main.py
```

The default runs every group below; repeated --select options restrict
the run to named groups. Expected runtime is under two minutes in the
prepared repository environment. Dependencies are Python's standard
library, the shared tools.Checker harness and the retained native
grammar at the parent research home's evidence/util/order_grammar.py.
All failed obligations raise or make the Checker exit nonzero, including
under optimized Python. No saved success output is read.

| Group | Exact checked domain and purpose |
|---|---|
| fuels | Phase table; ordinary (417,3337) counterexample and full tail; 21 dyadic refills at d=12+8r, r=0..20; twelve terminal ternary-loss lifts |
| low_faces | Every odd first-exit carry at debt 1,2,3 and all 16 phases; complete inverse components with no nonnegative predecessor |
| census | Complete union from all seeds at initial debts 3..14; complete components of the 26 retained adverse seeds; forty actual L8632 states |
| packets | 1024 residue checks; pure-left continuations at m=0..127; all left branches of the 120 covered parameters, totaling 672 tail states; ordinary lifts and native pasts |
| returns | 128 residual congruences; five selected exact returns; complete all-left tails at m=11,27,43,59,75,91,107,123,235,315 and ordinary lifts of their least-margin paths |
| auxiliary | Complete paths from all 288 odd-value/phase starts through 143 and all 12004 through 6001; 4878 native pure-left identity rows; exact all-length defect-16/32 inequalities |
| interface | 256 modular parameter cases, including t=1601; sixteen original ordinary lifts, both cut times and division prices |
| antipodes | The exact primitive 26-step rational witness and all its balanced forcing identities |
| controls | Retained native signed-map controls and S2/V7 calibrations |

The 26 seeds in assets/adverse_seeds.json were selected as adverse
one-fuel examples in a larger search. They are inputs, not certificates
of that search. This replay checks their crossing hypotheses and every
reachable state afresh; it makes no coverage claim for the larger search.
The failed-restart initial pair is explicit in the checker and is
iterated from its original values.

All cone and fuel sign certificates use integers, notably
$M^{16}(U/3^{v_3(U)})<2^{32d}$. Floating logarithms are retained only
for diagnostics and to select a path whose ordinary lift is replayed;
they do not certify positivity. The symbolic row law, residue lifting
and packet bounds are proved on the claim pages. Finite success does
not prove high-debt positivity or universal confinement.

Every complete component exhausts its queue. Size and step guards fail
on incompletion; they do not silently truncate or certify a partial
component. Ordinary input cylinders are reconstructed, and every
displayed native exponent and carry relation is checked on the same pair.
The auxiliary cycle exclusions rely on the stated finite path exhaustion
and the separate exact product argument; the implication to an original
open reversing pair is the symbolic construction in L8638.
