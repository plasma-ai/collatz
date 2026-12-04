---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_binary_blocks
title: "The binary-block ordinary-source target"
desc: "GE_bin remains open at aperiodic original-source prices, or at an unbounded-lag descent in the broader bounded-odd-run class."
tags: []
sources: []
created: 2026-10-28T14:20:00Z
updated: 2026-10-28T19:23:11Z
---

# The binary-block ordinary-source target

***

GE_bin is the open statement that no positive ordinary integer has a full
shortcut 3x+1 parity word in {1101110,1110110}^N. Such a source would
diverge and have odd runs of length at most three, hence full depth at
most nine and a present-dominated cut in every block. Excluding it is
an explicit extra target within the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|ordinary-source argument]].
It has not been proved, refuted or replaced by the conditional consumers.

[[theory/g2_divergence/L4895_binary_block_source_prices/_index|L4895 gives the exact block-price interface]].
For a k-block address sigma the least ordinary source is
r_sigma=(-B_sigma)*(243^k)^(-1) modulo 2^(7k), with B updated by
B_(sigma i)=243B_sigma+2^(7k)B_i, B_0=287 and B_1=251.
Every next block pays j*2^(7k) for an integer 0<=j<=127. The minimum
m_k over all addresses is nondecreasing, and GE_bin is equivalent to
m_k tending to infinity. This is an equivalent original-source supplier,
not a certified weaker keystone.

The whole sketch has two alternatives, with each gap explicit:

1. **Direct original price.** Block arithmetic and exact nested-cylinder
   prices are proved. Every eventually periodic address is excluded by
   its negative rational source. **Gap:** force unbounded original lifts
   for every aperiodic address. A finite-state reduction would need to
   keep the growing affine numerator or another invariant carrying its
   full source price; the carry residue alone is insufficient.
2. **Smaller-source descent.** A least divergent source with eventually
   bounded odd runs cannot have bounded half-source lag: a bound K would
   transfer divergence and the odd-run bound (2K+1)R+2K to its smaller
   half-source. **Gap:** obtain a source-preserving descent in its
   unbounded-lag remainder. This least source belongs to a broader class;
   there is no proof that it retains the binary-block language.

The direct first test enumerates every address through 14 blocks and
replays every minimizing source. Its final minimum is
59718906902231428199135911. The table is exact but finite and supplies
no all-depth lower bound. The periodic proof and the bounded-lag reduction
are the paid mathematical inputs; the aperiodic price theorem or actual
unbounded-lag descent is still missing. Increasing the census alone
does not provide that input.

A possible continuation is an invariant for the affine numerator together
with the nested least representative. Its first symbolic test must cover
both extension choices and retain the exact j in the price equation;
the retained 14-level table is a check on any proposed invariant. Another
line could attack the broader bounded-odd-run class directly, beginning
with the first unbounded-lag case left by the proved half-source bound.
Neither mechanism supplies a finished theorem here.

The [fixed-source invariant analysis](binary_source_invariants/_index.md)
tests this continuation while retaining both lifts. L4896 obstructs
additive digit ranks and two window repairs; L4897 classifies universal
finite-lookahead affine recodings; L4898 prices complete-run repairs;
L4899 bounds the switch-correction budget and excludes bounded integer
carry repair. All have author standing only. Their scoped failures leave
nonlinear and infinite-source restrictions open, rather than supplying
aperiodic exclusion. The linked sketch records the exact remaining
integrality question, corrected real shadows, repetition restrictions,
and additional block-language targets. Its published comparison is
conditional: Dubickas's full factor-complexity conjecture at 243/128
implies GE_bin; its proved linear complexity bound does not.
