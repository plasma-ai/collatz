---
name: theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/evidence
desc: |
  Five hundred exact negative-map source classifications, a complete
  analytic source tail, rational bounds for the terminal gain, and
  the actual positive chain at the adaptive potential's witness.
tags: []
sources: []
created: 2026-10-21T13:15:33Z
updated: 2026-10-21T13:15:33Z
---

# theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/evidence

[[theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/_index|..]]

[[theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/evidence/main.py
```

Default and quick modes agree. The checker follows each odd source
from three through 1001 under the literal map with numerator
three times the source minus one. Each path ends at one or at a
witnessed repeat; a cap exhaustion is failure. The first-arrival
mass uses an exact rational upper bound for its geometric ratio.
The proof's analytic source tail covers all larger sources and
all later times, including orbits that never reach one.

The remaining checks use exact integer or rational arithmetic:
the actual positive inverse chain, the selected terminal residue,
the equality of the two adaptive depths, the row and Haar
constants, and the final positive margin. The proof supplies the
complete bounds on unenumerated inverse words and exponents.
No files are written, and the run takes seconds.
