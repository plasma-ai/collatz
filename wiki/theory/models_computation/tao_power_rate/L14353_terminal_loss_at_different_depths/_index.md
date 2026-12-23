---
name: theory/models_computation/tao_power_rate/L14353_terminal_loss_at_different_depths
desc: |
  In the projected odd return map, every ternary class has a
  subclass where all arrivals of one depth lose on the next
  step. At the same terminal, a longer incoming path can
  remain optimal across that edge.
tags: []
sources: []
id: L14353
statement: |
  Put K={2^a v: a>=0 integral, v positive odd, a+(v-1)/2 even}
  and L_d=(4^floor(d/2)-1)/3. Use the projected odd return
  G on K, with unique integer cost d=d(x)>=1 and successor
  Gx in K satisfying 2^d Gx=3x+L_d. For integer n>=0 and Y in K
  let F_n(Y) minimize 3^n 2^(-H) (3x-1) over all x in K with
  G^n x=Y, where H sums the n costs from x.
  (1) For every integer k>=0 each class modulo 3^k has a
  subclass modulo 3^n for some k<=n<=7k+18 containing
  infinitely many Y in K. For every such Y, 64Y-7 is in K
  with successor GY and cost d(Y)+6, and
  F_n(64Y-7)<64 F_n(Y). Thus F_(n+1)(GY)<3*2^(-d(Y)) F_n(Y).
  (2) For every integer M>=70 there are arbitrarily large
  Y in K with d(Y)=1, B=GY and GB=1, such that
  F_21(64Y-7)<64 F_21(Y), yet F_(n+1)(B)=(3/2) F_n(Y)
  for every integer 69<=n<=M-1. Every minimizing path of
  length n+1 to B then uses Y as its last parent and loses
  on taking the further step to one.
  [map: projected odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L14189]
created: 2026-12-23T00:42:12Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14353_terminal_loss_at_different_depths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14353_terminal_loss_at_different_depths/_proof|_proof]]: Transfer inverse cost words by their terminal trits. Two
successive steps at negative integers bound one side of
the comparison. A path from zero forces the last cost at
a deeper level, and a positive lift realizes both tests.

***

**A terminal can defeat every arrival of length 21 on the next
step and preserve optimality on that same step for every incoming
length from 69 through an arbitrarily large finite cutoff.**

## Statement

Use the projected odd return of
[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_proof|L14189, section 1]].
Put
$$
 K=\{2^a v:a\in\mathbb Z_{\ge0},\ v>0\text{ odd},
                           \ a+(v-1)/2\text{ even}\},
 \qquad L_d=(4^{\lfloor d/2\rfloor}-1)/3.
$$
For each $x\in K$ there is a unique integer cost $d=d(x)\ge1$ and
successor $Gx\in K$ with $2^d Gx=3x+L_d$. Depth counts projected
odd returns. Write $r(x)=3x-1$ and, for $n\ge0$ and $Y\in K$, set
$$
 H_n(x)=\sum_{i=0}^{n-1}d(G^i x),\qquad
 F_n(Y)=\min_{\substack{x\in K\\G^n x=Y}}
                       3^n 2^{-H_n(x)}r(x).
$$
The minimum includes all paths of that length, allowing earlier
visits and different total costs. The minima exist.

**Every ternary class.** For every integer $k\ge0$ and every
class modulo $3^k$ there are an integer $k\le n\le7k+18$ and
a subclass modulo $3^n$ containing infinitely many members of $K$
such that each $Y\in K$ in that subclass satisfies
$$
               F_n(64Y-7)<64F_n(Y).                           \tag{1}
$$
The rival $64Y-7$ lies in $K$, has the same successor as $Y$
and pays six more units of cost. Consequently
$$
             F_{n+1}(GY)<3\cdot2^{-d(Y)}F_n(Y).              \tag{2}
$$
Even the least price at $Y$ loses after that edge.

**Reversal with depth.** For every integer $M\ge70$ there are
arbitrarily large $Y\in K$ with $d(Y)=1$, $B=GY$ and $GB=1$
such that (1) holds at $n=21$, yet
$$
              F_{n+1}(B)=\frac32 F_n(Y)
                   \qquad(69\le n\le M-1).                   \tag{3}
$$
For each such $n$, every minimizing path of length $n+1$ to $B$
uses $Y$ as its last parent and loses on the further step to
one. Every minimizing path of length $n$ to $Y$ extends to one
of these paths.

## What it says

A search testing one incoming depth at a terminal can miss a
longer optimal arrival. The cutoff in (3) can be chosen first
and all comparisons then hold at one positive terminal. The
construction uses only terminals two projected steps from one.

## What it does not give

Extending a defeated path forward preserves its defeat. The
competing path takes the same further steps and the two prices
are multiplied by the same positive factor. Increasing the depth
*into* a fixed terminal changes the available sources. The
examples allow $Y$ to vary with $M$. The refinements in (1)
give no reason for an orbit to enter one at the required depth.

## Comparison

[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]]
compares optimal corrections at adjacent odd depths for unit
sources. [[theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_index|L13876]]
obtains permanent optimality at sufficiently late sites of one
fixed odd orbit and sufficiently large incoming depths.
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
bounds the shortcut duration at a fixed odd depth.
The comparisons here use the projected price and test the same
outgoing edge at different finite incoming depths.

## Standing

Author-recorded at tier 0. The statement and argument come from
working proofs on projected odd arrivals and ternary classes.
Two Astra readers independent of the writers and of the card
author checked the shorter refinement and the reversal. The
card author derived the offset comparison, the depth bound and
the construction of positive terminals here. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_index|L14189]]
is used at tier 0 for the projected map and the full parent
table in section 1 of its proof. Those definitions and their
justification were read there. The frequency bounds on stabilized
minima play no role.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14353_terminal_loss_at_different_depths/_proof|proof]],
check that the cost words transfer to positive terminals even
when a formal parent is negative. At depth 35 separate the three
signs of the ancestor. For a path through zero check each of
the remaining lengths 22, 23 and 24.

## Roadmap

To exclude a permanent minimizing source by (1) one would need
to force an occurrence of a defeating class at its matching
depth along that source's path.
