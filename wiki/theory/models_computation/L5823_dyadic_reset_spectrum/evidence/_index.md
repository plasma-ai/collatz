---
name: theory/models_computation/L5823_dyadic_reset_spectrum/evidence
desc: Independent forward enumeration checks dyadic spectra and extrema, and literal integer replay checks the retained large packet witnesses.
tags: []
sources: []
created: 2026-10-27T10:24:30Z
updated: 2026-10-27T10:24:30Z
---

# theory/models_computation/L5823_dyadic_reset_spectrum/evidence

[[theory/models_computation/L5823_dyadic_reset_spectrum/_index|..]]

[[theory/models_computation/L5823_dyadic_reset_spectrum/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5823_dyadic_reset_spectrum/evidence/main.py
```

The entry point uses exact integers and rational arithmetic, with no external
inputs. It compares the complete inverse recurrence with independently
generated formal forward images at every candidate dyadic value through
denominator exponent $12$. It checks the claimed extrema against every
forward image through exponent $18$, the explicit missing weights and
forced-$P$ lifts, the two retained packet certificates, and the native
control basins. Expected runtime is seconds. Finite checks do not prove
universal original-index capture; the recurrence's infinite scope is supplied
by denominator induction in the proof.
