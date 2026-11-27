---
name: theory/g0_cycles/L2280_short_dyadic_return_exclusion/evidence
desc: "Exact finite checks of short return maps, mechanical carry gcds, omitted returns, rational overlap, and integer controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T14:00:45Z
---

# theory/g0_cycles/L2280_short_dyadic_return_exclusion/evidence

[[theory/g0_cycles/L2280_short_dyadic_return_exclusion/_index|..]]

[[theory/g0_cycles/L2280_short_dyadic_return_exclusion/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2280_short_dyadic_return_exclusion/evidence/main.py`
from the repository root. The script uses exact integers and fractions
and the shared Checker, with failure preserved under Python optimization.
It takes seconds and needs no private data or external service.

The finite word check covers every binary block word of lengths 2
through 12. Among positive-conductor words, it checks primitive
rational cycles satisfying the stronger separation 4a-3z>1/2 for
the rank rotation and gcd dividing 11. This is a countertest of the
proof mechanism, not the infinite proof. The script also checks the
literal returns 27 to 31 and 55 to 47, a full-return order failure
at scale 7, and the PPQQ rational overlap example. The 3x-1 cycles
through 5 and 17 and 5x+1 cycles through 13 and 17 are reconstructed
through their own literal normalized maps.

The [proof](../_proof.md) establishes all scales and periods without
a computational premise. All checks here are author checks.
