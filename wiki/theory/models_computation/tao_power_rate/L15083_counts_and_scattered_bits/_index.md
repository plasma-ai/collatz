---
name: theory/models_computation/tao_power_rate/L15083_counts_and_scattered_bits
desc: |
  Observe all block counts after a growing cut, bits
  on a few intervals and a leaf residue. One cumulative
  count determines the leading total variation error.
tags: []
sources: []
id: L15083
statement: |
  Under the signed input of L15075 and in the central
  window of L15077, let m tend to infinity with N=H-m>=1.
  Observe the record below, including each block count and
  ordered bits on at most eta ln m intervals of total length
  at most eta ln^2 m. The count in the first m letters is
  sufficient up to O(E(m)) for the distance to the reference
  law. Formulas (1)-(2) hold uniformly on unit roots in
  both trees, and (3) holds when N tends to infinity.
  [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L15075, L15076, L15077]
created: 2026-12-25T03:00:54Z
updated: 2026-12-25T03:00:54Z
---

# theory/models_computation/tao_power_rate/L15083_counts_and_scattered_bits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15083_counts_and_scattered_bits/_proof|_proof]]: Replace each completed interval by a word determined
by its block counts. A root translation keeps the
endpoint and preserves the preceding words.

***

**The first $m$ bits can be hidden with $m$ growing
arbitrarily slowly. The count of ones among them can
still be inferred.**

## Statement

Assume the signed estimate in L15075. Take either tree
and the count window of
[[theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit/_index|L15077]],
shrinking $\eta>0$ as needed. Thus $p=1/4$, $q=3/4$,
$v=pq$, $x=j/H$ with $|j-pH|\le\eta\sqrt H\ln(H+2)$.
Read the $H$ shortcut bits from the root. The clock cost
is fixed at this total. Let $E(n)=\exp(-c\ln^2(n+2))$
where $c>0$ may decrease. Let $N=H-m\ge1$ with $m\to\infty$.

Split the last $N$ bits into blocks of length $B=2^{60}$
and a tail of length $<B$. Keep the count in every block,
the ordered tail and the leaf modulo $3^b$ with
$b\le\eta\ln^2m$. Also keep the ordered bits on a prescribed
union of at most $\eta\ln m$ intervals in these blocks of
total length at most $\eta\ln^2m$.

Use $Q_y$ for this law given count $j$ at unit root $y$.
Under $Q$ use a uniform word of the same total with an
independent admissible leaf residue of law $\nu_b$ in L15077.
For each record $z$ let $r$ be the count in the last $N$
bits and $i=j-r$. With layer densities $D^0$ for the full
tree, $D$ for the chosen tree, and $P_y$ from L15077,
$$
 \sum_z\left| Q_y(z)-Q(z)\frac{D^0_{m,i}(y)}{D_{H,j}(y)}\right|
        \ll E(m),\tag{1}
$$
$$
 d_{\rm TV}(Q_y,Q)=\frac{|P_y'(x)|}{2P_y(x)}
      \frac{\mathbb E_Q |r-Nx|}{m}+O((1+N)/(mH)).\tag{2}
$$
Retaining only $i$ changes this distance by $O(E(m))$.
When $N\to\infty$,
$$
 \sqrt{mH/N}\ d_{\rm TV}(Q_y,Q)
       =\frac{|h(y)|}{\sqrt{2\pi v}}+o(1),\quad h=vF_1/F_0.\tag{3}
$$

If $m\ge H^\epsilon$ for fixed $\epsilon>0$, the intervals
may be chosen successively after seeing the counts, tail,
residue and earlier answers, with $\eta$ depending on
$\epsilon$. If instead one retains only $d$ prescribed bits
from the intervals or tail together with the leaf residue,
(1) and (2) hold with $N=d$, $m=H-d$ and $r$ the number
of retained ones, allowing a further $O(E(m))$ at the
original cut before scaling.

## Standing

[[../library/bobcik_2026_uniform_exact_depth_limits/limits|Bobčík]]
couples running counts given the total. The comparison
here uses the stronger signed input from the proof.

## How to verify

Read `ph_scattered` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Check that the change of root uses the count at entry to
the interval and that the conditional count restriction is
accounted for at the date of each error separately.

The proof here uses only the signed input at a fixed root.
For arbitrary positions, see
[[theory/models_computation/tao_power_rate/L15087_moving_the_root_with_the_history/_index|L15087]].

## Roadmap

The projection onto $d$ bits need not have limit (3).
The bound at the original cut is necessary.
