---
name: research/spine_potential/fixed_source_phase_discrepancy/fractional_green
desc: "A fractional positive-source Green repair pays every local edge but leaves a precise late fixed-source summability estimate."
tags: []
sources: []
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T20:10:53Z
---

# research/spine_potential/fixed_source_phase_discrepancy/fractional_green

***

The target is absence of divergent positive shortcut orbits. The
[[theory/models_computation/pair_trace/L7772_fractional_green_boundary/_index|fractional Green theorem]]
constructs a positive function paying every actual predecessor edge. Its
global norm remains the explicit
[[theory/models_computation/pair_trace/L7773_fractional_green_summability/_index|open late-source estimate]].

This global summability condition implies L529 and a polynomial stopping
bound. No converse is proved, so it is not a strictly weaker keystone.
The [[research/spine_potential/fixed_source_phase_discrepancy/ordered_sampling|fixed-block moment replacement]]
drops this global source weight and gives a win-equivalent supplier; its
signed arithmetic bound is also open. Pointwise Green finiteness remains
a genuine theorem for the stated weight, not an automatic consequence of
writing a nonnegative resolvent. For $v(m)=m^s$, every all-even ancestor
$2^t x$ contributes $x^s$, so the resolvent diverges at every endpoint.

This shares the positive inverse-operator mechanism and source boundary
with [[theory/models_computation/pair_trace/L7550_stopped_renewal_boundary/_index|L7550]].
The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/failed_closures|recorded failures]]
and [[theory/models_computation/pair_trace/L7553_sublinear_profile_obstructions/_index|local-profile obstructions]]
do not prohibit an arbitrary nonlocal positive function. The fractional
choice s=1/4, alpha=5/4 produces a strictly contracting homogeneous
ternary mean, but no integer-sampling theorem is inferred from that mean.

## Complete conditional argument

1. Fix v(m)=2^{v_3(m+1)}/(m+1)^(5/4) on all positive integers.
2. The valuation profile fails at x=1, and the complete even resolvent
   fails at x=20. Their exact infinite witness families are in L7772's proof.
3. The full Green series W=sum_t P_s^t v is pointwise finite and satisfies
   W=v+P_s W. Positive carry handles noncyclic endpoints; rho<1 handles
   positive cycles. This step is proved without classifying the cycles.
4. The total mass with m>=2^t is bounded by the explicit geometric
   constant in L7772. **[GAP]** Sum the complementary late original-source
   contribution. Each fixed m remains there at every sufficiently late t.
5. If the total mass M is finite, sigma(m)<=M/v(m). For each fixed I_N,
   J_N=ceil(M(2N+1)^(5/4)) and K_N=N*2^{J_N} supply the original
   selected homogeneous discrepancy inequality. L6001 yields L529.

The full Green repair pays all local resets; another local profile alone
will not address the remaining global norm. The exact source weights
already pay the initial moving all-odd family: at m=2^H-1 its weighted
endpoint mass to the fourth power is (3/64)^H. Nevertheless the full
l1 operator norm is (3/2)^(H/4), so uniform operator contraction is false.
Neither observation decides strong decay or summability from this fixed v.

## Finite first tests

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|replay]]
checks the exact rational fourth powers for both failed profiles, divisor
counts through 65536, complete-period parity histograms through depth 10,
fixed starts 27 and 31 at horizons 22 and 55, and 63728127 at 100 and 375.
It also checks the prescribed moving all-odd prefixes through 22 and 55.
These checks use the same ordinary sources at each of their horizons.

For every source m<=262144, the finite Green calculation follows the
actual orbit to the known 1,2 cycle and evaluates its convergent tail by
F_s(m)=1+c(m)^s F_s(T(m)). It finds no unresolved source in that range.
All arithmetic decisions about orbits and guards are exact; the F_s sums
are floating point diagnostics. For M=256,1024,4096,16384,65536,262144,
the cumulative spiked source sums are approximately 124.195853,
146.516550,161.765538,172.996528,180.723802,186.219692.
The final source band (131072,262144] contributes approximately 2.514718.
The corresponding plain-weight cumulative sum is approximately 112.255318.
No infinite bound, including a conjectural numerical ceiling, follows.
The trajectories merge and are not independent samples.

The partial un-killed sums through H are approximately 35.071823 and
110.328401 for source 27 at H=22,55; 36.661119 and 107.435284 for source
31; and 540.598417 and 1533.302094 for source 63728127 at H=100,375.
The code also retains exact source-weighted endpoint fourth powers.

## Controls and integrality

For 3x-1 the actual cycle 5->7->10->5 has coefficient 9/8. A finite
positive supersolution would force w(5)>=(9/8)^(1/4) w(5), impossible.
The corresponding Green sum diverges at the cycle endpoint. The positive
cycle carry used in L7772 changes sign and its conclusion fails.

For 5x+1 the homogeneous mean at b=3/2 is
(1+sqrt(5))/(2sqrt(2))>1. The fair positive quarter-moment is also
greater than one: (5/2)^(1/4)>5/4 and 2^(-1/4)>4/5. The crude
large-source tail ratio becomes (5/4)^(1/4)>1. These locate the losses
of decay without assuming an ordinary divergent five-map orbit.
Pointwise Green finiteness alone can still hold there, illustrating why
that theorem is insufficient.

The path expansion, positive predecessors, divisor counts and positive
carry concern ordinary integers. The same fixed v and the same m are used
at every horizon. Complete-residue means are auxiliary calculations and
never replace the original-source late terms.

## Standing and next estimate

L7772 is author-recorded; L7773 is open. The finite evidence is consistent
with a summable dyadic-source tail, but no bound on that tail is known
here. The next proposed estimate is the uniform weighted source-band
bound stated in L7773's roadmap. The older structured paid-cost supplier,
FACT and AREA remain open alternatives, with no new necessity claim.
