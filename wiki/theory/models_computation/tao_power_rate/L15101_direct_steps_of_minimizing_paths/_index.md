---
name: theory/models_computation/tao_power_rate/L15101_direct_steps_of_minimizing_paths
desc: |
  With duration prescribed and odd count bounded, the deepest
  feasible odd optimum wins. On escape, maximal shortcut
  labels control the upper frequency of direct steps.
  Below the critical label rate they force positive lower
  frequencies for both adjacent minima and records.
tags: []
sources: []
id: L15101
statement: |
  Let T(2v)=v, T(2v+1)=3v+2, S the odd return, H_a its duration
  for a returns, J_N the odd count in N shortcuts. Units are
  positive integers prime to six. For unit y write z_a for the
  unit maximizing 2^h y/(3^a z) at S^a z=y, h=H_a(z), and
  h_a=H_a(z_a). At duration N>=0 and integer cap 0<=m<=N, the
  unique maximizer of 2^N y/(3^(J_N(x)) x) over x>0 prime to
  three with T^N x=y and J_N(x)<=m is 2^(N-h_a) z_a at
  a=max{0<=b<=m:h_b<=N}. Then a>=min(m,max(0,floor((2N-11)/5))),
  sharp for infinitely many N with m growing. If m=N the 11 can
  be replaced by 10.
  On escape use the levels and shortcut labels of L14189.
  Write K_i for the maximum unit label at level i, k_i for
  the label of the phase minimum w_i, lambda and Lambda for
  liminf and limsup K_i/i as i tends to positive infinity.
  Then 1<=lambda<=Lambda=limsup k_i/i<=theta=log_2(3).
  Count i in [0,n) with Sw_i=w_(i+1) by C_n. Take (p,q,r)
  =(22,26,105), or require also both indices to be strict upper
  records of k and take (7,-6,24). Then limsup C_n/n >=
  (p Lambda+q)/r. If Lambda<theta then liminf C_n/n >=
  (p lambda+q)/(r(1+p(5/2-theta)(Lambda-lambda)/
  ((5p/2+q)(theta-Lambda)))).
  Every shortcut orbit in the component has lower base-two
  log speed >=theta/Lambda-1. Assuming the rational Subspace
  Theorem at infinity, 2 and 3, if any such orbit has
  limsup b(l)/l <=8.723411 for the first repeated start b(l)
  of length-l parities, zero-based with overlap allowed,
  then Lambda=theta. [map: shortcut T and odd return S]
status: proved
tier: 0
depends_on: [L13828, L13829, L14166, L14189, L14546]
created: 2026-12-25T02:32:09Z
updated: 2026-12-25T02:32:09Z
---

# theory/models_computation/tao_power_rate/L15101_direct_steps_of_minimizing_paths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15101_direct_steps_of_minimizing_paths/_proof|_proof]]: Compare infeasible odd optima after deleting a prefix. On
escape, locate a later minimum with large shortcut label.
A duration bound on the intervening interval gives both counts.

***

**If the largest shortcut labels grow at a rate strictly below
$\log_2 3$, even consecutive records joined by an actual odd
return have positive lower frequency.**

## Statement

Take the positive shortcut map $T(2v)=v$, $T(2v+1)=3v+2$.
Let $J_N(x)$ count the odd departures from $x$ in $N$ steps.
For odd $x$ put $g(x)=v_2(3x+1)$, $Sx=(3x+1)/2^{g(x)}$ and
$H_a(x)=\sum_{i=0}^{a-1}g(S^i x)$. A unit is a positive
integer coprime to six.

**Finite paths.** At a unit target $y$, maximize
$2^{H_b(z)}y/(3^b z)$ over units with $S^b z=y$. Denote
the winner by $z_b$ and its duration by $h_b$, including
$z_0=y$, $h_0=0$. For integers $0\le m\le N$ take
$$
 a=\max\{0\le b\le m:h_b\le N\}.
$$
Among all positive $x$ prime to three with $T^Nx=y$ and
$J_N(x)\le m$, the unique maximizer of $2^Ny/(3^{J_N(x)}x)$
is $2^{N-h_a}z_a$. Its odd count satisfies
$$
 a\ge\min\{m,\max\{0,\lfloor(2N-11)/5\rfloor\}\}.             \tag{1}
$$
Equality holds for arbitrarily large durations and caps.
For $m=N$ one may replace 11 by 10.
Earlier visits to the target are allowed, including at $y=1$.

