---
name: theory/models_computation/pair_trace/L6046_negative_boundary_offset/_refutation
desc: "A complete finite donor pool certifies negative offset before first gain, and a whole-conductor lift pays one ternary subfamily."
tags: []
sources: []
created: 2026-10-27T19:46:00Z
updated: 2026-10-27T19:46:00Z
---

# theory/models_computation/pair_trace/L6046_negative_boundary_offset/_refutation

For a chronological word $a$, compute its carry by starting at zero
and replacing $C$ by $3C+2^j$ at each odd letter in position $j$.
This gives the two displayed carries, and (1) follows by substitution.
Solving $3^{10}n+C_w=0\pmod{2^{15}}$ gives the displayed binary
residue. Both complete integer paths at $51327$ are replayed by the
evidence, including every intermediate parity.

## Complete unrestricted tightness check

The monotone original quantity $J_t=(x_t+1)/A_t$ satisfies
the price inequality $\gamma(m+1)\leq J_t$ for every actual
incoming source. At time 32 it is

\[
 J_{32}=\frac{178979877158912}{3486784401}<51331.
\]

Consequently every possible strict gain through time 32 starts
below 51331. The evidence closes the trajectories of **every**
integer source $1\leq m\leq51330$, allowing all incoming lengths
and odd counts. Each trajectory reaches the cycle $1,2$; the exact
cycle clock $3/4$ only attenuates subsequent heads. None of the
original endpoints through time 32 belongs to that cycle. Thus no
unexamined later visit can reach one of those endpoints.

For every meeting, the exact relative clock is compared to one.
There are no gains through time 20, and the complete first-gain list
at time 21 is

| Source | Incoming length | Incoming odd count | Relative clock |
| --- | --- | --- | --- |
| $30831$ | $6$ | $5$ | $32768/19683$ |
| $46247$ | $5$ | $4$ | $65536/59049$ |

The original word at that time has length 21 and count 14.
The same finite replay certifies first descent at time 32.
This is a complete finite certificate, not an extrapolation from
bounded incoming counts or a sample of possible donors.

## Paying the negative boundary

Four initial odd steps satisfy

\[
 F_{1111}(m)=\frac{81m+65}{16}=4n-1
\]

exactly when $m=64n/81-1$ and $81\mid n$. For the original
binary cylinder the displayed source is positive and smaller than
$n$. Composing with (1) gives

\[
 2^{21}F_w(n)-C_{1111v}=3^{14}m,
 \qquad \gamma=\frac{3^4}{2^6}=\frac{81}{64}.
\]

The entire integer guard implies every parity in the incoming word;
the evidence additionally replays it at the named witness. Its source
may be nonunit, and no unit-source conclusion is inferred without
checking that separately. The counterexample $51327$ is not divisible
by 81, so this one payment does not cover it.

For the five-plus branches, $4C_w-C_v=3\pmod5$, whereas the
required term $-5^{10}$ is zero modulo five. Thus the same tail
identity already fails its first incoming guard in that control.
Reflection changes the sign of the offset for the three-minus map;
neither identity supplies an all-start statement for its positive
cycle. The proofs and finite computations have author standing only.
