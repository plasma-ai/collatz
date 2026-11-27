---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes
title: "Growing native prefixes with both source functionals"
desc: "An all-parity chart and sharp exceptional-rank elimination reduce a whole-orbit sketch to one open directional price."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T18:30:22Z
---

# Growing native prefixes with both source functionals

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/binary_block_test|binary_block_test]]: GE_bin is covered by the conditional whole-source consumer but remains unexcluded at its native upper-price gap.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/_index|directional_price/]]: Exact normalized optimization, source-retaining binary Padé relations and the remaining unbounded arithmetic estimate.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/evidence/_index|evidence/]]: Integer and rational replay of native rows, balanced hard components, periodic defects and arithmetic controls.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/limits|limits]]: Periodic defects, native cross-ratios, nonunit companions and an explicit real-only control separate finite constructions from the open source price.

***

L529 remains open. The construction keeps one unchanged positive ordinary
integer and every literal shortcut parity. Its finite algebra is
unconditional; its infinite price consumer uses author-standing L6000.
No independent review or strictly weaker keystone status is asserted.

The exact open assertion is [[theory/models_computation/growing_burst_arithmetic/L8200_native_bounded_directional_price/_index|L8200: bounded native directional price]].
The whole-target sketch has the following links.

1. For the actual orbit define epsilon_j=n_j mod 2, S_j=sum_(h<j)epsilon_h,
   E_j=j-S_j, g_j=3^E_j, Y_j=g_j n_j and d_j=epsilon_j g_j.
   [[theory/models_computation/growing_burst_arithmetic/L8197_native_parity_chart_rigidity/_index|L8197 gives the exact all-parity integer chart and full original lift]].
   It covers every conductor pattern; no slope regularity or paired-to-general
   conductor bridge is assumed. Its digits are unbounded, not binary.
2. At b=N+1, L=floor(3N/4), M=b+L, let K_N annihilate all digit windows
   (d_(k-i))_(i=0)^N for b<=k<M. Put s(a)=sum a_iY_(b-i),
   Gamma(a)=sum a_i g_(b-i), B_Y(a)=sum |a_i|Y_(b-i).
   [[theory/models_computation/growing_burst_arithmetic/L8195_finite_source_functional/_index|L8195 supplies 2^L divisibility of s and its paid source-zero alternative]].
3. [[theory/models_computation/growing_burst_arithmetic/L8199_native_two_functional_consumer/_index|L8199 supplies the second functional and the exact inequality]]

       B_Y(a)/(2^L |Gamma(a)|) >= mu_N/R_N,
       mu_N=min_(L+1<=j<=M)n_j,
       R_N=max_(1<=j<=b) C_(j+L)/C_j, C_j=Y_j(2/3)^j.

   On a hypothetical divergent original, distinct states and
   [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's reciprocal estimate]]
   imply C_j<=n_0 exp(K_0/3), K_0=8/(1-2^(-1/40)). Thus R_N is bounded
   and mu_N tends to infinity. Every Gamma-useful normalized price diverges.
4. **[GAP BQ]** Prove L8200: on unbounded scales with consecutive ratio at
   most 5/4, either the joint image (Gamma,s)(K_N) has rank at most one,
   or one actual integer row has Gamma!=0 and
   B_Y<=C(n_0)2^L|Gamma|, for a constant independent of N. No such
   source-conditioned upper bound is held. A source-zero row s=0 is
   available algebraically in rank two, but has no established price bound.
   It is optional, not a restriction in L8200.
5. Under BQ and divergence, the price branch is eventually impossible.
   Rank at most one gives a nonzero degree-at-most-L+1 recurrence on
   N-1 starting positions. [[theory/models_computation/growing_burst_arithmetic/L8196_sharp_recurrence_gluing/_index|L8196 glues these recurrences with only the two-entry loss]]
   because N_t>=L_(t+1)+2 and N_(t+1)>=L_t+2 eventually. The fixed
   recurrence determines parity by a finite state rule; ordinary integrality
   across every repeated period forces an actual cycle, a contradiction.

This is a conditional whole-L529 argument, with BQ as its only unproved
new input and L6000 retained at its existing standing. Cycles remain a
separate problem. The hypothesis BQ is not shown strictly weaker than L529.

The previous strict sub-unit source-price operation remains open too:
a source-nonzero integer row has bill at least 2^L. The Gamma operation
instead asks for a bounded ratio, which divergence would force upward.
It is an alternative consumer, not a proof of the original L8194 supplier.
Scaling a row scales both bill and Gamma. Clearing a common denominator
does not change this ratio, but one must still exhibit a native direction
with the required relative price and evaluate its actual integer lift.
No small projected vector gives that direction automatically.

The full affine lift is

    v_j=a_(b-j)3^E_j 2^(b-j),
    A=sum v_j3^S_j, B=sum v_j B_j, W=sum |v_j|,
    2^j n_j=3^S_j n_0+B_j.

It has A n_0+B=2^b s(a) and complete positive bill 2^b B_Y(a).
A source-zero row with A!=0 has gcd(|A|,|B|)=|A| and only the primitive
root row. Some witnessed rows have A=B=0. Gamma is neither content
nor conductor gain. The original positive-one carry is retained in B_j.

The [[theory/models_computation/growing_burst_arithmetic/L8198_balanced_recurrence_directions/_index|balanced construction in L8198]] enters the hard
recurrence component of L8193 and supplies an actual geometrically useful
row of height O(rho^(t/3)). Full paired realizations show why this finite
construction does not pay on the changing originals used to realize it.
The [failed repairs and finite controls](limits.md) identify the precise
additional arithmetic that is needed. The [evidence entry](evidence/_index.md)
replays exact witnesses without repeating slow lattice discovery.

The next useful attack would bound a direction outside ker(Gamma) using
the unchanged ordinary source, not merely the real normalization. One
concrete question is whether local recurrence lattices can be balanced
at all their additional primes while charging only the chosen direction.
The explicit nonunit companions in the controls are its first hard
instances. Another is a source-conditioned dual estimate for the
Gamma functional with the whole original lift. Neither estimate is held.

For related interfaces, this supplies a complete arbitrary-conductor
consumer and joint-rank elimination. It supplies no bounded common future,
cofinal primitive quality, delayed-bank identification, return count,
arrival bound, or positive boundary occupation. In particular it does not
settle the open inputs called content_crosslevel, variable_gap,
pair_trace_r5, or sparse_transport.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/binary_block_test|GE_bin binary-block test]] makes a
required hard subclass explicit. L8201 prices its Gamma directions by
an exponentially increasing lower bound using exact block normalization,
without L6000. The BQ upper estimate would exclude that subclass through
the same exceptional-rank consumer; the unconditional exclusion remains
open. Finite block realizers do not supply it.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/_index|directional-price analysis]] identifies the exact normalized integer optimum with its rational dual, retains the full source in binary Padé constructions, and states the remaining unbounded source estimate. Its exact certificates and controls do not supply BQ or GE_bin exclusion.
