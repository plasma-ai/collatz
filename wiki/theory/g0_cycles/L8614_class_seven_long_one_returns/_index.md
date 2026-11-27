---
name: theory/g0_cycles/L8614_class_seven_long_one_returns
desc: "A same-chart class-seven return through arbitrary two-runs followed by at least three ones."
tags: []
sources: []
id: L8614
statement: |
  Let a nontrivial positive ordinary 3x+1 cycle have primitive paired
  label word built from R_s=(1^s,2,2), s=0,1,2. In the coordinates
  x=18w+1, the chart A(w)=14w+1 has an exact return on 2^a1^t for
  all a>=1,t>=3, with the target word displayed in the proof. Both
  counts match the source and the target contains exponent five.
  Consequently L2934's conditional strict-descent language can be
  extended by these generators. In particular it covers every cyclic
  paired word with a nonzero label in which each maximal two-run is
  followed by zero or by at least three ones. Rational closed sources
  give native rational targets whose denominator divides that of the
  source. No arbitrary paired-source coverage is asserted.
status: proved
tier: 0
depends_on: ["L2934"]
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# theory/g0_cycles/L8614_class_seven_long_one_returns

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8614_class_seven_long_one_returns/_proof|_proof]]: A same-chart class-seven return through arbitrary two-runs followed by at least three ones.

[[theory/g0_cycles/L8614_class_seven_long_one_returns/evidence/_index|evidence/]]: Exact author checks and complete replay inputs for L8614.

***

**Standing.** Author-recorded proof and exact executable checks, tier 0.
This extends a specific sufficient language; it does not classify its
complement.

**Dependency roles.**
[[theory/g0_cycles/L2934_paired_count_transfer_component/_index|L2934 supplies the existing returns to the same chart]]
on $0,1,2^a0,2^a12,2^a110^b1$. The new return is compatible with
those rows because its entry and exit are both $14w+1$ and its full
counts match. The
[[research/g0_cycles/nonone_returns/arithmetic_selection|selection account]]
explains why this extension supplies no finite classification of all
available charts.


## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8614_class_seven_long_one_returns/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The
[[research/g0_cycles/nonone_returns/_index|ordinary paired-source selection problem]]
still needs a complete strict return at its full conductor.
