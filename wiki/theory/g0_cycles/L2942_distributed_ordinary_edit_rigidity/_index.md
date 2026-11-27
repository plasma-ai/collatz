---
name: theory/g0_cycles/L2942_distributed_ordinary_edit_rigidity
desc: "Integer spacing on shared arcs forces growing edit support and excludes six changed rows from an ordinary binary same-count reconstruction."
tags: []
sources: []
id: L2942
statement: |
  Let e and f be different exponent words of two positive ordinary
  accelerated 3x+1 cycles with the same presented length K and total A,
  with their cyclic phases aligned at a minimum m of the e-cycle.
  Put r=#{i:e_i!=f_i}, D=sum_i max(e_i-f_i,0), and alpha=log_2(3).
  Then K<(log_2(m+1)+D+1)(alpha^(r+1)-1)/(alpha-1).
  If e is binary, D<=r-1. Using the ordinary minimum bounds of L2921
  and the general finite-period remainder in the proof of L2912,
  every nontrivial ordinary binary source has r>=7 for every different
  ordinary target with the same presented K,A. For binary sources
  the required support tends to infinity with K. No primitive-period
  assumption on either presentation is required for these bounds.
status: proved
tier: 0
depends_on: [L2921, L2912]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:14:03Z
---

# theory/g0_cycles/L2942_distributed_ordinary_edit_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2942_distributed_ordinary_edit_rigidity/_proof|_proof]]: A minimum-based shared-arc recurrence and exact uniform binary six-edit exclusion.

***

**Standing.** Author-recorded, tier 0. The unrestricted inequality has
an elementary integer-spacing proof. Its binary corollaries consume the
author bounds and exact finite certificates specified below, and inherit
that standing. No ordinary nontrivial cycle is asserted to exist.

**Dependency roles.** [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_proof|L2921]]
supplies both the finite estimate m<2^35(2K-A)K/3 when K<2^65536
and the all-height estimate m<(2^18433/3)K^(17/3).
The [[theory/g0_cycles/L2912_fixed_division_path_bound/_proof|general
finite remainder in L2912]] excludes nontrivial ordinary periods
2<=K<2900 by its explicit minimum bound and all-start descent check.
Only that remainder is used; neither its restricted path estimate nor
its qualified external logarithm premise is consumed here. K=1 is
excluded for a nontrivial ordinary cycle directly.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/donors|source-preserving
composition face]] must therefore use distributed support. In its original
plus/minus-one donor subfamily, at least four exchanges and eight changed
positions are necessary; the larger composition face retains the seven-row
bound because gains may exceed one.

**How to verify.** Read [_proof.md](_proof.md) and run
`uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/evidence/main.py`
from the repository root. The driver checks all 318 finite induction
bases and the exact integer comparisons of the infinite-range argument.
The cited minimum and small-period evidence remain with their owners.

## Roadmap

The restriction on reconstructions is complete at author standing.
It supplies no admitted target and no upper bound on cycle period.
