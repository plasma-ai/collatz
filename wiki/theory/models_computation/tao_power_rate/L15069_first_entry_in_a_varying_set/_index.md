---
name: theory/models_computation/tao_power_rate/L15069_first_entry_in_a_varying_set
desc: |
  The two clock law continues to any subset of the
  growing interval. The extra clocks can be arbitrarily
  large and vary with the first site.
tags: []
sources: []
id: L15069
statement: |
  In L15067 for a growing interval take any changing
  subset A of [1,R]. The first hitting law of A has
  the same summed local approximation after translating
  by the remaining clocks at each site and combining
  those sites giving the same first hit. In L15068
  the quotient error with final labels is the sum of
  the discrepancies of these mixtures up to o(1).
  Both errors are uniform in A and in the lattice.
  The shortest dual length criterion suffices for
  uniformity given a hit of positive lower probability.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15067, L15068]
created: 2026-12-25T00:57:48Z
updated: 2026-12-25T00:57:48Z
---

# theory/models_computation/tao_power_rate/L15069_first_entry_in_a_varying_set

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15069_first_entry_in_a_varying_set/_proof|_proof]]: Translate each mass array by an integer pair. Group
by final site or discard. Repeat for the spread out
densities before periodizing.

***

**No bound on the time from the first small value to the
selected target set is required.**

## Statement

Use the growing interval of [[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]]
and the quotient notation of [[theory/models_computation/tao_power_rate/L15068_discrepancy_of_clock_residues/_index|L15068]]. Choose any
$A=A(X)\subseteq[1,R]\cap\mathbb Z$. Write $Y_A,t_A,j_A$
for the first site, time and odd count of entry in $A$,
omitting misses without conditioning. From each interval
site $y$ whose orbit meets $A$ let $s_y$ be its first site
there and $d_y,e_y$ its two counts to this site. Omit all
other $y$. Set
$$
 p_s^A=\sum_{y:s_y=s}p_y,\quad p_A=\sum_{s\in A}p_s^A,\quad
 F_s(w)=\sum_{y:s_y=s}p_y f_y(w-D_v(d_y,e_y)).
$$
The local approximation of L15067 holds for the new
triples with $p_y f_y$ replaced by $F_s$, using the same
$v$. Uniformly in $A$ and the finite index lattice,
$$
 \sum_{s\in A}\sum_{g\in G}
 \left|\Pr(Y_A=s,(t_A,j_A)\bmod\Lambda=g)-p_s^A/|G|\right|
   =\sum_s D_L(F_s)+o(1)\le p_A D_L(\varphi_c\otimes q)+o(1).
$$
If $\ell\to\infty$ and $\liminf p_A>0$, conditioning on
entry gives asymptotic independence of the site and a
uniform coset in total variation.

## Standing

[[../library/freund_2026_delayed_parity/clocks|Freund]],
`trace/QUOTIENT` §5, gives uniformity after arbitrary
translations, relabeling and discarding by site. These
operations also give the error for general quotients.

## How to verify

See `clock_subset` in
`paper/parts/p04_backward_tree/arrival_profiles.tex`.
For $A=\{3\}$ a hit requires $x=3\cdot2^i$ and $j_A=0$.
The unconditional comparison need not survive division
by a vanishing hit probability.

## Roadmap

Near a resonance, keeping only a small part of the target
interval can change the scale that governs uniformity.
