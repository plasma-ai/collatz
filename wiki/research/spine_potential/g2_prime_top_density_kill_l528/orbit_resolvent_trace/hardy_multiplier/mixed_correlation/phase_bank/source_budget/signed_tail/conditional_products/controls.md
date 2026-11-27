---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/controls
title: "Exact controls for conditional phase products"
desc: "Complete sources, pure-phase projections, rigorous phase boxes and non-orbit failures delimit the conditional-density repair."
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:30:00Z
---

# Exact controls for conditional phase products

The finite tests retain one original source and complete its periodic tail when certifying full pd. On non-orbits the polynomial is always Q_N=sum_(t<N)s^(t+1)u^(T(x_t)); the failed equalities T(x_t)=x_(t+1) are recorded explicitly. All costs and projections are exact rational calculations. The joint-window and conditional-algebra tests use depth cutoff V=2 for positive ternary and quinary sources, and V=3 for the signed control. The separate past-word tests use V=2 throughout; a signed row can therefore have no selected times.

## Full joint window inputs

The finite rule of L4831 is evaluated on the following original sources. Negative increments occur for the cycle and the two completion inputs; the others listed have positive increments. These signs make no assertion about cofinal source-dependent payment.

| source | map | A,B | r |
| --- | --- | --- | --- |
| 1 | 3x+1 | 14,16 | 2 |
| 27 | 3x+1 | 72,74 | 3 |
| 2^16 | 3x+1 | 30,32 | 2 |
| (4^8-1)/3 | 3x+1 | 30,32 | 2 |
| 5 | 3x-1 | 13,16 | 2 |
| 13 | 5x+1 | 7,9 | 2 |
| 2081751768559 | 3x+1 | 165,166 | 4 |

The non-orbit tests are x_t=4(t+5)^2+1 at 31,32; the L4827 tape at 12,14; and the formal L4901_k1 marking at 14,16, all at r=2. Their positive gains or costs do not supply a theorem for an actual source. The formal marking sets x_t=2-b_t and marks t when x_t=1 or x_(t+1)=2; that marking is not asserted to be an orbit's full-pd predicate.

The earlier single-residual trials use eleven cases: the same complete-source types, source 27 at both N=64 and N=80, and the three non-orbit controls. Nine have positive residual gains; the glide and quadratic tape have no nonconstant original generator. Their direct coefficient convolutions are retained in the replay.

## Pure-phase algebra inputs

The table records two individual pure characters present in the tested original span. Variance means ||E[Y|pair]-E[Y|first phase]||_2^2. This is an exact Fourier sum, not the conditional kernel itself.

| source/control | N | v,w | abs(det) | variance |
| --- | --- | --- | --- | --- |
| cycle 1 | 16 | (2,0),(1,1) | 2 | 659 |
| source 27 | 80 | (2,0),(1,1) | 2 | 1875 |
| source 27 | 128 | (2,0),(1,1) | 2 | 39257 |
| 2^16 | 32 | (2,0),(1,1) | 2 | 1113 |
| (4^8-1)/3 | 32 | (2,0),(1,1) | 2 | 1113 |
| signed 5 | 16 | (3,0),(2,-2) | 6 | 215 |
| quinary 13 | 10 | (1,20),(2,70) | 30 | 6 |
| full-lattice tape | 32 | (1,0),(1,1) | 1 | 542 |
| formal marking | 32 | (1,0),(1,1) | 1 | 1672 |

No independent pure pair is present in the tested bank of source 27 at N=64, the glide at N=853 or the quadratic tape at N=64. This is finite absence, not an assertion about every later cut. Positive variance also occurs on controls, so variance alone has supplied no ternary distinction.

The replay checks the Fourier projector's idempotence, orthogonality, tower identity, and pullout identity for each original pure phase. It also checks a two-term inverse polynomial using exact second and third Fourier moments. Ten rational scalar certificates verify the global-denominator bound 12/(5N), including its geometric tail, at N=1,2,3,16,32,64,80,128,853,1024.

## Certified phase boxes

At (s,u)=(1,-1), source 1 at N=16 has one-phase conditional density 128 and pair density zero. At r=2, a rectangle in the two angular coordinates with radii 2/695 and 1/32 remains in the event {4^(-r)b>=3,4^(-r)c<=1}. Its Haar measure exceeds 1/177920 and its conditional gain is at least 1/1423360.

Source 27 at N=128 has densities 1868 and 72 at the same phase. At r=4, radii 1/111681 and 23/2389498 give measure greater than 23/4269784418208 and gain at least 23/34158275345664. Both pure phases were already present in its bank through scale three and may be used at scale four.

For f=sum f_(h,delta)s^h u^delta, derivative bounds are sum|h f_(h,delta)| and sum|delta f_(h,delta)|. The selected radii leave at least half the strict threshold margin. Rectangle measure is the product of radii divided by pi^2, and pi^2<16 gives the rational lower certificates above. There is no numerical quadrature. No two box gains are added without disjointness or an exact nested-refinement argument. Failure to find a box on the four-root grid is not an absence theorem.

## Past windows and shallow population

The complete-source window tests use 27, the glide 2081751768559, powers 2^m with m=64,256,1024, odd completions (4^j-1)/3 with j=32,128,512, signed cycles 5 and 17, and quinary cycle 13. Every decoded equal-word pair is in a repeated-state tail. The full positive least-residue populations are:

| ell | decoded positive words | endpoint full-pd, depth at most two | distinct whole window |
| --- | --- | --- | --- |
| 4 | 15 | 10 | 8 |
| 8 | 255 | 129 | 121 |
| 12 | 4095 | 1953 | 1927 |
| 16 | 65535 | 30192 | 30103 |

The endpoint predicate is decided by actual forcing through H=13 bit_length(y+1). Indeed T^h(y)+1<=(3/2)^h(y+1); cubing and dividing by 2^(2h) gives the upper bound (y+1)^3(27/32)^h. The exact inequality 8*27^13<32^13 makes this less than one for h>=H, so all later depth comparisons hold automatically. Earlier comparisons are checked directly. These finite counts vary the seed and are not a fixed-source asymptotic estimate.

[[theory/g2_divergence/L4834_haar_full_pd_probability/_index|The separate Haar recurrence gives exact probability intervals in its own model]]. Its positive full-pd probability does not supply the ordinary integer size condition. [[theory/g2_divergence/L4833_integer_window_and_shell_bounds/_index|The reciprocal-window counterexample and shell derivation keep their distinct scopes]].

## The next quantity to estimate

[[theory/g2_divergence/L4832_conditional_source_payment/_index|The open supplier needs enough exact nested conditional gain to pay the logarithmic baseline up to one permanent source allowance]]. The local boxes prove the mechanism can occur; the global-denominator variance bound proves that crude payment cannot suffice. A successful repair must use the literal positive integer forcing to control the local-density kernel at unbounded cuts, and must fail on the non-orbit controls precisely at their missing successor equations.
