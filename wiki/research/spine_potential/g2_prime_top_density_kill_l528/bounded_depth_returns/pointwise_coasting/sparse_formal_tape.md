---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/sparse_formal_tape
title: "Sparse shallow checkpoints in a polynomial formal tape"
desc: "A forced-bit formal construction separates qualitative H2 from the quantitative shallow-checkpoint supply required by the pointwise consumer."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:09:50Z
---

# Sparse shallow checkpoints in a polynomial formal tape

***

This construction is a formal parity tape, not an ordinary infinite orbit.
Its purpose is to test the checkpoint-frequency premise in
[[theory/g2_divergence/L9335_shallow_window_transport/_index|L9335]].
The construction and asymptotic argument are author-recorded; the executable
probe checks only its explicitly finite prefix.

Here $d_t$ counts the consecutive 1s beginning at position $t$, and
$D(t)=\sup_{h\ge0}(3d_{t+h}-2h)$. These are prescribed-word quantities;
they do not assert literal parities of one fixed ordinary source.

Begin with 512 copies of $110$, then use the multiplier controller that
appends $110$ when $P_t<(t+1)^4$ and $10$ otherwise, until reaching
$2^{12}$. At the beginning of stage $j\ge12$, near time $2^j$, append
one parity bit opposite to the least-residue endpoint's parity. This forces
the next binary source digit to one. Append the finite binary word obtained
by removing the leading 1 from the binary expansion of $j-10$, followed by
zero. Then append $2j$ copies of $110$. Between this reset and the next
stage append blocks $1^j0^E$, where $E$ is the least nonnegative integer
that brings $P$ below $(t+1)^4$. Finish each block before beginning the
next stage. All threshold comparisons are exact integer comparisons.

The reset changes $\log_2P$ by $2j\log_2(9/8)+O(\log j)$; the next
odd block changes it by $j\log_2(3/2)$. Their sum is

$$
(5\log_2 3-7)j+O(\log j)<j
$$

eventually, since $3^5<2^8$. Consequently $E\le j$ for all sufficiently
late blocks, including the first one after a reset. Ordinary blocks have
$E=j\log_2(3/2)+O(1)$. The least-$E$ rule returns their endpoint
multiplier to a constant factor of $t^4$; throughout the resets and blocks
the loose bounds $t^3/16\le P_t\le16t^6$ hold eventually. Thus the
formal completion sum converges. The inserted enumeration makes the tape
word complete. Its forced source digits are unbounded, so it has no
ordinary nonnegative infinite realizer.

The anchor immediately after the inserted word has $6j$ following reset
steps with depth at most two. The next depth-$j$ run is too far away to
contribute a positive envelope score; later stages are still farther away
and have only logarithmically growing run lengths. Hence these anchors have
full depth envelope at most six, providing qualitative H2.

Away from a reset and the last long block before it, a depth-$j$ run has
another such run after at most $j$ zeros. If $r$ odd steps remain in the
current run, then

$$
D(t)\ge\max(3r,3j-2(r+E))\ge3j/5.
$$

In the following zeros, the next run gives $D(t)\ge j$. For every fixed
$V$, only $O(j)$ positions in stage $j$ can therefore have $D(t)\le V$.
Their cumulative number is $O((\log T)^2)$, far below the required
$T^{133/143}\log T$ scale.

The initial prefix and large later multipliers also retain
$2^{2-d_t}P_t\ge1$. Indeed the initial $110$ repetitions satisfy it
directly; later the run bound is $d_t\le\log_2t+O(1)$ while the
multiplier has the stated cubic lower bound. The finite transition region
is covered by the controller's large initial multiplier. For any prescribed
finite word prefix, sufficiently large positive representatives of its
source residue then have no smaller forward stable order: the coefficient
of $n+1$ in the shifted odd-part expression is at least $1/4$, with
nonnegative deposits and strict increase after the first even step.
These are finite lifts, not a fixed ordinary infinite source.

The [exact probe](evidence/_index.md) builds 131083 positions, checks the
loose polynomial bounds after $2^{12}$ and the five forced bits, and computes
finite envelopes. The first four dyadic shallow counts for $V=6$ are
62, 74, 84, 82. The next full stage and the logarithmic run bound insulate
these counts from the infinite continuation. The infinite conclusions use
the argument above; finite counts alone cannot prove them. None refutes the
missing ordinary-source frequency theorem.
