---
name: research/g0_cycles/nonaffine_words/source_selection/continuation/local_tests
desc: "Literal local windows and valley tests preserve exact failure scopes without a mixing or random-model premise."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# research/g0_cycles/nonaffine_words/source_selection/continuation/local_tests

***

The thirteen literal inputs in the [[research/g0_cycles/nonaffine_words/source_selection/continuation/evidence/_index|evidence package]] all have counts (15601,24727). Only inputs 1,2,5,7,11,12 meet
the normalized minimum floor 330750. The others are calibration inputs,
not floor-qualified source substitutes. Input 11 is [[theory/g0_cycles/L13128_native_all_clock_sum_supplier/_index|L13128]]'s
native sum obstruction. None is an ordinary countercycle.

## Local endpoint and backward-window tests

Write z=min C_i/D. For actual local minima i with C_i/D<=2z, lags
1<=h<=16 and phases k in [z,4z], test both signs of

    C_(i-h)+C_(i+h)-2C_i+sigma C_k.

All 43872 tuples across the thirteen inputs fail strictness, including
4320 on input 11. This refutes that native restricted supplier, not all
endpoint combinations. Signed increments pass the same qualified input.

Next let I contain phases in [z,2z], J those in [2z,4z], and choose the
least beta with q=3^beta>4z. For the actual beta-step backward word U
ending at i, r_i=C_i/D is congruent to C(U)/2^A(U) modulo q, because
2^A(U)r_i=3^beta r_(i-beta)+C(U). A Schur relation r_i+r_j=r_k
modulo q with i,j in I and k in J would be an odd nonzero strict
full-D certificate. The replay computes the residues both ways. All
9927 triples fail, including 810 at beta=13 on input 11. Broader
height-matched five-term cells lie outside this obstruction.

## Local integer capacity is not cyclic linkage

Among odd x in [330750,661500] not divisible by three there are
110250 candidates. Follow the actual ordinary forward map while values
remain at least 330750, stopping when accumulated binary clock reaches
20. There are 7880 surviving starts with distinct variable-length clock
windows; their weighted mass sum 330750/x is approximately 5177.87956.
This greatly exceeds a proposed mass requirement near 18.05.

Every survivor has arbitrarily long finite backward extensions above the
floor: for y prime to three, choose a of the parity making (2^a y-1)/3
integral. Among the three such residues modulo six, two keep the new
value prime to three; adding six makes it as large as needed. The replay
checks twenty backward steps for 32 survivors; the argument supplies
arbitrary finite extension. These are separate integer trajectories,
not phases of one periodic source. Their availability neither proves
nor refutes a source-conditioned cyclic mass theorem. [[theory/g0_cycles/L13131_signed_local_time_bounds/_index|L13131]]
explains why the weighted local-time bound alone does not localize it.

## Nonaligned literal projection

On input 11 take the odd representative of r_i modulo 3^p in [1,2*3^p),
and all literal ordinary integer edges between these vertices. This permits
nonaligned rewiring. At p=10,...,16 the only cycle is {1}; at p=17,18
there is no cycle. Vertex counts are 1273,2303,4062,6490,9204,11591,
13265,14320,14922; corresponding edge counts are 656,1233,2136,3130,
3963,4418,4550,4503,4572. No nonconstant lower-rank target appears.
The same procedure retains the actual sign/multiplier controls once
the representative interval contains them. Other representatives and
source-conditioned rewiring remain open; unchanged-itinerary correction
still uniquely recovers the original rational cycle.

## Model scope

For |N/D|>=1, a sum of 3^(-floor(log_3|N/D|)-1) is an expectation
only under specified uniform valuation marginals; at exact powers the
strict inequality requires floor+1. Such marginals are not proved for
these coupled tuples, and a Poisson claim additionally requires dependence
control. The 40 pair hits on input 11 are two transport classes.
Likewise d=D/g gives a cell's lattice capacity, permitting collisions
when d>1 but not forcing the tested sets to overlap. At d=1 opposite
coefficient parities are disjoint; a structural lower bound contradicting
that disjointness remains a logically available proof route. No such
bound is proved here. Sparse failures, heuristic success rates and
absolute Fourier bounds do not establish a method-wide impossibility.
