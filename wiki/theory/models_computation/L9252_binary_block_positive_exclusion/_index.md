---
name: theory/models_computation/L9252_binary_block_positive_exclusion
title: "Positive integer exclusion for two shortcut parity blocks"
desc: "The open GE_bin target asks whether a positive integer can have an infinite shortcut parity word made from 1101110 and 1110110."
tags: []
sources: []
id: "L9252"
statement: "Let T(x)=(3x+1)/2 for positive odd integers x and T(x)=x/2 for positive even integers x. There is no positive integer x whose infinite parity sequence (1 for odd, 0 for even) along T is an infinite concatenation of the length-seven blocks 1101110 and 1110110."
status: "open"
depends_on: []
created: 2026-10-28T13:38:00Z
updated: 2026-10-28T22:24:28Z
---

# Positive integer exclusion for two shortcut parity blocks

[[theory/models_computation/_index|..]]

***

The target is denoted GE_bin. A positive integer with this parity constraint
would diverge. Each block has five odd and two even letters, giving the exact
maps

\[
F_0(x)=\frac{243x+287}{128},\qquad
F_1(x)=\frac{243x+251}{128}.
\]

Their literal guard classes are respectively \(x=91\pmod{128}\) and
\(x=39\pmod{128}\). For example \(F_0(91)=175\) and
\(F_1(39)=76\). Every positive guarded block increases the value by a
factor greater than \(243/128>1\). Intermediate values are at least a
quarter of their block's starting value, so the entire orbit would diverge.
There are never four consecutive odd
letters, including across block boundaries; hence every actual time would
have \(v_2(T^j(x)+1)\le3\). These are necessary features of the proposed
counterexample, not its exclusion. Here the number of consecutive odd
shortcut steps at an odd input is exactly its valuation \(v_2(x+1)\).

For a specified block sequence \(\epsilon_j\in\{0,1\}\), its unique
2-adic initial value is

\[
x=-\sum_{j\ge0}\frac{128^j c_{\epsilon_j}}{243^{j+1}},
\qquad c_0=287,\quad c_1=251.
\]

The same series converges in the real metric to a negative value between
\(-287/115\) and \(-251/115\). Different completions need not give the
same rational value; this sign is not a proof of GE_bin. If the block
sequence is eventually periodic, both sums are the same negative rational
geometric expression, so that subclass is excluded. Arbitrary aperiodic
sequences remain open. Finite guard words and their arbitrarily large
ordinary representatives also do not decide the infinite statement.

**Standing.** Open. No exclusion of all positive integers, independent
verification or strictly weaker keystone classification is claimed.

The [[research/cofactor_approximation/separation_and_comparison/evidence/_index|exact
finite evidence]] recomputes both affine maps and checks every residue
modulo 128 against its literal seven-step word. It verifies the displayed
reduction, not the infinite exclusion.

The [[theory/models_computation/L9253_binary_block_finite_height/_index|finite
normalized source exclusion]] rules out v_0<=10^100 for 13567 legal blocks,
where the physical shortcut value is x=36v-5. It leaves larger sources and
the infinite exclusion open. The
[[research/cofactor_approximation/kernel_selection/_index|growing-word selection
argument]] records the sufficient quantitative bound and exact obstructions.

[[theory/models_computation/L9262_normal_index_source_certificate/_index|The
normal-index certificate theorem]] supplies a conditional alternative:
primitive digit-minor relations at unbounded nonsingular Hankel indices
have nonzero ordinary source values. A specified height or evaluation
bound would exclude the source. The
[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/_index|required
uniform supplier]] remains open; the theorem does not change GE_bin's standing.

## Roadmap

The [[research/cofactor_approximation/ternary_capacity|original-preserving
capture route]] must either pay every such actual positive original or prove
the stated integer exclusion. Its normalized-family results do not provide
a forced occurrence theorem for this bounded-run class. A separation theorem
for the displayed 2-adic series at positive ordinary integers would settle
this added target; an empirical prefix search would not.
