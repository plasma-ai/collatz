---
name: theory/g0_cycles/L10323_literal_window_cost
desc: Refuted source-cost supplier; a compressed simple rational unit cycle passes every height-dependent window while all records are steep.
tags: []
sources: []
id: L10323
statement: |
  Let W=(e_i) be a positive exponent word of length K>=2 whose literal
  unit rational cycle 2^e_i*y_(i+1)=3*y_i+1 is simple with every y_i>1.
  Put E=sum W, rho=3^K/2^E<1, H=K/[3*(1-rho)] and t=ceil(log2 H)+1.
  For the cyclic t-window V_i starting at phase i, let F_i=sum V_i and
  N_i its affine numerator, and set
  r_i=[(2^F_i-N_i)*3^(-t)] modulo 2^(F_i+1), in the least positive
  residue convention. If W is steep at every homogeneous record in
  the sense of L2626, then max_i(r_i-y_i)>0.
status: refuted
tier: 0
depends_on: [L2626]
created: 2026-10-28T11:45:01Z
updated: 2026-10-29T13:56:06Z
---

# theory/g0_cycles/L10323_literal_window_cost

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10323_literal_window_cost/_refutation|_refutation]]: A compressed rational cycle passes every depth-38 literal window and has a uniform strict exposure bound at every homogeneous record.

[[theory/g0_cycles/L10323_literal_window_cost/evidence/_index|evidence/]]: Exact integer-interval replay of the compressed simple rational cycle refuting the literal-window supplier.

***

**Standing.** Refuted as stated, at author-recorded tier 0. The
[_refutation.md](_refutation.md) constructs a simple rational unit cycle
with $(K,E,t)=(61207850,97012147,38)$ that passes every literal window
and is steep at every homogeneous record. Its fixed source is strictly
between 1678545164 and 1678545165. This is not an integer cycle.
The cycle-only flat-record assertion S and flat integer exclusion F
remain open; this rational-domain supplier cannot establish S.

**Dependency role.** [[theory/g0_cycles/L2626_exact_row_zones/_index|L2626 defines the height-dependent flat and steep records]].
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/_index|The literal source derivation]] retains the same
actual integer in both incident equations. Its
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/carries|signed carry identity]] has no proved strict sign.

## How to verify

Run the compressed certificate from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L10323_literal_window_cost/evidence/main.py
```

It checks the two block types, every source threshold, all block dips,
the exact depth and a uniform bound proving every record steep. Read
the refutation for the compression and simplicity arguments. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/_index|smaller construction and control evidence]] retains its separate finite scope.

## Roadmap

The refutation is complete at author scope. A possible repair must
retain more than these simultaneous inequalities. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/compatibility|injective source assignment test]] rejects this witness because all its
block dips have the same singleton integer source class. Its uniform
exclusion remains open, as do F and S.
