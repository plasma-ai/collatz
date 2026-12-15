---
name: theory/models_computation/tao_power_rate/L13883_synchronized_meetings_on_one_progression
desc: |
  Every positive start reaches one exactly when each forward sequence
  of indices in a single progression has a synchronized meeting with
  a partner less than half as large.
tags: []
sources: []
id: L13883
statement: |
  For the positive shortcut map T let J_t(x) count odd departures
  in t steps. Put z_k=77+128k and f(k)=262144k+165053 for integers
  k>=0. Call k successful if there are integers m>0 and t>=0 with
  2m<z_k, T^t(m)=T^t(z_k) and J_t(m)=J_t(z_k). Success transports
  from k to f(k). Universal convergence to one is equivalent to
  each of the following conditions. Every k succeeds. Every large
  enough k succeeds. For each k some f^j(k), j>=0, succeeds.
  For any fixed integer b>=0 and any one fixed residue modulo 3^b,
  success of every sufficiently large k in that residue also suffices.
  [map: shortcut]
status: proved
tier: 0
depends_on: [L13876]
created: 2026-12-15T06:14:39Z
updated: 2026-12-15T06:14:48Z
---

# theory/models_computation/tao_power_rate/L13883_synchronized_meetings_on_one_progression

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13883_synchronized_meetings_on_one_progression/_proof|_proof]]: Represent every odd unit after three odd returns. Strip these
returns from a successful pair and iterate the resulting gain
at equal odd depth against the uniform meeting bound.

***

**One progression of synchronized meetings suffices for convergence.**

## Statement

Use the shortcut map $T$ on positive integers, with $Tx=x/2$ for even
$x$ and $Tx=(3x+1)/2$ for odd $x$. Let $J_t(x)$ count odd departures
among the first $t$ steps, including the input and excluding the endpoint
when $t>0$. Two starts meet synchronously at time $t$ if their states
and their odd counts agree at that time.

For integers $k\ge0$ put
$$
 z_k=77+128k,\qquad f(k)=262144k+165053.
$$
Call $k$ successful if there are integers $m>0$ and $t\ge0$ with
$$
 2m<z_k,\qquad T^t m=T^t z_k,\qquad J_t(m)=J_t(z_k).
 \tag{1}
$$
Allow even partners and multiples of three. The meeting need not be first.

**Theorem.** The following statements are equivalent.

1. Every positive integer reaches one.
2. Every $k\ge0$ is successful.
3. Every sufficiently large $k$ is successful.
4. For each $k\ge0$ there is some $j\ge0$ for which $f^j(k)$ is successful.

Success at $k$ also implies success at $f(k)$. The size restriction
matters. With only $m<z_k$, the choice $m=z_k-1$ always works at time
three. Both paths reach $29+48k$ with one odd departure.

For any fixed integer $b\ge0$ and any one fixed residue modulo $3^b$,
it also suffices that every sufficiently large $k$ in that residue be
successful.

## What it says

The index may move forward by $f$ before one looks for a partner.
The partner can depend on the index. The proof obtains a uniform
bound by fixing one missed odd unit and comparing all successive
gains with that unit.

## What it does not give

The existence of enough partners remains open. There is no meeting
deadline. The converse for arbitrary partners uses coverage of all
odd units. It gives no individual convergence test from a single
arbitrary partner.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827]]
and [[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]]
study meeting ratios and adjacent inverse maxima.
[[theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_index|L13876]]
bounds the depth needed for sufficiently large ratios. Here a single
progression covers every odd unit after three odd returns. A partner
less than half as large gives a strict gain even after those returns
are removed.

## Standing

Tier 0. The only imported bound is the zero-lag case of L13876.

## How to verify

Check the counts at times seven and one in (4), then the eighteen
extra halvings in the transported pair. In (5) remove three odd
returns only after reaching a common odd site. Extend each ratio to
the largest depth in the finite chain before multiplying.

## Roadmap

The [[theory/models_computation/tao_power_rate/L13883_synchronized_meetings_on_one_progression/_proof|proof]] derives a
bound for one fixed reference, verifies the progression and its
transport, and gains a factor greater than $729/500$ at each
comparison. The last section gives the residue consequence.
