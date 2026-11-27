---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/unequal_tail_lifts
desc: "Equal-anchor tail overlaps lift to actual early heads with unequal global counts and lengths; the first-reset overlap does not cover every source."
tags: []
sources: []
created: 2026-10-27T12:14:27Z
updated: 2026-10-27T12:22:39Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/unequal_tail_lifts

***

This is a specialization of the
[[theory/models_computation/pair_trace/L6031_center_bridge_height_bound/_index|exact center-bridge identity]],
with unrestricted changes of global count and length. It supplies actual
families, not a universal selector. All arguments and checks have author
standing.

Let $u,v$ have equal length $h$ and satisfy

\[
 F_u(-1)=F_v(-1),\qquad \Delta=\#1(v)-\#1(u)>0.
\]

Suppose a positive integer $n$ literally follows $W=1^D u$, with
$u$ beginning in zero. Then $n+1=2^Dq$ for a positive odd integer
$q$. For an integer $e$ set

\[
 c=\Delta+e,\quad V=1^{D-c}v,\quad
 m+1=\frac{3^e(n+1)}{2^c},\quad
 \gamma=\frac{2^c}{3^e}.
\]

The conditions are $D\geq c$, $v_3(n+1)+e\geq0$, and
$\gamma>1$. They make $m$ an integer. Equal-anchor affine
substitution gives $F_V(m)=F_W(n)$, with

\[
 M=|W|-c,\qquad P=\#1(W)-e,\qquad
 2^M F_W(n)-C_V=3^Pm.
\]

Integer endpoints force every prescribed parity: the first wrong
letter would introduce a binary denominator that no later letter
could remove. Nonpositive integers cannot reach the positive endpoint,
so $m>0$. The displayed source formula and $\gamma>1$ give $m<n$.
This retains the whole incoming conductor, including the extra odd
symbols when $e<0$. If $e\geq1$, $m\equiv-1\pmod3$ automatically;
for $e\leq0$, unit status is an additional exact cofactor test.

Two useful overlaps are

| $u$ | $v$ | $\Delta$ | Common anchor image |
| --- | --- | ---: | --- |
| 01000001 | 01011100 | 2 | $125/256$ |
| 01000000000001 | 01001101001100 | 4 | $8189/16384$ |

Their affine maps are respectively $(9z+134)/256$ and
$(81z+206)/256$, and $(9z+8198)/16384$ and $(729z+8918)/16384$.
For $u=01,0^k1$, every prefix of $1^Du$ is noncontracting exactly
when $3^{D+1}\geq2^{D+k+2}$. The thresholds are $D=10$ at $k=5$
and $D=20$ at $k=11$. Its finite even-step sum is

\[
 E_t=\frac{2^{k+2}-1}{3}(2/3)^D\longrightarrow0.
\]

Thus these constructions can operate with arbitrarily small finite
completion excess. Such a finite prefix is not a divergent source.
At $D=10$ for the first overlap, the following complete unit heads
give concrete count and length changes:

| $e$ | Original $n$ | Donor $m$ | Original $(t,O)$ | Incoming $(M,P)$ | Gain |
| ---: | ---: | ---: | --- | --- | --- |
| 1 | 183295 | 68735 | (18,12) | (15,11) | $8/3$ |
| -1 | 445439 | 74239 | (18,12) | (17,13) | 6 |
| -3 | 2018303 | 149503 | (18,12) | (19,15) | $27/2$ |

All have $E_{18}=130048/177147<1$. In the last row, the incoming
head is longer and has three extra odd symbols; source bit 10 changes
while the original finite prefix is noncontracting.

The first-reset supplier is false. At $k=6$ the nine-symbol word
$u=010000001$ maps $-1$ to $253/512$. Among all $2^9$ words,
exactly $000000001$ and $010000001$ have this image; their maximum
odd count is two, equal to the original. The positive source
$2^{63}-1$ actually realizes $1^{63}u$ with every prefix
noncontracting. This excludes an improved equal-length tail at that
reset; it does not exclude a later tail, another anchor or another
incoming length. A bounded unsuccessful extension is not an all-tail
absence proof.

At this same fixed source, a later overlap does give an actual repair:
$n=2^{63}-1$ at time 139 receives
$m=27\cdot2^{58}-1=7782220156096217087$ by a head of length 134.
The original and incoming odd counts are 98 and 95, so the gain is
$32/27$. Their common endpoint is 757884965858072627145050.
Every original prefix through 139 is noncontracting. Removing the
initial runs of 63 and 58 odd symbols leaves two 76-symbol tails
with equal image at $-1$ and count difference two; this is the same
lift formula with $e=3,c=5$. The full tails and conductor are checked
in the retained helper. Thus the first-reset counterexample does not
extend even to all later tails of this one source. No earliest-gain
or all-source claim is made.

For multiplier five the corresponding odd fixed anchor is $-1/3$.
The first pair's images are $389/768$ and $1061/768$; the second
pair's are $24581/49152$ and $76229/49152$. Neither overlap
transplants. The minus cycle $5,7,10$ has no long initial odd run
of the lengths required by the noncontracting families. These tests
supply no convergence estimate on either control.

The [shared evidence](evidence/_index.md) replays 228 full-guard lifts,
the three displayed rows, all 512 first-reset words, the later 76-symbol
overlap and both five-map anchor comparisons. The proposed repair is to vary tails and transport
to later endpoints; its missing input is still an actual occupied
gaining cell for every fixed unresolved source. The
[negative-anchor construction](negative_anchor_corridors.md) retains
that freedom while exposing the cost of fixed-endpoint compression.
