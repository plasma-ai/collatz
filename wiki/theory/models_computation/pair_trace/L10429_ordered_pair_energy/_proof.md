---
name: theory/models_computation/pair_trace/L10429_ordered_pair_energy/_proof
desc: "The critical cumulative square retains each fixed source diagonal and its terminal boundary, while paying the fair reference."
tags: []
sources: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-31T20:58:55Z
---

# theory/models_computation/pair_trace/L10429_ordered_pair_energy/_proof

***

Each length-n parity word has a unique ordinary source in M_n:
its residue modulo 2^n has a unique lift congruent to 2 modulo 3
in [1,3*2^n). Induction through the even and odd inverse cylinders
proves the residue bijection, preserving all multiplicities even
when endpoints coincide. That residue bijection is the published
one of
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras's Theorem 1.2 with Corollary 1.3]],
also [[../library/everett_1977_iteration/_index|Everett's 1977 Theorem 1]],
derived directly here; attribution only, nothing is consumed from
either paper. The initial state (r,q)=(2,3) evolves by

    E(r,q)=((r+q*(r mod2))/2,q),
    O(r,q)=((3r+1+3q*(1-(r mod2)))/2,3q).

Here r=x_n, q=3^(o_n+1), and 0<r<q by induction. Consequently all
t_n lie in (0,1). Also kappa^n mu_n(m)=w_n(m)/2^n. The pair kernel is

    P(t,u)=integral_(max(t,u))^1 dv/v^3=(max(t,u)^(-2)-1)/2.

Expanding the finite square proves E=(9/2)D-kappa^(2n)/2.
The final subtraction uses the exact total mass kappa^n and retains
the terminal phase. The identity with h follows by dividing each
w by its theta. Its diagonal and kernel at most one give both bounds.

In one dyadic center band the kernel exp(-|log theta-log eta|)
is at least 1/2. For bands at index distance d>=1 it is at most
2^(1-d). The corresponding matrix has row sum 1+2 sum_(d>=1)2^(1-d)=5.
Applying 2ab<=a^2+b^2 proves the upper bound; discarding other bands
proves the lower bound. Abstract arrays with equal h on many widely
separated scales distinguish this norm from the square of S. They
do not establish strict separation on actual Collatz trajectories.

Positive carry gives theta_n(m)>=m. Hence the fair CDF vanishes
below 2/(3*2^n) and is at most t+1/(3*2^n)<=3t/2 above that point.
Integrating proves the stated fair-reference bound; polynomial n
times kappa^(2n) tends to zero. The triangle inequality in the
weighted L2 space proves the square-root comparison.

For any fixed finite set I of original positive integers define D_(n,I)
by the same double sum over that fixed set. It has the direct identity
D_(n,I)=2 integral_0^infinity [sum_(m in I,theta_n(m)<=u)w_n(m)]^2 du/u^3.
If a finite upper cutoff is used, its terminal mass is the mass of I,
not kappa^n. By the diagonal bound and L10427, bounded D_(n,I) is
equivalent to boundedness of all these finitely many orbits. This
fixed-set consequence does not assert time monotonicity.

## Verification

Author-recorded; no independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The exact evidence record]] gives the checked clauses and finite domains. Computation does not prove the universal supplier.
