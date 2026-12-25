---
name: theory/g0_cycles/L15014_two_units_of_displacement/evidence
desc: |
  Check the effective cutoff, the 37 remaining pairs of counts,
  all 7,536 displacements there and the zero gaps of the five
  exceptional lists.
tags: []
sources: []
created: 2026-12-24T11:34:59Z
updated: 2026-12-24T11:34:59Z
---

# theory/g0_cycles/L15014_two_units_of_displacement/evidence

[[theory/g0_cycles/L15014_two_units_of_displacement/_index|..]]

[[theory/g0_cycles/L15014_two_units_of_displacement/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
nice -n 19 uv run --no-sync python \
    wiki/theory/g0_cycles/L15014_two_units_of_displacement/evidence/main.py
```

The default and `--quick` modes perform the full integer check in a
few seconds. The program uses the standard library and the shared
checker. It compares the tenth powers at the start of the analytic
range and computes the list left by the exact inequality below it.

For each retained pair put
$w_i=3^{k-1-i}2^{2+\lfloor i\ell/k\rfloor}$. A single displacement
$\delta$ replaces $w_i$ by $2^\delta w_i$. For two changes update
both terms, one at each changed position. Compare the resulting
sum with zero modulo $|2^\ell-3^k|$. Reconstruct the gaps and the
unscaled starting values of the hits, including a change at zero.
The code checks every choice in the retained pairs. The proof
justifies discarding every other pair.
