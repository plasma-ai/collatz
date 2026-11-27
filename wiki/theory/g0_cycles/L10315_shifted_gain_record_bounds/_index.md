---
name: theory/g0_cycles/L10315_shifted_gain_record_bounds
desc: Exact shifted-gain row criterion, a sharper ordinary excursion threshold, and quantitative limits on changing the homogeneous record.
tags: []
sources: []
id: L10315
statement: |
  In the setting of L2626, extend gains by u_(j+K)=rho*u_j and put
  t=ceil(log2 H)+1 and p=2*log2(3)-1. A nonclosing row i is
  size-forced exactly when u_(i+t)<=2*9^t/[3(H-1)]. At the first
  unforced row a, every feasible assignment therefore gives one ordinary
  positive odd start n<H with u_(a+t)(n)>6*H^p>6*n^p.
  For each admissible record r and any fixed h>1 with
  t=ceil(log2 h)+1, put J_r(i)=3*(h-1)*u^r_(i+t)/(2*9^t)
  and E_r=max_(0<=i<K) J_r(i). The closing exposure is less than one.
  For distinct records r,s and the same physical row,
  rho*J_r(i)<J_s(i+r-s mod K)<J_r(i)/rho, and hence
  min_r E_r>rho*max_r E_r. For a nontrivial ordinary integer unit
  cycle, rho^6>3/(2K+3).
status: proved
tier: 0
depends_on: [L2626]
created: 2026-10-28T09:45:22Z
updated: 2026-10-28T09:45:22Z
---

# theory/g0_cycles/L10315_shifted_gain_record_bounds

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10315_shifted_gain_record_bounds/_proof|_proof]]: Periodic gain extension gives the exact threshold; record rotation changes each physical row by one of two explicit factors.

***

**Standing.** Author-recorded proof, tier 0; no independent review or formal
verification is claimed. The [proof](_proof.md) retains the wrapping
convention and the closing-row exception.

**Dependency role.** [[theory/g0_cycles/L2626_exact_row_zones/_index|L2626 supplies the exact row-forcing inequality and the literal prefix through the first unforced row plus its window]].

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/_index|gain-bound sketch]]
uses this sharper threshold in place of the earlier sufficient cutoff.
It does not infer uniqueness of a record or record-independent zones.

## How to verify

Read the proof and run the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/_index|exact record and control checks]]
from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/main.py
```

## Roadmap

The criterion and comparison are proved. A uniform ordinary gain bound
and the flat integer-cycle exclusion remain open in the linked sketch.
