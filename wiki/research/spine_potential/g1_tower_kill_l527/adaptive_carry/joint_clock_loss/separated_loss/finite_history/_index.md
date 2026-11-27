---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history
desc: Finite arithmetic horizons and continuous blends fail; complete-history tree prices and the uniform cycle estimate remain open.
tags: []
sources: []
created: 2026-10-27T19:45:00Z
updated: 2026-10-27T21:24:56Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/evidence/_index|evidence/]]: Exact replay of polynomial banks, paid cut partitions, cycle certificates and complete weighted packet trees, with finite scope explicit.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/trees|trees]]: The complete weighted tree objective, exact adaptive controls, and a primewise matching lemma whose simultaneous assembly fails.

***

The target is the missing uniform estimate in
[[theory/g1_tower/L3789_uniform_separated_cycle_loss/_index|L3789]].
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/_index|paid actual-word consumer]]
is held at author standing. Its fixed source and positive closing margin
are not changed by the tests here.

## Exact arithmetic horizons

For a generalized edge 2^K n=3^D m+C with D,K>=h and positive m,n,C
prime to six, set w=(1-epsilon)K-log_2 C+epsilon log_2 m-epsilon log_2 n.
R_r is the zero-floored maximal weight of a return to one in at most r
edges; I_r is the negative maximal weight of an access from one in at
most r edges. Their definitions optimize over every intermediate integer
and every exponent, with no finite search box.

[[theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/_index|L3792 gives exact fixed-horizon profiles]]
on two polynomial families. Every canonical prefix is integral and all
competing paths are included. The proof partitions an arbitrary signed
relation into minimal zero components before applying Evertse. It keeps
the full outside parts and handles every possible vanishing pattern.
Each separate horizon fails the Bellman inequality by an unbounded amount.

The proposed repair of blending finitely many forward and backward
optimizers is also false: [[theory/g1_tower/L3793_continuous_horizon_blend_obstruction/_index|L3793 rules out every continuous asymptotic finite blend]].
For fixed degree, the two normalized profile limits force potential
slopes at least one and at most epsilon. Their feature vectors approach
the same point when the degree subsequently grows. All constants have
already disappeared in the first, fixed-dimensional limit.

Neither result rules out a bank-dependent growing horizon. For fixed A,
the full return value sup_paths(sum w-A*length), with its zero floor,
would satisfy the Bellman inequality if finite. Its finiteness is the
open uniform-cycle-loss input, not a consequence of fixed-r finiteness.
The [coherent tree construction](trees.md) retains the whole original
history in a different way; its simultaneous height and mismatch price
is also open.

## Fixed-dimensional composition and every cut bank

The published [[../library/evertse_1984_sums_of_s_units/_index|Theorem 2 of Evertse]]
applies directly to positive summands, not to the zero-sum tuple obtained
by adjoining the negative endpoint. With S={infinity,2,3}, T={2},
binary minimum zero and X=2^N m, it gives, for each fixed number of terms,

```text
(product C_j) 2^(-N) >= c_(epsilon,r) X^(-epsilon).
```

No bound linear in r for -log c_(epsilon,r) is supplied. In the theorem's
proof the exceptional subspace coefficients and their cleared denominators
enter the induction constants. A count of subspaces does not bound these
heights. Fixed phase separation by h merely forces a nonzero relation to
have a coefficient at least 3^h; it gives no upper coefficient bound.

Apply this estimate separately to complete raw windows of at most r
edges, with beginning bank u and endpoint v. The source is odd and the
minimum binary valuation is zero, even when raw banks or tolls are
divisible by three. The outside parts are no larger than the raw tolls.
Writing all logarithms in base two gives

```text
N_window-sum_window log A_i
 <= epsilon*N_window+log out(u)+epsilon*log v+c_(epsilon,r).
```

For a partition into q such windows this yields

```text
Def_raw <= epsilon*K+log out(M)+epsilon*log m_end
  +sum_internal_cuts [log out(m_cut)+epsilon*log m_cut]
  +q*c_(epsilon,r).                                      (CL)
```

On one H1 source, q=O(k)=o(K). Put a=log_2(3). The original-source
envelope log X_raw<=a(K+d_0)+log M and X_raw=2^K m_end give
log m_end<=(a-1)K+O(1). Thus the two explicit clock terms in (CL)
sum to at most epsilon*a*K+O(1), with the SAME fixed epsilon.
Since log out(m_cut)<=log m_cut and Def_raw>=cK with c=1-3a/5>0,
every such partition must satisfy

```text
sum_internal_cuts log m_cut
 >= [(c-epsilon*log_2(3))/(1+epsilon)]K-o(K).              (NB)
```

A cofinal selector beating this necessary price would close the consumer;
none is constructed. The source and final endpoint are each paid once.
The [evidence](evidence/_index.md) minimizes the product of internal
cut banks over every partition with at most r edges per block, r=1,...,4.
For r=4 the ratios of minimum cut logarithm to K are approximately:

| Complete word | 8 resets | 16 resets | 32 resets |
| --- | ---: | ---: | ---: |
| regular ramp | 1.0520 | 3.3403 | 7.9405 |
| shallow burst | 1.0263 | 3.1797 | 7.5642 |

These are finite realizers with changing sources. They test the proposed
word-shape selector but refute no selector on one infinite H1 integer.
Terminating constant-depth fixtures likewise pay their large original
source. The sharper out(m) price does not improve the displayed ramps,
whose arriving banks are prime to three.

## Exact cycle control and limits

The asset `evidence/assets/beam_64.json` specifies a source-one generalized
cycle of 17 edges, h=2, total binary clock N=1790. With P the product of
its exact positive tolls, the checker verifies

```text
2^(99*1790) > P^100 * 2^(1090*17).
```

Its mean loss is therefore greater than 109/10. This disproves extending
the [finite A=10 certificate](../potential.md) to every generalized bank
at h=2; it does not disprove some larger finite A, nor the existence
claim over h. The four retained cycles arose from a width-24,
16-edge beam at requested clocks 16,32,64,128, followed by an exact paid
return. Discovery ranking used floating logarithms; only integer replay
of the retained edges and rational bound is evidence. No search maximum
or asymptotic growth inference is claimed.

Even epsilon=0 is too strong: on the one-edge cycle
2^K=3^D+C with K/D approaching log_2(3) from above through convergents,
K-log_2 C grows at least as log_2 D up to a constant. Both exponents
can exceed any fixed h. The positive epsilon*K charge in L3789 is
essential and prevents this family from refuting that claim.

## Standing and surviving inputs

The complete profile and blend proofs have author standing. The cut
calculation, integer cycles and tree calculations are finite evidence.
The exact open links are uniform cycle loss, or the cofinal weighted tree
price in [the tree account](trees.md), or an actual-word-only supplier.
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/rational_centers|rational-center output upper charge]]
and new small-target, nonzero, coherently nondegenerate moving forms
remain separate open alternatives. No Ru--Vojta conclusion is consumed.
Negative tolls invalidate the positive rearrangements; the multiplier-five
closing coefficient has the wrong sign. Seed seven's admissible source
one remains in every applicable control.
