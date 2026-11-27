---
name: theory/g0_cycles/L2001_constant_height_residual_census/_proof
desc: "Complete seed and reversal graphs exclude a return through a reversal at each stated height."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2001_constant_height_residual_census/_proof

***

The reduction in
[[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_index|L1082's proof]]
applies at any fixed $H$. Put $b=3^{\nu_3(2^H-1)}$,
$c=(2^H-1)/b$. If $M\mid\rho(w)$, there is a closed walk on nonzero odd
integers with normal edge

$$W\longmapsto f(W)=\frac{3W-c}{2^{\nu_2(3W-c)}}$$

and reversal edge $W\longmapsto-f(W)$ permitted only if the valuation
exceeds $H$. It visits an odd seed $0<3W<c$ and has an odd number of
reversal edges in its closed half word. A normal-only closed path cannot
supply the required walk.

## Complete exploration and its arithmetic bounds

For every seed, the first normal successor is negative; negative values
remain negative under $f$. The checker marks every visited negative value
of magnitude less than a chosen integer $K$ in a bitmap. Above $K$ it
continues the exact walk until a previously marked value is reached; a
per-seed traversal cap causes failure if this does not occur. It records
every reversal-eligible vertex encountered. Thus no negative part of a
seed path is dropped just because it is above the bitmap range.

For each recorded eligible vertex, it traverses the entire normal orbit
of its reversal output, finding the transient and cycle by Brent's exact
algorithm. It adds every eligible vertex on these paths to the same list
and repeats until all recorded outputs have been inspected. This is
equivalent to full reachable-graph closure: any path consists of a seed's
normal segment followed by such normal segments between reversals.

The implementation uses signed 128-bit integers and requires
$|W|\le2^{120}$ before computing $3W-c$. Here $H\le36$ and $c<2^{36}$,
so the intermediate absolute value is below $2^{122}$, well below the
signed limit. It rejects a zero numerator. The division is exact integer
division by a representable power of two. Bitmap indices lie below $K/2$;
the input multipliers are at most 16, so $K<2^{40}$ and the indices fit
their 64-bit type. The eligible list is bounded explicitly by 4096.
The normal-cycle detection and transient search each have a cap of
100 million steps, and exponent totals are consequently far below the
signed 64-bit limit. Every cap or failed allocation is an error, not a
proof verdict. Thus a successful run checks every required operation in
its declared arithmetic domain.

The complete eligible counts are:

| $H$ | Eligible vertices | Normal paths from reversal outputs |
| ---: | ---: | --- |
| 21 | 0 | none |
| 22 | 0 | none |
| 23 | 2 | no eligible vertex |
| 24 | 0 | none |
| 25 | 1 | no eligible vertex |
| 26 | 1 | no eligible vertex |
| 27 | 1 | no eligible vertex |
| 28 | 0 | none |
| 29 | 1 | no eligible vertex |
| 30 | 0 | none |
| 32 | 0 | none |
| 33 | 1 | no eligible vertex |
| 34 | 0 | none |
| 36 | 0 | none |

No reversal edge can be followed by another reversal
and return to its starting eligible vertex. Hence there is no closed
walk containing a reversal. This proves the assertion at every stated height.
