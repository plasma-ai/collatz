---
name: theory/models_computation/tao_power_rate/L15060_gaps_between_occupied_residues
desc: |
  Find the two gaps next to a uniform occupied label
  and compare the pattern at different phases.
tags: []
sources: []
id: L15060
statement: |
  Use length k words with q ones. For bounded reals b_i
  with 3 b_i - b_(i+1) integral, A_i is the set of offset
  numerators shifted by 3^q b_(i-q)-b_i modulo 2^k.
  Take V_0 uniform on A_0 and iterate
  V_(i+1)=3 V_i + 3 b_i - b_(i+1) modulo 2^k
  in both directions.
  The probability of no hit of A_i from -r sqrt(k)
  through s sqrt(k) except at zero tends to
  erfc(r) exp(-s^2)+erfc(s) exp(-r^2)-erfc(r+s).
  The law of all hits there differs from that at b=0
  in variation by O(k^(-1/9+epsilon)) for r,s fixed
  nonnegative, epsilon>0, uniformly at a fixed bound
  on the b_i. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L15059]
created: 2026-12-24T23:44:42Z
updated: 2026-12-24T23:44:42Z
---

# theory/models_computation/tao_power_rate/L15060_gaps_between_occupied_residues

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15060_gaps_between_occupied_residues/_proof|_proof]]: Remove intercepts by a common-input coupling. A
finite sample of coalescing paths attains the limiting
intensity. Trace gaps back along the dual walks.

***

**Each gap has limiting survival function $e^{-r^2}$ at
scale $\sqrt k$. The two gaps are dependent.**

## Statement

Use the word numerator and residue convention of
[[theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_index|L15059]].
Fix $A\ge1$ and reals $|b_i|\le A$ with $3b_i-b_{i+1}$
integral for $i\in\mathbb Z$. At length $k$ form
$$
 A_i=\{N(w)+3^q b_{i-q}-b_i\bmod 2^k:q=|w|_1\}.
$$
All labels are integral by telescoping. Choose $V_0$
uniform in $A_0$, then put $V_{i+1}=3V_i+3b_i-b_{i+1}$
modulo $2^k$ in both directions. Write $D_-,D_+$ for the
first positive distances to hits $V_i\in A_i$ on the
negative and positive sides respectively, with infinity
on no hit. A return counts. For fixed $r,s\ge0$,
$$
 \Pr(D_->r\sqrt k,D_+>s\sqrt k)\longrightarrow
 G(r,s)=E(r)e^{-s^2}+E(s)e^{-r^2}-E(r+s),
 \qquad E=\operatorname{erfc}.
$$
Uniformly at fixed $A,r,s$, the law of the hit indicators
in this window is within $O_\epsilon(k^{-1/9+\epsilon})$
in total variation of the law when every $b_i=0$, for
every $\epsilon>0$.

## Standing

The [[../library/freund_2026_ordinary_collatz_trajectories/solenoid|gap law and qualitative comparison]]
are due to Freund. The rate compares two finite laws.
It uses the pair estimate of L14135, the rational extension
in `eng_pair_lemma` and the bound for small classes in L15059.
The finite Brownian limit is `tracks_coalescing_rows` in
`paper/parts/p02_two_starts/several_tracks.tex`.

## How to verify

Read `word_neighbor_gaps` in
`paper/parts/p02_two_starts/word_values.tex`. At $s=0$
the two complementary error functions in $r$ cancel.
At the untranslated phase $V_0$ is sampled uniformly from
the full space before conditioning on a hit.

## Roadmap

Both gaps can exceed a fixed multiple of $\sqrt k$ with
positive limiting probability. For a suffix of length $O(\sqrt k)$
and a specified suffix count, a positive fraction of
the rows admitting that count admit no other count.
