---
name: theory/g1_tower/L10441_complete_block_ancestry
title: Complete block ancestry under primitive normalization
desc: Exact raw carry, endpoint ternary debt and charged toll bounds for merged and source-absorbed actual reset rows.
id: L10441
statement: |
  For the positive shortcut map T, select finitely many maximal-odd-run
  anchors on one orbit. Use the complete exit-to-next-anchor words and the
  reset and normalization conventions below. After consecutive toll
  merging and original-source absorption have made the ternary phases
  strictly decreasing, every remaining block [l,r] has raw carry
  S_[l,r], e=v3(S_[l,r])=v3(m_(r+1)), primitive coefficient C=S_[l,r]/3^e,
  clock K'=sum_(i=l..r) K_i, and phase drop
  D'=sum_(i=l..r) D_i+v3(m_l)-v3(m_(r+1)). Its endpoint primitive bank is
  out(m_(r+1)). In particular C*3^e>=2^(K'-d_(r+1)-1) and
  C*3^v3(m_l)>=3^(D'-d_l). These identities include every removed ternary
  factor. A forced h-merge with right block [i+1,r] requires
  3^(d_(i+1)-h+1)<2^sum_(u=i+1..r)(G_u-o_u); source absorption has the
  same inequality with the absorbed block's first depth.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:31:21Z
updated: 2026-10-28T15:31:21Z
---

# Complete block ancestry under primitive normalization

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10441_complete_block_ancestry/_proof|_proof]]: Prefix valuations identify every removed factor; full-word carries give the charged bounds and the forced-merge inequality.

***

The shortcut convention is $T(x)=(3x+1)/2$ for odd $x$ and $T(x)=x/2$
for even $x$. Put $y=x+1$. An anchor $c_i$ starts a maximal odd run,
$y(c_i)=2^{d_i}m_i$, with $m_i$ odd. The selected anchors need not be
consecutive among all anchors. The entire word from $c_i+d_i$ to $c_{i+1}$
has length $G_i$, odd count $o_i$, and carry $A_i$ as defined in the proof.
It starts and ends with an even letter. Put
$D_i=d_i+o_i$ and $K_i=G_i+d_{i+1}$.

Here $\operatorname{out}(n)=n/(2^{v_2(n)}3^{v_3(n)})$ for $n>0$.
In the unrolled reset sum the binary phase of toll $i$ is
$\beta_i=\sum_{j<i}K_j$ and its base ternary phase is
$\alpha_i=\sum_{j>i}D_j$. A block is a sum of consecutive tolls. Its
phase is the valuation of that sum, before taking its primitive part.
An $h$-merge combines adjacent blocks when their left-minus-right phase
gap is less than the positive integer $h$. After these merges, absorb
initial whole blocks into the original source under the same rule until
the source gap is at least $h$. The theorem also applies to any such
partition whose source and block phases are already strictly decreasing.

This is an author-recorded result, tier 0. The
[[theory/g1_tower/L10441_complete_block_ancestry/_proof|proof]]
does not claim an upper bound on the accumulated endpoint debts.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|shared exact evidence]]
checks literal words, merge and absorption events, both charged bounds,
and cumulative identities on complete finite positive-integer prefixes.

## Roadmap

The identities are proved at author standing. Their use in an arithmetic
upper bound remains the open source-charge step in the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|L527 sketch]].
