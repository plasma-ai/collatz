---
name: theory/g2_divergence/L4714_fixed_odd_inverse_minimum
title: Inverse predecessors of a two-block history need additional odd steps to descend
desc: An exact relative-carry argument prevents inverse exponent savings on words in 110 and 1110 and forces any smaller positive ancestor to use more odd steps.
tags: []
sources: []
id: L4714
statement: >-
  Let a positive integer n realize a nonempty finite shortcut 3x+1
  word made of blocks 110 and 1110, with k odd steps and endpoint y.
  Compress its reverse path into exponents (2,1,...,1), d entries per
  reversed block of depth d in {2,3}. For every j<=k, any integral
  alternate inverse path of j odd steps I_e(v)=(2^e*v-1)/3, e>=1,
  has accumulated exponent at least the original j-step reverse path.
  If its values are positive, its j-th value is at least the original
  j-th value and hence at least n. At a complete reverse-block boundary,
  equal exponent totals force the original predecessor value. In
  particular every positive ancestor m<n of y under the shortcut map
  must use more than k odd steps before reaching y.
status: proved
tier: 0
lean: Collatz.L4714.claim
depends_on: []
created: 2026-10-28T00:10:00Z
updated: 2026-11-25T01:24:40Z
---

# Inverse predecessors of a two-block history need additional odd steps to descend

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
The declaration named in the `lean:` field, `Collatz.L4714.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded. No
independent examination is claimed. The endpoint y may be even, so
I_e is a shortcut inverse segment; its exponent need not be the full
Syracuse valuation at the final endpoint.

## Exact relative carry

An inverse path of j odd steps and exponent total E has value

$$y_j=(2^E y-D)/3^j,\qquad D_0=0,\quad
D_{j+1}=2^{e_{j+1}}D_j+3^j.$$

Compare an alternate integral path z_j to the original reverse path.
Let s be its exponent total minus the original total. While s>=0,
write z_j=2^s y_j+K. Starting with s=K=0, an original exponent a in
{1,2} and alternate exponent b>=1 give

$$s'=s+b-a,\qquad K'=\frac{2^bK+2^{s'}-1}{3}.$$

If s'>=0, both paths' integrality makes K' integral, and K>=0 implies
K'>=0. The issue is whether s can first become negative.

## Excluding the first exponent saving

A first negative s requires s=0,a=2,b=1. Original exponents two occur
exactly at the beginnings of reverse blocks. Before this proposed step,
the original path has traversed complete blocks. For their odd count j,
exponent total E and offset D,

$$D\le5(3^j-2^E).$$

Indeed each forward block sends -5 to at most -5: block 110 fixes it
and block 1110 sends it to -29/4. Composing increasing affine maps
preserves that inequality. Any alternate path's offset D' satisfies
D'>=3^j-2^j, obtained by choosing every exponent one. Thus at s=0,

$$0\le K=(D-D')/3^j
 \le4-\frac{5\,2^E-2^j}{3^j}<4.$$

For j>0 both predecessor values are odd, so K is even. Hence K is 0 or
2; at j=0 it is 0. The original exponent two requires y_j=1 modulo 3.
The proposed exponent one requires y_j+K=2 modulo 3. This would require
K=1 modulo 3, impossible. Therefore s stays nonnegative, and so does K.

For positive original y_j, the alternate value 2^s y_j+K is at least
y_j. All original states within a positive block history are at least
n: each odd step increases its positive input, and each complete block
has multiplier greater than one and positive additive term. This proves
the predecessor comparison for every j<=k.

At a whole-block cost tie, K is actually zero. If a block of depth d
starts with s>0 and ends with s=0, its total exponent difference is at
least -1. It must therefore start with s=1 and use every alternate
exponent one. The original inverse block and the all-one block have
the same offset, giving

$$K_{\rm end}=2^d K_{\rm start}/3^d.$$

If integral, this is divisible by 2^d>=4, contrary to K_end<4 unless
K_start=0. But at positive s the odd alternate value forces K_start
odd. If the block starts at s=K=0, its first alternate exponent must
be at least two, and equality of the total costs forces exactly the
original sequence. Induction proves the tie assertion.

An even positive ancestor below n would give an odd ancestor still
below n by removing its initial halvings, without changing its odd
count. A zero-odd-step ancestor is at least y. Hence neither case
evades the conclusion about the required number of odd steps.

## Controls and scope

For 3x-1 the same offset calculation gives
z_j=2^s y_j-K_j, with nonnegative combinatorial K_j. The exponent
obstruction transports under sign reversal, but the positive-value
comparison no longer follows from it. The signed cycle 5,7,10 survives.

For 5x+1 use the negative fixed point -7/17 of block 110. Block 1110
sends it to -53/68, which is smaller. At a whole-block cost tie the
same proof gives

$$0\le K<7/17-1/3=4/51<1,$$

using the minimum alternate offset (5^j-2^j)/3. Thus K=0. A first
saving would require 4K=1 modulo 5, again impossible. The obstruction
also holds for this quinary block language and cannot alone exclude
divergence.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|finite inverse-word check]]
compares all 149 block words with two through sixteen odd steps against
every inverse exponent composition with no larger total. It is a
counterexample test of the argument, not its proof for arbitrary length.

## Roadmap

The stated obstruction is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/inverse_carry|extra-odd-step repair]]
has explicit smaller predecessors in selected source phases, but no
infinite source-phase supplier. This lemma rules out only the fixed
odd-count shortcut. It neither excludes all positive block survivors
nor proves L528.
