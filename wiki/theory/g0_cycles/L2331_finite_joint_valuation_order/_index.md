---
name: theory/g0_cycles/L2331_finite_joint_valuation_order
desc: "Exact eligible valuations pass the order comparison through denominator 100000 and the height comparison through height 38."
tags: []
sources: []
id: L2331
statement: |
  With S, Lambda and n_H as in L2330, every odd 5<=d<=100000 prime to
  three has finite S(d) and Lambda(d)<=ord_d(2)<=h_prop(d), where
  h_prop(d) is the least H for which d is a proper divisor of 2^H-1.
  Also S(n_H) is finite and Lambda(n_H)<=H for 1<=H<=38.
  The exact values at d=3949,4933,26777,616318177 are respectively
  10,13,16,17; ord_616318177(2)=37. In particular L2330 excludes
  positive ordinary even-even constant nonzero height sources at
  1<=H<=38, and L2017 excludes actual denominator 616318177 at every height.
status: proved
tier: 0
depends_on: [L2330, L2017]
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2331_finite_joint_valuation_order

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2331_finite_joint_valuation_order/_proof|_proof]]: Complete seed-orbit closure proves the finite values; maxima over processed occurrences do not count distinct vertices.

[[theory/g0_cycles/L2331_finite_joint_valuation_order/evidence/_index|evidence/]]: Complete seed-orbit closures, exact order comparisons, and the height-modulus census through height 38.

***

**Conventions.** $h_{\rm prop}(d)=L$ unless $d=2^L-1$, in which case
$h_{\rm prop}(d)=2L$, where $L=\operatorname{ord}_d(2)$.

**Dependency roles.** [[theory/g0_cycles/L2330_height_modulus_valuation_reduction/_index|L2330 supplies the height-modulus reduction and notation]];
[[theory/g0_cycles/L2017_first_large_event_valuation/_index|L2017 supplies the strict necessary inequality for an actual denominator]].
The [proof and exact values](_proof.md) explain the complete closure computation.

**Standing.** Author-recorded computational result, tier 0. The proof does
not infer an unbounded theorem from the finite domains. Full replay requires
dedicated time and at most 3 GiB for the largest bitmap; run the entry point
from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2331_finite_joint_valuation_order/evidence/main.py
```

The optional `--quick` omits the large moduli and checks a reduced denominator
range. The evidence page states the exact coverage and limitations.

## Roadmap

The finite domains are closed. [[theory/g0_cycles/L2336_uniform_height_valuation_bound/_index|The uniform comparison remains open]].
This also resolves the guarded height-37 denominator test, without treating
the height-31 difference-only word as an ordinary source.
