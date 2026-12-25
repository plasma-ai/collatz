---
name: theory/models_computation/tao_power_rate/L15092_conditional_information_at_cycle_entry
desc: |
  The fraction at the observed site with the
  observed odd count detects cycle entry at all
  dates at once for almost all starts.
tags: []
sources: []
id: L15092
statement: |
  With T,x,X,v as in L15091 put Y_n=T^n x,
  Q_n=sum_{0<=i<n} (T^i x mod 2), Z_n=(Y_n,Q_n),
  and g=(log_2 v)/2. For a discrete observation U
  put I(U)=-log_2 Pr(U=u) at its realized value u
  and I(U|V)=I(U,V)-I(V), using the full fixed-date
  laws. Let H be the first time at a periodic site,
  infinity on escape, and J the earliest time
  minimizing 2^(i/16)Y_i over i>=0. Put R=min(H,J).
  As X tends to infinity, sup_{n>=0}|I(Q_n|Y_n)
  -g 1_{n>=H}| and sup_{n>=R}|I(Z_n)-g| are tight
  and o(log_2 v) in every fixed L^p, 1<=p<infinity.
  For any fixed 0<a<1/2, with probability tending
  to one the conditional mass of the sampled count
  at its site is less than v^(-a) exactly when n>=H,
  simultaneously over all integer n>=0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130, L14131, L14158, L15091]
created: 2026-12-25T03:57:51Z
updated: 2026-12-25T03:57:51Z
---

# theory/models_computation/tao_power_rate/L15092_conditional_information_at_cycle_entry

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15092_conditional_information_at_cycle_entry/_proof|_proof]]: Bound the masses of pairs at a late date
by a first visit estimate. Up to the earlier
of landing and cycle entry sum over disjoint cells.

***

**Before the first repetition one can already test
whether the orbit has entered a cycle.**

## Statement

At date $n$ count the starts through $X$ with the
observed site. Among them let $p_n$ be the fraction
having the observed number of odd departures in
the first $n$ steps. Put $v=\log_2 X$. Then
$$
 \Pr\{\text{for every }n\ge0,\quad
  p_n<v^{-1/4}\iff T^n x\text{ is periodic}\}\to1.
$$

## Standing

The threshold statement follows from the two tight
information bounds. The count is the one sampled
on the orbit. Substituting a count chosen in advance
can give zero mass even away from the cycles.

## How to verify

See `walk_periodic_information` and `walk_early_count`
in `paper/parts/p01_one_random_start/fair_walk_coupling.tex`.

## Roadmap

On the same event the rule is valid at dates chosen
from the full trajectory. One must still use all
comparison starts at that fixed date. Conditioning
on the selection of a date changes the law. The
exceptional set need not be empty.
