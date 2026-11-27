---
name: theory/g1_tower/L3185_slow_formal_h1
desc: A formal tending-H1 word has divergent positive real affine trajectories but no collapsing carry ratio and no superlinear evaluation width.
tags: []
sources: []
id: L3185
statement: |
  Put alpha=log_2(3/2), d_i=4+floor(log_2(i+1)/4), D_i=sum_{h<i}d_h,
  L_i=floor(log_2(i+1)/2), G_i=floor(alpha D_i)-L_i, and
  g_i=G_{i+1}-G_i. The infinite word product_i 1^{d_i}0^{g_i}
  satisfies 1<=g_i<=d_i and positional tending H1: the remaining
  one-run depths at all sufficiently late pd times exceed every fixed
  bound, where pd means a suffix record of 3*depth-2*time.
  Its prefix multiplier 3^{number of ones}/2^{time} tends to infinity.
  For any Y>0, the auxiliary real dynamics y -> 3y/2 on a one and
  y -> (y+1)/2 on a zero diverges, with normalized anchor values
  Theta(sqrt(i)) and anchor states Theta(i). Its accumulated even-step
  product omega diverges. For N=floor((19n+5)/10), a=N-1-n, b=N-1,
  liminf(omega_b/omega_a-1)>=5/(24 sqrt(19))>0, where omega_j is
  evaluated before the (j+1)st one. The carry-kernel evaluation width
  with D_n(P)=sum |p_i|2^i3^{n-i} is O_Y(sqrt(n/log n)), for every
  N>n. These are assertions about a formal word and real trajectories,
  not about its realization by an integer shortcut orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T15:02:16Z
updated: 2026-10-26T20:28:47Z
---

# theory/g1_tower/L3185_slow_formal_h1

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3185_slow_formal_h1/_proof|_proof]]: Exact floor choices give growing clearance, square-root normalized real growth, and a sublinear width bound.

***

**Standing.** Author-recorded construction and proof, tier 0. This is a
formal word with an auxiliary positive real trajectory. It constructs
**no positive integer orbit** and does not refute L527.

The [proof](_proof.md) defines positional pd directly and proves its full
tending condition. It refutes replacing the missing arithmetic input by
word-H1, positive real divergence and growth of the prefix multiplier.
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/_index|primitive-image application]]
keeps the stronger integer-orbit question open.

For the width assertion, $E_j$ counts zeros before one $j$,
$E_{-1}=0$, $f=\sum_j(2^{E_j}-2^{E_{j-1}})q^j$, and
$K_{n,N}=\{P\in\mathbb R[q]:\deg P\le n,\ [Pf]_k=0\ (n<k<N)\}$.
The width is the supremum of
$|3^n(YP(2/3)+[Pf]_{\le n}(2/3))|$ over $P\in K_{n,N}$ with
$D_n(P)\le1$. This real-space definition does not assume integer
realization of the word.

## How to verify

The infinite claims follow from the elementary proof. The linked
research evidence reconstructs the exact floor choices, anchor scores,
clearances, affine recurrences and finite rational carry ratios.

## Roadmap

There is no open obligation for this formal construction.
[[theory/g1_tower/L3196_slow_h1_no_integer_realizer/_index|L3196 excludes its realization by one positive integer]],
using distinct deep integer states. Its formal-word and positive-real
conclusions remain valid. The general integer-H1 height supplier is open.
