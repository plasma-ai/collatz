---
name: theory/g0_cycles/L2916_full_fold_language_consumer/evidence
desc: "Exact full-tile context tests, ordinary and rational controls, and a complete rational-interval continued-fraction certificate."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:12:49Z
---

# theory/g0_cycles/L2916_full_fold_language_consumer/evidence

[[theory/g0_cycles/L2916_full_fold_language_consumer/_index|..]]

[[theory/g0_cycles/L2916_full_fold_language_consumer/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2916_full_fold_language_consumer/evidence/main.py
```

The checker uses exact integers and fractions. It tests all mechanical
skeletons in the stated slope range with n<=15, all their complete
cyclic tilings, the transfer count and its endpoint accounting. It
reconstructs the ordinary PR, PPR and VR paths and both nonordinary
rational controls by importing only reconstruction helpers from
L2914's retained evidence. Those paths are not claimed to close.

It bounds log2 and log3 by rational intervals with denominator
2^4096, fixes all continued-fraction digits through denominator
(5/2)25000^50, and checks the logarithmic defect of every relevant
upper convergent. The expected coverage is 423 common digits and
203 tested upper convergents; every contradiction has certified ratio
greater than 5129. The driver derives these numbers anew, reads no
cached output and has no network dependency. Runtime is seconds.

The written proof supplies the infinite language estimate, the large-n
tail and the conditional analytic consumer. This finite check supplies
neither a logarithm lower bound beyond its range nor an independent tier.
