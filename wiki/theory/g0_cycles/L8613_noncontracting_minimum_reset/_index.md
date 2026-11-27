---
name: theory/g0_cycles/L8613_noncontracting_minimum_reset
desc: "A completed positive-intercept reset increases dyadic phase on an ordinary source prefix whose initial point is least."
tags: []
sources: []
id: L8613
statement: |
  At source boundaries x=18w+1 use 2^(s+4)w'=3^(s+2)w+d_s,
  d=(0,1,5), and target charts Y=17*2^h*3^j*w+b. There is a
  positive ordinary source prefix with label word 2^64 0 2^5 0^24,
  counts (326,514), and initial value strictly smaller than every
  subsequent individual source value in that prefix, for which the
  literal target starting at 34w_initial+3 reaches
  W_4=(9,-1,2557/3) after 2^64 0 2^5 and H_19=(19,-1,1)
  after the remaining zeros. In particular a complete reset of the
  positive intercept to one need not decrease the dyadic phase.
  More generally, for W_t=(1+2t,-1,(10/3)*4^t-1), t>=3,
  the first non-one event on a sufficiently long source-zero run
  sends the intercept to N_t=(5*9^t-1)/4. If this intercept orbit
  reaches one in k steps and a divisions while it is still shadowed,
  the resulting state has invariant h+2j=4t-2-(a-2k)>0.
  Further source-zero/target-fixed-point reallocations preserve that
  invariant, so they cannot reach H_2=(2,-1,1). No convergence of
  all N_t and no obstruction on closed ordinary sources is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:32:22Z
updated: 2026-10-28T00:32:22Z
---

# theory/g0_cycles/L8613_noncontracting_minimum_reset

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8613_noncontracting_minimum_reset/_proof|_proof]]: One ordinary source cylinder, its minimum guard, a completed native reset, and the surviving zero-run invariant.

[[theory/g0_cycles/L8613_noncontracting_minimum_reset/evidence/_index|evidence/]]: Reconstruct the single ordinary cylinder, every native exponent, its minimum guard and its noncontracting reset.

***

**Standing.** Author-recorded counterexample construction and conditional
family argument, tier 0. The source is an open ordinary prefix, not a
nontrivial ordinary cycle.

The result blocks the phase-contraction repair in the
[non-one return argument](../../../research/g0_cycles/nonone_returns/_index.md).
It applies even when the positive intercept has fully reached its fixed
point and the source starts at a genuine prefix minimum. A later nonzero
source event can still change the phase invariant; the source-conditioned
cyclic selector remains open.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8613_noncontracting_minimum_reset/evidence/main.py
```

## Roadmap

The stated counterexample and conditional invariant are complete at author
standing. They do not refute repayment through later mixed source blocks.
