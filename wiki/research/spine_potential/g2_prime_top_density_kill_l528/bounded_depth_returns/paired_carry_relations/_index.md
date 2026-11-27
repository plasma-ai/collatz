---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations
title: "Paired return carries and the nonzero selection gap"
desc: "Integer low-weight rigidity, source-factor deflation and exact zero-line witnesses isolate the remaining weighted supplier for paired 32/23 returns."
tags: []
sources: []
created: 2026-10-26T10:10:39Z
updated: 2026-10-26T10:30:38Z
---

# Paired return carries and the nonzero selection gap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence/_index|evidence/]]: Literal positive prefixes, low-weight counting, full primitive filters, source deflation and the fixed distinct-window zero-evaluation witness.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/moving_filters|moving_filters]]: Explicit bounded-coefficient filters retain their source as width grows, but complete primitive height or zero evaluation blocks their unbounded supplier.

***

The target is [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's exclusion of divergent positive integer orbits with cofinal bounded-depth pd times]].
These calculations concern the restricted depth pairs 32 and 23. They
do not extract that geometry from every H2 orbit. The partial results
have author standing, tier 0; the whole target remains open.

## Exact normalization and the whole argument

Write z=x+1. A depth-d odd run followed by one even step has
2^(d+1)z'=3^d z+2^d. Composition of two runs gives

~~~text
128z_(j+1)=243z_j+136+36epsilon_j,
epsilon_j=0 for 32,    epsilon_j=1 for 23.
~~~

The binary convention here is the complement of the 0=23 convention in
the signed-return pages; coefficient heights and window ranks are
unchanged, but constants must be converted. In an infinite paired chain,
each macro endpoint begins a run of depth two or three and is divisible
by four. The macro identity gives z=-4 mod 9 after the first macro.
Thus after at most one macro, v=(z+4)/36 is a positive integer and

~~~text
128v_(j+1)=243v_j-9+epsilon_j,       x_j=36v_j-5.
~~~

Conversely an integral positive transition fixes the unique seven-step
parity cylinder of the specified pair. This follows by inverting the
odd coefficient modulo 128; literal replay is included in the evidence.
An infinite chain grows at least by the factor (243-9)/128>1, with
multiplier below 243/128. Its intermediate shortcut states have a fixed
positive lower bound relative to each departing macro endpoint, so the
whole literal trajectory diverges. Depths never exceed three, and every
depth-three anchor is pd. Such a chain is a restricted divergent H2
case, not a classification of all H2.

The complete route is as follows.

1. Start with one fixed positive integer source and its actual returns.
   **[GAP 1]** General H2 does not supply an aligned infinite 32/23
   chain; arbitrary depths and return gaps remain allowed.
2. In the restricted chain, a degree-d constant-column polynomial over
   m columns produces q^(d+m) divisibility of A v_0+B, with every
   original prefix retained. This exact construction is derived in
   [[theory/g2_divergence/L4291_short_column_source_deflation/_proof|the deflation proof's arithmetic-image calculation]].
3. **[GAP 2]** Supply such forms with nonzero evaluation at this same
   v_0 and unbounded primitive precision minus log-height. Shortness
   and a nonzero symbolic A do not suffice. The
   [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/supply|weighted-completion criterion]]
   gives a sufficient dominance condition; its uniform existence is open.
4. A nonzero integer form satisfies
   2^M<=|A v_0+B|<=v_0(|A|+|B|), contradicting unbounded surplus.
   This consumer is proved and uses one ordinary positive integer.

The unrestricted counterexample-conditioned supplier is equivalent to
L528 by the consumer and vacuity in the reverse direction. It is not a
verified strictly weaker keystone. The acting tool proposed for GAP 2
is weighted integral completion using the legal binary deposits.

## Integer propagation and its exact failure

[[theory/g2_divergence/L4290_paired_macro_additive_rigidity/_index|L4290 gives unique h-multiset sums for h<=127]].
Its counting bound supplies only a finite lower bound on v_0. The
high-weight filter (243,-371,128) instead equals the consecutive digit
difference. On the literal prefix 0010110 followed by zero, at
x_0=498160349124328615, its evaluation changes from zero to one.
For a nonzero output, pulling this filter back through q^(t+2) gives
(A,B)=(0,q^(t+2)(epsilon_(t+1)-epsilon_t)). Complete content consumes
all 7(t+2) bits, leaving a unit constant and no precision.

[[theory/g2_divergence/L4293_fixed_filter_source_annihilation/_index|L4293 classifies every fixed linear bounded filter]]:
boundedness forces the source factor qX-p. Formal aperiodic tapes can
have bounded integer innovations, so those innovations alone do not
prove periodicity or ordinary integer realization.

## Deflation repairs the symbolic part

[[theory/g2_divergence/L4291_short_column_source_deflation/_index|L4291 removes every source factor from a short constant-column relation]].
If q^m>2||gamma||_1, one division extends the column window by one,
lowers degree by one, and shrinks the norm by 115. Total original
precision is preserved. The resulting image has nonzero source
coefficient, with a smaller complete-height upper bound.

[[theory/g2_divergence/L4292_short_relation_nonzero_evaluation/_index|L4292 refutes the further automatic-nonzero-evaluation inference]].
Its exact positive integer history has thirteen distinct length-six
windows and a short relation with primitive pair (1,-v_0). Precision
is 126 and primitive surplus lies between 17 and 18, but evaluation is
zero. Its full orbit reaches 1. The relation fails weighted dominance,
so another selected direction could still work.

The [moving-filter construction](moving_filters.md) avoids fixed-filter
rigidity with uniformly bounded coefficients and growing degree. Its
minimal source coefficient is preserved; primitive height, or zero
evaluation, then prevents unbounded useful gain.

## Controls and remaining pressure

None of the real affine identities separates all ternary from quinary
orbits. The multiplier 243/128<2 changes to 5^5/128>2 in the quinary
pair. The signed cycle 5,7,10 is not excluded. A positive finite lift
has no standing as an infinite positive realizer, and a varying sequence
of such lifts cannot replace one fixed source.

The useful repair must select a relation off the actual integer zero
line while retaining full primitive height. Deflation resolves symbolic
cancellation but leaves that evaluation gap. Weighted dominance and
other legal-deposit selection theorems remain possible; neither a larger
rank census nor a bounded carry alone supplies them.
