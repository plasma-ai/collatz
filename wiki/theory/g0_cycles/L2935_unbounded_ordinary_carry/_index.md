---
name: theory/g0_cycles/L2935_unbounded_ordinary_carry
desc: "Unbounded relative carry on positive ordinary paired prefixes, including prefixes rooted at their minimum."
tags: []
sources: []
id: L2935
statement: |
  Put R_s=(1^s,2,2) for s in {0,1,2}, and at a source boundary
  write x=18w+1. Start a second ordinary odd orbit at Y=14w+1,
  taking s+2 target odd steps at each source label s. Write its
  boundary value as Y=pw+b, with p initially 14 and with the
  slope transported by the actual source and target exponents.
  For every fixed positive integer Q, the relative carry
  floor(((w mod Q)+b/p)/Q) is unbounded below among positive
  ordinary finite source prefixes on which p and b are integers.
  This remains true when every subsequent odd source state is
  strictly greater than its initial state. Explicit witnesses are
  the label words 2^(6r+10)0 P 0^(2r)2^r, P=022102, r>=1,
  where powers mean repeated labels. They end with
  p=112*4^(3r), b=-1-112*5*(81^r-64^r)/17.
  These are open integer orbit segments. No assertion about
  full ordinary cyclic closure or a uniform cycle supplier follows.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:54:00Z
updated: 2026-10-27T21:06:29Z
---

# theory/g0_cycles/L2935_unbounded_ordinary_carry

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2935_unbounded_ordinary_carry/_proof|_proof]]: An exact ordinary-prefix family and the limitation of its height-compensated seam.

[[theory/g0_cycles/L2935_unbounded_ordinary_carry/evidence/_index|evidence/]]: Exact ordinary cylinders and native targets for the unbounded-carry family.

***

**Standing.** Author-recorded proof with exact executable checks, tier 0.
No independent examination or whole-cycle conclusion is asserted.

The result blocks a fixed carry bound inferred solely from ordinary local
integrality and a minimum cut for the displayed aligned-count transport.
It does not rule out a selector choosing another start or allocating target
odd counts differently. A restriction using the full cyclic ordinary
source also remains outside its scope. The [proof](_proof.md) records a
source-height normalization that remains bounded on these examples and
identifies the additional cyclic selection obligation.

The [paired count-transfer argument](../../../research/g0_cycles/dyadic_hole_lifting/reset_height/paired_count_transfer.md)
explains why this is a control for extending
[[theory/g0_cycles/L2934_paired_count_transfer_component/_index|L2934]],
rather than a counterexample to its conditional finite construction.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2935_unbounded_ordinary_carry/evidence/main.py
```

## Roadmap

A source-height-dependent carry domain must handle both the displayed
growth and repayment of the dyadic phase. Selecting a legal target whose
phase and intercept close with a strict original rank remains open.
