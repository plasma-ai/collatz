---
name: theory/g0_cycles/L2820_equal_clock_state_descent/_proof
desc: "Equal-clock state exchanges, full conductor equivalence and an infinite primitive positive rational family."
tags: []
sources: []
created: 2026-10-28T20:12:26Z
updated: 2026-10-28T20:12:26Z
---

# theory/g0_cycles/L2820_equal_clock_state_descent/_proof

Use the carry notation of
[[theory/g0_cycles/L2817_weighted_trace_admission/_index|L2817]]. The
two triples are

\[
\begin{aligned}
u_P&=(1,1,1,1,1,1,1,1,3,1,4,1,2,2,3),\\
v_P&=(2,1,2,1,2,5,1,1,1,1,2,1,1,2,1),\\
f_P&=(1,1,1,1,1,1,3,2,1,2,1,1,1,6,1),\\
u_N&=(1,1,1,1,1,1,1,2,1,1,3,1,6,1),\\
v_N&=(2,1,2,1,5,1,1,2,1,1,1,2,1,1),\\
f_N&=(1,1,1,1,1,2,1,2,1,1,3,3,3,1).
\end{aligned}
\]

Their carry triples are (21424235,208180973,28700651) and
(7201913,61065551,8533433). At the respective counts (15,24) and
(14,22), each obeys C(u)=4C(f)-3E and C(v)=4C(f)+3E. Equivalently,

\[
 F_{u,d}(4z+3d)=4F_{f,d}(z)-3d,\qquad
 F_{v,d}(4z-3d)=4F_{f,d}(z)+3d.
\]

The two states (4,3,4,-3) and (4,-3,4,3) exchange at each block.
For an odd list define U=u_1 v_2 u_3 ... u_r, V=v_1 u_2 v_3 ... v_r,
and F=f_1...f_r. State composition gives the same identities for U,V,F.
Writing their common counts (t,R), a=3^t, b=2^R and D=b-a, one gets

\[
 C(UV)=aC(U)+bC(V)=E(4C(F)+3D),\qquad D(UV)=DE.
\]

Consequently q(UV)=q(F), with complete prime powers. The anchors are
x=4z+3d and y=4z-3d. L2817 supplies all-phase admission and positivity
at the same forcing. The state rows, equivalently the literal words
retained with their phase, reconstruct every source phase. The inverse
is asserted only for admitted decorated pairs.

The target contains differing exponents, so cannot be a fixed orbit.
For a primitive source, its actual period is 2t and the target's is at
most t. This pays the original period rank even if a maximum rises.

For an infinite family put

\[
 \sigma_N=3^{14}/2^{22}>1,\qquad
 \sigma_P=3^{15}/2^{24}=(3/4)\sigma_N<1.
\]

For odd prime r>=3 choose the least b in 1,...,r-1 with
Lambda=sigma_N^r(3/4)^b<1, and put a=r-b. Existence follows from
sigma_N sigma_P^2<1. Then 3/4<Lambda<1. Order the blocks by taking P
when the current multiplier is at least 1 and N otherwise, until one
kind is exhausted; use the remaining kind thereafter. All prefix
multipliers stay between 3/4 and sigma_N, including after exhaustion
by monotonicity toward Lambda.

Let k_0 be the smaller of C(f_P)/2^24 and C(f_N)/2^22, and let gamma>0
be the least prefix multiplier 3^j/2^S over the four fixed source
blocks, including empty and full prefixes. Every cyclic segment
multiplier is at least 9/(16 sigma_N). Expanding the positive affine
fixed-point sum at any target block boundary gives

\[
 z_i\geq\frac{9r k_0}{16\sigma_N(1-\Lambda)}
       >\frac{9r k_0}{4\sigma_N}.
\]

Every source boundary is 4z_i+3 or 4z_i-3 at unit forcing, and all
within-block additive constants are nonnegative. For all sufficiently
large r the lower bound inside parentheses is positive, giving

\[
 \min(UV)\geq\gamma(9r k_0/\sigma_N-3)\longrightarrow\infty.
\]

For smaller r positivity follows directly from positive rotated carries.
Each pair u_B,v_B contains exactly one exponent 5, so UV contains r
occurrences. A repetition factor divides prime r; it cannot equal r,
since the total length 28r+2b is not divisible by r. Thus UV is primitive.

A separate contracting triple illustrates full conductor arithmetic:

\[
\begin{aligned}
u_p&=(1,1,1,1,2,1,2,1,1,1,4,1,2,2,3),\\
v_p&=(2,1,3,3,1,2,1,2,1,1,2,1,1,2,1),\\
f_p&=(1,1,2,1,1,1,1,2,1,1,3,1,1,6,1).
\end{aligned}
\]

It satisfies the same identities, with C(f_p)=29313011=13*2254847
and D=2428309=13*186793. Both its source and target have conductor
186793: it cancels 13 and retains 186793. This is a different source
from the word (1^12,2,3,7); it says nothing about removing that word's
denominator or about an ordinary integer source.
