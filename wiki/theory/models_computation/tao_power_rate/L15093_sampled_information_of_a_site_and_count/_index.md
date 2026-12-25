---
name: theory/models_computation/tao_power_rate/L15093_sampled_information_of_a_site_and_count
desc: |
  The information in a site and count follows
  a truncated random height up to a logarithmic
  correction. Late site information detects escape.
tags: []
sources: []
id: L15093
statement: |
  With x,X,v,theta,gamma,a(n),Y_n,Z_n,I as in L15091
  and L15092 put g_n=(log_2(1+min(n,v)))/2 and let
  delta be the natural density of escaping starts.
  For each integer n>=0 one can couple x to a fair
  binomial count A_n of n trials so that with
  V_n=v-n+theta A_n we have I(Z_n)=max(V_n,0)+g_n
  +o(log_2 v) in every fixed L^p, 1<=p<infinity,
  uniformly in n as X tends to infinity. The Shannon
  entropy in bits of Y_n is E max(V_n,0) +
  g_n (1-a(n)+a(n)delta) + o(log_2 v).
  For every eta>0 uniformly for
  n>=(1/gamma+eta)v, twice I(Y_n) divided by log_2 v
  equals the indicator that x escapes plus o(1) in
  each such L^p. The coupling may depend on n.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14130, L15091, L15092]
created: 2026-12-25T03:57:51Z
updated: 2026-12-25T03:57:51Z
---

# theory/models_computation/tao_power_rate/L15093_sampled_information_of_a_site_and_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15093_sampled_information_of_a_site_and_count/_proof|_proof]]: Charge each comparison error at its current
height. At the low stop a pair leaves boundedly
many dates at a fixed cutoff.

***

**The late site alone distinguishes escape from
cycling in mean power under uniform sampling.**

## Statement

Use binary logarithms. With $g_n=\tfrac12\log(1+\min(n,v))$
and $V_n=v-n+\theta A_n$ as above,
$$
 H(Y_n)=\mathbb E (V_n)_+ +
      g_n(1-a(n)+a(n)\delta)+o(\log v).
$$
At $n=v/\gamma+O(1)$ this is
$$
 \frac{\theta\sqrt v}{2\sqrt{2\pi\gamma}}
     +\frac{1+\delta}{4}\log v+o(\log v).
$$

## Standing

[[../library/freund_2026_delayed_parity/information|Freund]] states the general formula
in `trace/LATE` (1) for $n\ge cv$ with fixed $c>0$,
where $g_n=\tfrac12\log v+O_c(1)$. Equation (2) there
uses the integer nearest to $v/\gamma$. A bounded
shift changes the expected positive height by $O(1)$
and the Gaussian factor by $O(v^{-1/2})$, giving
the same expansion here. Compare L13823 for the mean
information of a pair on a dyadic interval.
Here the comparison is in every fixed finite power
at one date at a time, including early dates.

## How to verify

See `walk_information`, `walk_sampled_information`
and `walk_replacement_cost` in
`paper/parts/p01_one_random_start/fair_walk_coupling.tex`.

## Roadmap

Along any sequence of late dates as in the statement,
$H(Y_n)=o(\log v)$ is equivalent to absence of escape.
It permits multiple cycles.
