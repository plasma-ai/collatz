---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/run_scope
title: "Run comparisons and the scope of exact carry coding"
desc: |
  Ordinary run bounds and a common-tail state obstruction have precise
  consequences without exhausting signed or band-selected counting.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:30:00Z
---

# Run comparisons and the scope of exact carry coding

***

This page records two exact restrictions on proposed simplifications of
the [selected-band construction](_index.md). They are author-recorded
results, not a refutation of the incidence frame or a proof of P5 exclusion.

## What a long ordinary run supplies

Let run(y) be the largest complete positive depth-{2,3} run cost from
y in z=x+1 coordinates, including the terminal depth guard. Put
c=log2(3), Lambda=log2(y+4)+1. For a finite complete run of cost R,
with prefix costs L_j,O_j, the exact affine estimate is

```text
3^O_j y/2^L_j <= z_j < 3^O_j(y+4)/2^L_j.
```

If L_j>=Lambda and cO_j<=R-Lambda, the actual past and remaining
future meet the original band windows. The anchors are distinct
ordinary integers and lie below 2^(R-Lambda-1). Counting these
indices gives, in the nonvacuous range,

```text
S_(floor(R-Lambda)) >= (R-Lambda)/(3c)-Lambda/4-2.
```

Conversely each full joint hit supplies a positive integer source y
with run(y)>(1+2c/3)log2 y-3c. The complete proof is
[[theory/g2_divergence/L4965_p5_run_count_comparison/_index|L4965]].
Writing lambda1=1+2c/3 and lambda0=1+3c/4, its consequences are:

- A uniform run(y)<=lambda log2 y+C with lambda<lambda1 forces
  every sufficiently large band to be empty.
- S_B=o(B) forces every run to be finite and
  limsup_(y->infinity)run(y)/log2 y<=lambda0.
- S_B=O(B^(2/3)) gives uniformly
  run(y)<=lambda0 log2 y+O((log2 y)^(2/3)+1).

These are implications with different constants. In particular the
last error is not O(1) at its leading constant. If MP_kappa denotes
the requirement that every complete run from y has odd cost at most
kappa log2 y+O(1), the last bound supplies MP_kappa for
kappa>(3/4)lambda0. It does not supply equality at that threshold.

Cofinally many empty bands do not imply S_B=o(B) by counting alone:
the pattern N_b=0 on even bands and N_b=1 on odd bands has infinitely
many empty bands and S_B asymptotic to B/2. This is a count sequence,
not a P5 orbit. It refutes the proposed count-theoretic implication
only. Nor do the displayed implications equate total-count decay,
eventual emptiness and an arbitrary finite-run estimate.

The geometric-band occupancy consumer deliberately changes the
conclusion being bounded. One run with R a fixed multiple of log y
occupies only boundedly many geometric labels. The preceding
lower count for S_B cannot be substituted for a lower count for H_J.
No independently confirmed strict weakening is inferred from this observation.

## First test of ordinary source chains

The retained 72 seed records represent 59 distinct positive sources.
Exact replay gives 987 anchor occurrences in bands at least three,
218 satisfying the sufficient past inequality and 200 satisfying the
sufficient future inequality. None satisfies both, and none is a full
joint hit even with the stronger past thresholds K_b+1 and K_b+2.
The half-window and quarter-window comparisons have 203 and 569
occurrences, respectively. The
[evidence](evidence/_index.md) retains only exact seeds and costs and
recomputes every guard; occurrences are not distinct integer counts.

A proposed dynamic program on these full-hit chains therefore has
no nonempty tested chain. This is a vacuous first test, not evidence
for a uniform chain inequality. Relaxed-window chains cannot be
silently promoted to the original windows. Quotienting all anchors
by their source also destroys the desired growth: one infinite
ordinary source would contribute one source class, whereas its
distinct visited band integers must still yield the contradiction.
An additional bound on an ordinary source's full-hit chain is open.

## Exact streaming carry states cannot stay bounded

For a finite word W over {2,3}, let

```text
2^L z_end=3^O z_start+E,
Q=(-E)3^(-O) mod 2^L in [0,2^L),
C=(3^O Q+E)/2^L.
```

A transducer that reads depth d and emits the next d+1 binary seed
bits must distinguish the response to every common future. For the
all-two continuation that residual response is

```text
r_W=-(C+4)/3^O=(g_W(-4)-Q)/2^L.
```

Both inverse branches preserve [-4,-8/11], whose diameter is less
than four; every nonempty Q is a multiple of four. Equal responses
at equal L therefore force equal Q and equal words. This proves
[[theory/g2_divergence/L4966_p5_streaming_carry_obstruction/_index|L4966's unbounded state requirement for this exact causal model]].
There are 2,37,377,4175 distinct responses at exact costs 12,24,36,48.
For W=3^k their reduced denominators are 3^(3k-2); the first three
responses are -2/3,-74/81,-398/2187. These facts are recomputed with
integer and rational arithmetic.

The quantified language includes all infinite 2-adic depth tapes.
It is not restricted to positive ordinary infinite orbits. An
inequality automaton may merge different exact responses, and a
noncausal coding may defer information. Neither is ruled out.

Allowing unbounded carry gives a precise repair, but no estimate.
If t is the new binary digit block, then

```text
t=(2^d-C)3^(-O) mod 2^(d+1),     Q_new=Q+2^L t,
r_(W2)=(r_W-t)/8,
r_(W3)=(r_W-t)/16+1/(12*3^O).
```

For one fixed positive seed, after all its bits have been emitted,
t=0 and the exact carry evolves by C_new=f_d(C). Thus this repair
returns to the original ordinary integer orbit problem. A finite
state inequality or a useful weighted estimate for these carries
is unproved; merely writing the recurrence does not supply one.

## Controls and exact scope

The 3x-1 map has the positive fixed anchor z=4. Its infinite run
refutes an analogous bound uniform over all sources. A single fixed
source does not refute a limsup assertion as y tends to infinity;
that distinction must be retained.

For 5x+1 use z=3x+1 in the lattice z=1 mod 3. Replacing 3 by 5
in the past-word threshold makes its word exponent
log2(theta)+log_5(phi), which is smaller than the ternary exponent.
An entropy upper bound alone supplies no distinction. The actual
step z=28 to 88 skips band 5, so the ternary no-skip band-occupancy
implication is absent. The identities and these controls give no
quinary exclusion and no unrestricted-H2 transfer.
