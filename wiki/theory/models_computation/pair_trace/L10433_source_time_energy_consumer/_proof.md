---
name: theory/models_computation/pair_trace/L10433_source_time_energy_consumer/_proof
desc: "A source-dependent upper bound on signed time debt, or its weaker triangular average, excludes all divergent positive integer orbits."
tags: []
sources: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/models_computation/pair_trace/L10433_source_time_energy_consumer/_proof

***

Sum the exact cut recurrence along one parity subsequence. Under STP,

    E_(r+2K)^[M] <= E_r^[M]+C_(M,r)
                    +(15/2)kappa^(2r+4)/(1-kappa^4).

Moving its signed time sum to the left gives the stated identity
with P. Nonnegativity of P is precisely STP; defining P proves no bound.

Sum the recurrence a second time, retaining the starting energy:

    sum_(r=0)^1 sum_(j=1)^K E_(r+2j)^[M]
      =K(E_0^[M]+E_1^[M])+W_K(M)
        +sum_(r=0)^1 sum_(j=0)^(K-1)(K-j)(g_(r+2j)^[M]-L_(r+2j)^[M]).

The final sum is at most K A, where
A=(15/2)(kappa^4+kappa^6)/(1-kappa^4); leakage retains its negative
sign. If STA holds, division by K^(11/9) gives zero lower limit for
this nonnegative energy sum. A fixed canonical source in the cut
belongs to M_n at every sufficiently large n. Its retained diagonal
and L10427's occupation lower bound contradict that limit if its
orbit is unbounded. The finite initial segment and summable terminal
subtraction do not affect the contradiction. STP implies STA because
W_K=sum_r sum_(j=1)^K B_(r,j), bounded above by K(C_(M,0)+C_(M,1)).

Every positive source eventually has an odd step. Its actual output
y=(3x+1)/2 is congruent to 2 modulo 3 and fixed independently of the
horizon. For a source in (N,2N], that first odd input is at most
2N-1, so y<=3N-1. One fixed cut therefore covers the original interval.
An unbounded integer orbit cannot revisit a finite set infinitely often
without repeating; thus excluding unbounded orbits proves L529.

A bounded positive orbit eventually cycles with coefficient per period
less than one by the affine positive carry. Multiplying by its finite
initial coefficient shows lambda eventually falls below one. This is
coefficient stopping for the original source, without cycle exclusion
or an assumption identifying its eventual cycle.

The constants may depend on M. No claimed strict weakening of L529
follows: the converse from L529 to these mixed-energy estimates is
unproved. The fixed positive integer, not a changing CRT lift or a
Haar-typical word, supplies the diagonal used in the contradiction.

## Verification

Author-recorded; no independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The exact evidence record]] gives the checked clauses and finite domains. Computation does not prove the universal supplier.
