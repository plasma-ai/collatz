---
name: theory/g2_divergence/div/L538_far_band_window_cap/evidence
desc: |
  Exact arithmetic shadows for L538: bare-exponent crossovers against
  j^3 and j^4 and the 0.6637j versus 0.6309j+1 threshold comparison.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L538_far_band_window_cap/evidence

[[theory/g2_divergence/div/L538_far_band_window_cap/_index|..]]

[[theory/g2_divergence/div/L538_far_band_window_cap/evidence/main.py|main.py]]: ...

***

Run from the repository root after installing the shared `tools`
package:

```sh
python collatz/theory/g2_divergence/div/L538_far_band_window_cap/evidence/main.py
```

Expected runtime is below a second. Exit 0 means the displayed
constant comparisons passed exactly. It is not an independent
verification of the far-band cap.

The script checks only the bare \(0.9502j\) exponent and the displayed
linear threshold asymptotics. It does not define \(r(j)\), enumerate
any window, control the multiplier hidden by \(\sim\), or certify the
finite-range and corroborating caps.
