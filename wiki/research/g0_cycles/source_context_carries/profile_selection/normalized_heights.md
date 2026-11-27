---
name: research/g0_cycles/source_context_carries/profile_selection/normalized_heights
desc: "Complete bounded-height optimization removes a peak restriction and identifies native same-count minima."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:02:00Z
---

# research/g0_cycles/source_context_carries/profile_selection/normalized_heights

***

[[theory/g0_cycles/L13141_normalized_profile_minimum/_index|L13141]]
is the complete normalized-height theorem. Align any integer
target at its minimum and integrate
$H_{i+1}-H_i=f_i-e_i$. Normalization gives
$$
\min H=0,\qquad \max H\le A-K.
$$
The carry $u=2^HY-X$ is integral and nonnegative by positive
inversion. Strict phase-zero reduction implies $H_0>0$.

For each root $r=1,\ldots,A-K$, min-plus transfer keeps the least
weighted cost at each state (last height, zero seen, residue mod
the whole $G$). It enforces the final seam, a zero, and residue
zero. State equality gives identical future options, so dominance
is exact. For optimum $C_r$, strictness is precisely
$$
C_r<G(2^r-1)X_0.
$$
The fixture implementation explicitly refuses moduli above two
million; none of the declared cases is omitted. The theorem has
no modulus cap.

The eighteen-letter binary obstruction has forcing 7493 and
minimum 27095. A height-two peak lowers it to 13291 with maximum
138145. For the source
$$
e=(1^8,2,2,1^5,3,7),\quad (K,A)=(17,27),\quad
c=14303,\quad G=355,\quad X_0=386593,
$$
every peak at heights one through ten fails, exhausting peaks by
the height bound. Unrestricted heights instead give
$$
H=(2,2,2,2,2,2,2,2,2,1,0,1,1,1,3,4,4)
$$
and target
$$
f=(1,1,1,1,1,1,1,1,1,1,2,1,1,3,2,3,5).
$$
Cost 409540425 is below threshold 411721545. The minimum becomes
385057 and maximum 38863411. The maximum height is away from
the minimum, outside the peak family. The complete transfer retains
169528 states. These results are
[[theory/g0_cycles/L13142_native_height_repairs/_index|L13142]].

No same-count target lowers the new source. A forcing-355
least-maximum fixture instead lowers its minimum from 30449 to
11293 and then stops. This does not change the different
least-maximum conclusion of
[[theory/g0_cycles/L2649_near_cell_selection_controls/_index|L2649]].
Both minima divided by forcing are below 33, so neither refutes
a separate strict $33c$ guard.

[[theory/g0_cycles/L13144_native_repeated_minima/_index|L13144]]
includes independent direct checks of all 192528 odd inputs below
385057 and all 5646 below 11293 at counts $(17,27)$. Small cases
also agree with exhaustive normalized height tuples. General
[repeated-source heights](repeated_returns.md) escape the one-lap
native minimum, while [all-two padding](padding_obstruction.md)
has a uniform obstruction. Ordinary selection remains open.
