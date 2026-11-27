---
name: theory/g2_divergence/L4934_bounded_count_full_depth_obstruction/_proof
title: "Proof of L4934"
desc: "Two explicit infinite formal tapes have count discrepancy at most eleven and growing gains, yet only one has cofinal bounded complete depth; bounded ordered-zero displacement gives a valid stronger transfer."
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# Proof of L4934

***

## Explicit infinite tapes

Set $M_0=12$, $M_{j+1}=\lfloor4M_j/3\rfloor$. In aligned block $j$ put

$$
u_j=(1^{M_j}0)^{11}1^{M_j}0^{2M_j-11},\qquad
v_j=1^{12M_j}0^{2M_j}.
$$

Both blocks have length $14M_j$ and odd count $12M_j$. At every synchronous
prefix their count difference is between zero and eleven: the output moves
the eleven separating zeros to the final zero run. Its common block gain
is $3^{12M_j}/2^{14M_j}>1$. Every prefix gain within a block is at least
the gain at its beginning (at the end of each input sub-run it has increased,
and the final zero run ends above its initial value). Hence both prefix
gains tend to infinity.

Let $b_j$ be the block's starting clock, and put
$c_j=b_j+12M_j+11$, the input clock just after its last odd run.
The next block's first odd run has depth $M_{j+1}$, at delay $2M_j-11$.
Its contribution is

$$
3M_{j+1}-4M_j+22\in\{20,21,22\}. \tag{1}
$$

Subsequent input peaks within the next block strictly decrease after their
clock discount. Adjusted peaks at successive block beginnings differ by
$3(M_{j+1}-M_j)-28M_j<0$. Thus (1) is the full future envelope at $c_j$,
not a finite-window maximum. The input is H2.

For any output time $t$ in block $j$, the next block alone gives

$$
D_v(t)\ge36M_{j+1}-28M_j\ge17M_j. \tag{2}
$$

The last inequality uses $M_{j+1}\ge5M_j/4$, valid for $M_j\ge12$.
Adjusted output peaks decrease between block beginnings since
$36(M_{j+1}-M_j)-28M_j\le-16M_j<0$. Within a run the adjusted depth
also decreases. Thus $D_v(t)$ is finite at each time, while (2) implies
$D_v(t)\to\infty$. Bounded odd-count discrepancy, even with growing
gains, does not imply formal H2 transfer.

## Ordered-zero displacement is sufficient

Suppose both tapes have infinitely many zeros, with ordered positions
$q_j,q'_j$ satisfying $|q'_j-q_j|\le L$. Consider an output odd interval
$[t,t+d_v(t))$. If $d_v(t)>2L$, an input zero in
$[t+L,t+d_v(t)-L)$ would have its matched output zero strictly inside
that odd interval, which is impossible. Therefore

$$
d_v(t)\le d_u(t+L)+2L.
$$

Apply this inequality at every future time and subtract twice that future
delay. Taking the whole supremum gives

$$
D_v(t)\le D_u(t+L)+6L. \tag{3}
$$

For cofinal input shallow cuts greater than $L$, (3) transfers H2 to the
output cuts $L$ steps earlier. This is a sufficient arithmetic condition
if both tapes belong to actual fixed originals, but no such originals
are acquired here.

## Scope and evidence

These are combinatorial theorems, not claims that either constructed tape
is the orbit of a positive ordinary integer. They refute the combinatorial
count-only seam argument while leaving an integrality-dependent repair open.
Neither theorem excludes any signed or quinary cycle. The evidence checks
22 blocks, 266252 letters, and 200 deterministic displaced-zero examples
with zero tails and $L=4$. The infinite envelopes are justified by the
monotonic peak calculations above, not by those finite truncations.