**Escaping components.** In a component of orbits meeting at
possibly different times, suppose no orbit repeats. Choose
a doubly infinite path of units $Sr_i=r_{i+1}$, $t_0=0$,
$t_{i+1}=t_i+g(r_i)$. A unit $u$ has level $i$ and label
$h=t_{i+l}-H_l(u)$ when $S^l u=r_{i+l}$ for some $l\ge0$.
At level $i$ write $K_i$ for the largest label and $w_i$ for
the unit minimizing $2^h u/3^i$. Write $k_i$ for its label.
Set $\theta=\log_2 3$ and
$$
 \lambda=\liminf_{i\to\infty} K_i/i,\qquad
 \Lambda=\limsup_{i\to\infty} K_i/i .
$$
Then $1\le\lambda\le\Lambda=\limsup_{i\to\infty}k_i/i\le\theta$.

Count $i$ in $[0,n)$ with $Sw_i=w_{i+1}$ by $C_n$. Use either
of the following conventions.

* For all such steps take $(p,q,r)=(22,26,105)$.
* For steps where both $i$ and $i+1$ are records take
  $(p,q,r)=(7,-6,24)$. A record at $i$ means $k_i>k_s$
  for every $s<i$, including negative levels.

For either count,
$$
 \limsup_{n\to\infty} C_n/n\ge (p\Lambda+q)/r.                \tag{2}
$$
If $\Lambda<\theta$, put
$R=(\Lambda-\lambda)/(\theta-\Lambda)$ and
$c=p(5/2-\theta)/(5p/2+q)$. Then
$$
 \liminf_{n\to\infty} C_n/n\ge\frac{p\lambda+q}{r(1+cR)}.     \tag{3}
$$
These are prefixes from any fixed origin.

**Ordinary shortcut paths.** Every positive $x$ in this component
satisfies
$$
 \liminf_{N\to\infty}\frac{\log_2 T^N x}{N}\ge\theta/\Lambda-1.
                                                                    \tag{4}
$$
Let $b(l)$ be the least zero-based start of a length-$l$ parity
word of this path matching an earlier one, allowing overlap.
Under the rational Subspace Theorem at infinity, 2 and 3, if
$\limsup b(l)/l\le8.723411$ on even one path, then
$\Lambda=\theta$. Thus (2) gives at least $(22\theta+26)/105$
and $(7\theta-6)/24$ for the two upper frequencies.

## What it says

The definition of the maximal label allows every unit at that level.
A large maximal label forces a comparable label on a later
minimizer, with an explicit bound on the delay if $\Lambda<\theta$.
In the complementary range $\Lambda=\theta$, the positive
speed hypothesis of L14546 need not be available. Even there
[[theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/_index|the first repetition bound without a growth hypothesis]]
applies under the same Subspace Theorem input.

If $K_i/i\to\lambda<\theta$, then also $k_i/i\to\lambda$.

## What it does not give

The delay argument gives no positive lower frequency at
$\Lambda=\theta$. Neither frequency counts departures along
one forward path. The estimates do not exclude escape or cycles.

## What was on file and what is new

The duration theorem in the paper fixes the odd depth. Formula
(1) allows an additional cap on the odd count at a prescribed
shortcut duration. The forward estimates of L13829 and L14189
are upper limits. Here the largest label over a whole level
controls the two upper limits and, below $\theta$, both lower
limits. The fixed-start parity criterion uses the positive
speed case of L14546.

**The search behind "new".** On 2026-12-24 the ledger, theory,
research, library and paper were searched for shortcut records,
permanent maximizers, optimal inverse paths, adjacent minima,
odd count caps, duration caps, L14189, 105D and 16/35. No
literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. Working notes gave the
finite comparison and the bound for all direct steps. An Astra
reader independent of the notes and the card author checked
those arguments and sharpened the rounding in (1). The card
author derived the comparison, the prefix estimates including
the record count and the speed consequence. The cited inputs
are used at their recorded standing. No verification of the
whole dependency chain is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]]
supplies the level minima and their common limit.
[[theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_index|L13829]]
supplies the record comparison and the existence of records
in both directions.
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
supplies optimal durations and their equality cases.
[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_index|L14189]]
bounds label gains by the count of all direct steps.
[[theory/g2_divergence/L14546_schedule_of_first_repetitions/_index|L14546]]
gives the first repetition bound for positive lower speed under
the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|rational finite-place Subspace Theorem]],
checked at statement level in the library. Only the last parity
implication needs this input.

## How to verify

Check the odd count after removing a prefix from an infeasible
winner. In the [proof](_proof.md) check the last record before
each cut, the duration estimate over a subinterval and the sign
of $q$ in the two cases of the delay argument.

## Roadmap

To obtain a lower frequency at the critical rate by this method
would require additional control on the delay.
