---
name: theory/g0_cycles/L9072_unrestricted_rational_carry_supplier/_refutation
desc: "The nonzero closed-carry existence assertion fails for a positive binary rational source."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9072_unrestricted_rational_carry_supplier/_refutation

***

Take w=112111121212222222222 and cut its primitive word at the
minimum. The exact data give G=200063,delta=33587 and native
minimum X_0=151685. The full finite seed set has75842 multiples
of4 with0<c_0<303370. Each seed is propagated using the deterministic
recurrence2^e_i c_(i+1)=3c_i+delta*(c_i mod2). Every seed either
violates an integrality or parity condition or fails complete closure.
No seed is accepted. util/cyclic_carries.py replays all of them;
the entry point requires the exact seed count and zero accepted rows.

This is a native rational source, not an ordinary positive integer
source. It fails the weak necessary quotient size screen for
nontrivial ordinary sources. The contrasting weak-size source
12111212221222122 has G355,delta14303,minimum X_0=1144325;
among572162 seeds it has13 carries, all exact-G. Neither finite
result settles ordinary nonzero-carry existence.
