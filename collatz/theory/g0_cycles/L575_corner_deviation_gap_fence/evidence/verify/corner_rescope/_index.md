---
name: theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope
desc: Independent harness preserved for L575 -- verify.py runs five exact-integer legs (G2 endpoints at the 138/139 threshold, the strict 4c guard, the frozen author rerun, the window-floor cap s_1 <= 72, and the core cap reproduction), each with a verdict-flipping control; reproducibility_attack.py and twin_consequence_attack.py attack the reproducibility and twin-consequence surfaces. No floating-point value enters a verdict.
tags: []
sources: []
created: 2026-08-05T01:37:13Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/_index|..]]

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/README|README]]: Rerun instructions and leg inventory for the batch subject-1 harness preserved for L575.

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/reproducibility_attack.py|reproducibility_attack.py]]: ...

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/twin_consequence_attack.py|twin_consequence_attack.py]]: ...

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/verify.py|verify.py]]: ...

***

The independent harness preserved for L575's corner re-verification.
verify.py judges a frozen commit through five exact-integer legs — G2
endpoints, the strict 4c guard, the frozen author rerun, the
window-floor cap, and the core cap reproduction — each with a
verdict-flipping planted control; reproducibility_attack.py and
twin_consequence_attack.py attack the reproducibility and
twin-consequence surfaces; README carries the rerun contract.

`verify.py`, `reproducibility_attack.py` and `twin_consequence_attack.py`
reproduce the claim as it stood on 2026-07-30: the author rerun leg expects
the 28 PASS rows of that date, where the current evidence prints 32, and the
two attack legs exhibit sentences since repaired. All three are declared
historical and are not rerun.
