---
name: theory/g0_cycles/L2065_constant_height_local_cost_potential/_refutation
desc: "Refutation of L2065: The proposed endpoint-power cost bounds fail on open integer blocks with actual positive odd ordinary lifts."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# theory/g0_cycles/L2065_constant_height_local_cost_potential/_refutation

***

For each exponent $j$ the following exact blocks violate the inequality.
Their complete exponent arrays are retained in
`wiki/research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/evidence/assets/local_cost_words.json`.
The last exponent is $H+1$ and is the only reversal; all other letters
are normal. The columns $n,A$ are the length and exponent total.

| $H$ | $j$ | $n$ | $A$ | $u$ | $v$ |
|---:|---:|---:|---:|---:|---:|
| 11 | 0 | 49 | 95 | 438379 | 1 |
| 11 | 1 | 133 | 234 | 20361215 | 1 |
| 11 | 2 | 213 | 365 | 50419327 | 1 |
| 47 | 0 | 171 | 334 | 22600798096547830783 | 1 |
| 47 | 1 | 520 | 920 | 174614945937520315361716994543 | 1 |
| 47 | 2 | 1349 | 2304 | 215926845380509121201048798382523597978071245631559 | 1 |

Write $L=\prod_{e_i\ge3}(2^{e_i}-1)$ and
$Q=2^{\#\{i:e_i=1\}}3^{\#\{i:e_i\ge3\}}$. The exact replay checks
$Lu^j<Qv^j$ in each row. For the first row,
$L=43386627375<Q=73383542784$. For the height-11 square row,

$$Lu^2=808364995295422869423503561644045061632842443994140625$$
$$<1261100191629577688847265375665491634667811477485780992=Q.$$

To verify that these are ordinary local pairs, set $B=2^H$, $c=B-1$,
$N=3^n$, $q=2^A$, $R=\sum_{i<n}3^{n-1-i}2^{e_0+\cdots+e_{i-1}}$
and $T=2^{A-H}$.
The difference replay checks $Nu+qv=cR$. Solve

$$X'\equiv v+B\pmod{2B},\qquad TX'\equiv R\pmod N,$$

and increase $X'$ by multiples of $2BN$ until the required positive cone
holds for the initial pair. Define

$$Y=(TX'-R)/N,\quad X=BY+u,\quad Y'=(X'-v)/B.$$

These satisfy both literal block equations. The evidence additionally
replays every ordinary step, checking both exact branch valuations,
positivity, oddness, the cone, and the indicated final pair. Thus this is
not an assertion that endpoint integrality alone implies intermediate
integrality. The deterministic construction also chooses the two source
values prime to three.

The arrays were obtained from inverse normal paths into a short reversal
ending at $v=1$; the discovery search is not required for verification.
Every verdict uses integer multiplication and forward replay.

These are open blocks, not closed sources or certified reachable return
components. Their outputs are small. They refute paying for *each* block
by any of the three stated endpoint powers; they do not refute a condition
restricted to large outputs, another endpoint function, or a function on
the actual globally reachable component. In all six ordinary lifts the
smaller source value decreases. The full integer-source target is unrefuted.


**Verification record.** Author-recorded argument and exact author checks; no independent review.
