---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/periodic_transport
title: "Common-slope banks at literal periodic boundaries"
desc: "The power bank transports with full C, past-denominator and macro-denominator charges, retaining seven different first-boundary fixtures."
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# Common-slope banks at literal periodic boundaries

***

Fix a past u, repetition count n and ordinary coefficient C.
Let (t,o,E_u) be its data and Q_p=3^o-2^t. The root and
endpoint are

```text
rho=(C*2^(nt)-E_u)/Q_p,
z_0=(C*3^(no)-E_u)/Q_p,
Q_p*Y_0=22C*3^(no)+B_p,   B_p=7Q_p-22E_u.
```

For actual future macros sharing denominator R and centre
numerators c_i, telescope (1) of L4778:

```text
Q_p*2^T*(R*Y_end+c_last)
 =R*22C*3^(no+O)+(R*B_p+Q_p*c_first)*3^O
  +Q_p*sum_i(c_(i+1)-c_i)*2^T_i*3^(O-O_i).          (1)
```

This independently derives the transport at fixed u,n,C.
The source coefficient is R*22C, the initial coefficient is
R*B_p+Q_p*c_first, and switches carry Q_p times their centre
difference. Their outside-S cores are paid before any justified
common-gcd refund. A zero initial coordinate is omitted.

The boundary convention is that of
[[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|L4100's greedy good-root reduction]]:
b(z)=floor(log_2 z), K_b=min{k:3^k>2^(b+1)}.
All earlier cuts fail accumulated odd count >=K_b; the named
endpoint is the first crossing. The checker reconstructs the
positive integral root, verifies it is inverse-free and good,
replays the entire repeated past and verifies that first crossing.

| Past u | n | C | t/o | Accepted future |
| --- | ---: | ---: | --- | --- |
| 23 | 58 | 68 | 7/5 | empty |
| 23 | 59 | 76 | 7/5 | empty |
| 223 | 151 | 268 | 10/7 | 33 |
| 223 | 149 | 352 | 10/7 | 23 |
| 223 | 213 | 940 | 10/7 | 3 |
| 233 | 33 | 2512 | 11/8 | empty |
| 233 | 37 | 2044 | 11/8 | empty |

No future cuts are invented for an empty future. Treating each
nonempty whole future as one macro gives respectively
(R,source,initial) equal to
(473,2788808,-15631704), (115,890560,-1539648),
and (11,227480,-363528).

For u=223,n=149,C=352, the actual future 23 also admits the
zero-baseline pulse convention of L4778. Its coefficients are

```text
source=890560, initial=-2460744, pulse=105926040.
```

The lag-one filter replaces the pulse by
921096*243-921096*128. After the genuine common refund of
115, the source remains 890560, whose old-S core is 115.
These are exact integer checks from the original root.

At n=1, taking u to be an arbitrary primitive actual past
and C=z-rho already produces arbitrary primitive pasts.
Thus estimates with constants depending on u,C,R do not
supply general-root coverage. The
[[theory/g2_divergence/L4782_fixed_family_boundary_sparsity/_index|fixed-family counting estimate]]
also has family-dependent constants.

The [shared evidence](evidence/_index.md) checks all seven
guards and every displayed coefficient. It proves no uniform
growing-period price. Unrestricted H2 still includes depth-one
returns and arbitrary excursions absent from P5: for example
the depth-one positive return z=2 has centre -2. Finite
depth-four histories likewise do not imply a P5 extraction.
These are diagnostics, not divergent counterexamples.
