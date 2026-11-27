---
name: theory/g2_divergence/L4533_three_divisible_companion_guard
title: "An original three-divisible companion guard"
desc: "A depth-eight source on one explicit three-divisible congruence class joins an early B point and pays the original exponent-nine height."
tags: []
sources: []
id: L4533
statement: |
  Let T be the positive shortcut Collatz map, d(n)=v2(n+1),
  J(n)=(n+1)^9/2^(8d(n)), and B(x)=x+Tx+T^2x-T^4x-T^5x.
  If n>0, n=15775 mod2^14, and n=129 mod729, then
  m=(4352n-2265)/729 is a positive integer of depth eight,
  follows the literal word 1111111100001001110010 to B(T^9 n),
  and satisfies J(m)<8*(544/729)^9*J(n)<(23/40)*J(n).
  The least positive joint representative is n=10321311, with
  m=61616383. If the entire input future from T^9 n consists
  of unit-gap depth-two or depth-three returns, m is divergent H2.
  The original ternary guard is a class of multiples of three;
  its coverage of an arbitrary counterexample minimum is not asserted.
status: proved
tier: 0
depends_on: [L4500]
created: 2026-10-27T12:35:00Z
updated: 2026-10-27T12:43:01Z
---

# An original three-divisible companion guard

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4533_three_divisible_companion_guard/_proof|_proof]]: Exact word composition proves the affine source, original ternary condition and height gain.

***

**Standing.** Author-recorded construction by Plasma AI, tier 0.
No independent review, actual divergent example, or whole-L528
exclusion is asserted.

The source is about six times the input in ordinary size. Its smaller
odd part and greater depth pay the proper height. It does not require
an odd predecessor of the original multiple of three: it joins a
literal companion point instead.

**Dependency role.**
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500 supplies divergence and H2 under the entire D23 continuation hypothesis]].
The source word alone supplies neither property on arbitrary H2 data.

The original class is distinct from the one-modulo-three family in
[[theory/g2_divergence/L4530_guarded_tenth_delay_source/_index|L4530]].
It also works for every integer exponent $p\ge9$ in place of nine,
since its odd-part ratio is less than one. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|whole-target sketch]]
keeps the remaining arithmetic and profile coverage open.

## How to verify

Read the [proof](_proof.md) and run the shared exact entry point:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4532_stable_height_minimum/evidence/main.py
~~~

## Roadmap

The guarded construction is complete at author standing. It supplies
one original ternary class, not an unrestricted supplier.
