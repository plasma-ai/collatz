---
name: theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill/evidence
desc: |
  Exact crossover evidence for L537: a rational dyadic-block
  certificate that 0.05004j > 4 log2(j) for every integer j >= 2311,
  hence the displayed bare exponent lies below 2^j/j^4.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill/evidence

[[theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill/_index|..]]

[[theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill/evidence/main.py|main.py]]: ...

***

Run from the repository root after installing the shared `tools`
package:

```sh
python collatz/theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill/evidence/main.py
```

Expected runtime is below a second. Exit 0 means the displayed bare
exponent comparison passed exactly; it is not an independent
verification of the wedge kill.

The distinction is essential:
\(2^{0.94996j}<2^j/j^4\) does not control the unspecified multiplier
hidden in \(2^{O(\log j)}\). The source row's exact-integer closure and
its threshold 2311 therefore remain external-warrant assertions.
