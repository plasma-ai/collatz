---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/seed_height
title: Primitive height measured by the actual affine prefix
desc: A complete gcd-nine calculation compares original-seed surplus with the real height at
  a shallow plateau, with bounded additive loss.
tags: []
sources: []
created: '2026-10-26T05:52:49Z'
updated: '2026-10-26T05:52:49Z'
---

# Primitive height measured by the actual affine prefix

***

Suppose the tape after a full prefix (q,O,E_q) has r copies of 110 and
then an extra zero. In z=x+1 coordinates a 110 block satisfies
`f(z)+4=(9/8)(z+4)`. Its original-seed form is

```text
(A_raw,B_raw)=(3^O,E_q+4*2^q), M=q+3r.
```

Its evaluation at the tape seed has exact valuation M, because the extra
zero is its first mismatch with the periodic continuation. If the prefix
ends in `1^D0`, D>=3, its previous data (p,E_prev) give
`B_raw=3^D E_prev+9*2^(p+D)`. Thus its COMPLETE gcd is nine.

Follow the prescribed real affine word from z_0=4, retaining this as an
auxiliary trajectory. Put `P_q=3^O/2^q` and
`H_q=P_q+E_q/2^q+4`. Its primitive height h satisfies

```text
h=2^q H_q/9,
H_q <= z_q^(4)+4 <= 4H_q.
```

Consequently its original-seed surplus lies between

```text
3r-log_2(z_q^(4)+4)+log_2 9
and
3r-log_2(z_q^(4)+4)+log_2 36.
```

This comparison is uniform in the entire prefix length q. It pays that
prefix exactly instead of replacing it by a coarse multiple of elapsed
time. No identity between completions is used. For an actual positive
integer at the cut the nonzero local consumer is `2^(3r)<=z_q+4`.

[[theory/g2_divergence/L4900_balanced_excursion_two_period_supply/_index|L4900 applies this comparison to variable-multiplicity excursions]].
When k=1 or k=2 is fixed, the real shallow-anchor heights grow at most
as constant multiples of 4^j and 6^j, whereas available precision is
8^(j+9). That establishes aligned supply for these classes. It does
not force such a plateau on an arbitrary integer H2 orbit.
