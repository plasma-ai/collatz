---
name: theory/g0_cycles/L2447_equal_total_mixture_exclusion
desc: "A positive weighted charge excludes mixed equal-total block cycles when the numerator difference is coprime to the geometric conductor factor."
tags: []
sources: []
id: L2447
statement: |
  Let U,V be positive exponent words with equal length k>=1 and
  exponent sum a. Put b=2^a, c=3^k, n=N(U), e=N(V)-N(U), where
  N(w)=sum_j 3^(|w|-1-j)2^(sum_(i<j)w_i). For t>=2 define
  S_t=sum_(i=0)^(t-1)b^i c^(t-1-i). If gcd(e,S_t)=1, no mixed
  word over U,V of t blocks has an ordinary integer fixed point
  under its 3x+1 affine word map. In particular this holds for
  every t>=2 when e is a nonzero signed product of powers of two
  and three. Consequently, changing exactly one adjacent pair
  of exponents whose values differ by one in U^t, t>=2, cannot
  produce an ordinary integer cycle word, including a change
  across a cyclic copy boundary.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:20:01Z
updated: 2026-10-27T17:05:35Z
---

# theory/g0_cycles/L2447_equal_total_mixture_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2447_equal_total_mixture_exclusion/_proof|_proof]]: Full conductor divisibility forces a proper positive subsum to be a multiple of its entire geometric sum.

[[theory/g0_cycles/L2447_equal_total_mixture_exclusion/evidence/_index|evidence/]]: Complete short adjacent-exchange mixtures, full geometric-charge identities, cyclic seams and ordinary comparison controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
exact divisibility and strict positive-charge argument. It is uniform
in the two blocks, their lengths and the number of copies, and makes
no minimum-height or primitive-period assumption.

This supplies a direct closed-source exclusion for periodic
backgrounds in the
[[research/g0_cycles/integral_return_folding/coupled_cycles|one-defect
folding problem]]. The unbounded number of copies creates no new
gap here. Several defect words with different numerator differences
are covered under the additional width condition of
[[theory/g0_cycles/L2448_bounded_charge_rigidity/_index|bounded-charge
rigidity]]. Arbitrary unequal-total backgrounds remain outside both
arguments.

From the repository root, run:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2447_equal_total_mixture_exclusion/evidence/main.py
```

## Roadmap

The stated exclusion is complete at author standing. No equal-total
two-block coding with the required coprimality is supplied for an
arbitrary ordinary countercycle; the whole L526 target remains open.
