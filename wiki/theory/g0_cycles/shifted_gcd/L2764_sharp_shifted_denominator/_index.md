---
name: theory/g0_cycles/shifted_gcd/L2764_sharp_shifted_denominator
title: "L2764: Open sharp form of the shifted-gcd bound"
desc: "L2764: Open sharp form of the shifted-gcd bound."
tags: []
sources: []
id: "L2764"
statement: "For every cyclic exponent word with D=2^E-3^K>0 and exact H=gcd_i(e_i-1)>=2, the shifted denominator d of L2731 satisfies d>=2^(H+1)-3, equivalently G/(2q)<=(2^H-1)/(2^(H+1)-3)<=3/5. Equality holds for the one-letter words (H+1) at every H>=2 and for the words (1,1,3) and (1,1,1,1,4)."
status: "open"
depends_on: ["L2731", "L2733", "L2762"]
created: 2026-10-27T17:44:00Z
updated: 2026-10-27T17:44:00Z
---

# L2764: Open sharp form of the shifted-gcd bound

[[theory/g0_cycles/shifted_gcd/_index|..]]

***

This strengthens L2730 by a factor of nearly two and records its extremal words. The equality words (1,1,3) and (1,1,1,1,4) are the cycles with denominators 5 and 13, of minima 19/5 and 211/13. The one-letter words have minimum below one. In the partial-map form of L2753, d=2^(H+1)-3 is the first odd value at which the shifted value u=1 is a fixed point.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 defines d]]; [[theory/g0_cycles/shifted_gcd/L2733_one_two_block_exclusion/_index|L2733 proves the two-block bound in its stated mean range]]; [[theory/g0_cycles/shifted_gcd/L2762_four_block_exclusion/_index|L2762 proves it at the pairs left by its rational block-size bounds]]. Elsewhere L2762 gives only d>=2^H-1. An exploratory exhaustive census of all words with E<=48 (H=2), E<=60 (H=3) and E<=63 (H>=4) found largest ratio exactly (2^H-1)/(2^(H+1)-3) for each H it reached. That census is not retained evidence.

**Standing.** Open. No general proof or counterexample is supplied.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] states the retained inputs, replay command, checked domains and limitations. Computational checks do not settle an unbounded open assertion.

## Roadmap

The statement remains open. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|The closing sketch]] records the uniform block-count obligation shared with L2730.
