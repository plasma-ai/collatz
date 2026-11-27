---
name: theory/g0_cycles/L11645_large_exponent_pair_escape/_proof
desc: "Large source-selected dyadic exponents escape a native period-15 pair terminal. Exact proof and finite verification scope."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11645_large_exponent_pair_escape/_proof

***

The claim is an explicit finite construction. The source phases are determined
by x_0=d*C(w)/(2^24-3^15) and the literal rows
3*x_i+d=2^e_i*x_(i+1), with all phases odd. Reconstruction gives source
minimum 50325527, maximum 134002709, and

    x_8=88525703, x_12=57936259,
    x_14=133391969, x_7=58207699.

The two seed formulas in the statement are positive odd integers. Exact gcd
calculation gives 186793 for each. Since this gcd is odd, dividing every
state and d by it conjugates the whole literal trajectory to forcing 13,
with unchanged valuations and primitive period.

The deterministic replay follows both reduced integer trajectories until
first repetition. The first has transient 4638 and primitive return word
(2,2,1,1,2); the second has transient 9014 and word (4). Reconstructing each
cycle from its carry and determinant verifies every literal row and the
primitive period. Multiplying the first cycle's extrema back by 186793 gives
minimum 52862419 and maximum 121975829. The second cycle is the single
native state 186793. Their unit conductors are exactly 13. Neither is the
distinguished fixed point d, and both periods are below 15.

This is a finite computational proof with exact integers. The complete replay
is in `wiki/research/g0_cycles/nonaffine_words/source_coupling/evidence/pair_seeds.py`,
using `util/large_exponents.py` and the shared literal arithmetic named there.
The latter enumerates powers of 2 modulo 186793, obtains order 46698 and
selects the displayed exponents from the source ratios. No cached target or
trajectory output is an input. Its guards fail loudly if closure is not found.

The seeds exceed the source height. No bounded-height obstruction is refuted,
and no ordinary unit-forcing integer source or uniform inverse is supplied.
