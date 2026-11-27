---
name: theory/models_computation/pair_trace/L10427_integer_energy_consumer/_proof
desc: "Distinct positive integer states give record and occupation consumers without a reciprocal-summability premise."
tags: []
sources: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/models_computation/pair_trace/L10427_integer_energy_consumer/_proof

***

At an odd step theta is multiplied by 1+1/(3x); at an even step it
is unchanged. Thus theta_n>=m and

    log(theta_n/m) <= (1/3) sum_(j<n, x_j odd) 1/x_j.       (1)

A prefix ending at a strict record has no earlier repeat, since a
repeat makes the entire later orbit periodic. After the first odd
step no state is divisible by 3. Before that step there are only
even steps. Consequently at most one odd input is divisible by 3,
and its reciprocal is at most 1/3. There is none if 3 does not divide m.

If A(t) counts positive odd integers not divisible by 3 up to t,
its two residue classes 1,5 modulo 6 give A(t)<=t/3+2/3. Partial
summation, including the endpoint at 1, gives

    sum_(k<=X, k odd, 3 not dividing k) 1/k <= 1+(log X)/3.

At a strict record let X=max_(j<n)x_j<x_n. Equation (1) gives
theta_n<=exp(4/9)m X^(1/9). Therefore

    h_n=x_n^(1/4)/theta_n^(5/4)
        >=exp(-5/9)m^(-5/4)x_n^(1/9).

Bounding h bounds every record, hence every state, as stated.
Omitting the exceptional reciprocal gives the improved constants.
An unbounded deterministic integer orbit never repeats and has
arbitrarily late records, with x_n>=n+1 at a record. This proves the
little-o consumer.

A bounded orbit is eventually periodic. Any positive cycle has an
odd step; its affine return x=lambda x+d has d>0, so lambda<1.
Along that cycle the total coefficient shrinks geometrically and
h=lambda^(5/4)/x tends to zero. This also proves the converse without
assuming that the only positive cycle is {1,2}.

For the occupation statement, the a-th positive odd nonmultiple of
3 is at most 3a. On a nonrepeating prefix of length n, (1) therefore
implies theta_n<=exp(4/9)m(3n)^(1/9). The H distinct positive integers
x_1,...,x_H satisfy sum sqrt(x_n)>=sum_(j=1)^H sqrt(j)
>=(2/3)H^(3/2). Using n<=H gives

    sum_(n=1)^H h_n^2
      >=exp(-10/9)m^(-5/2)(3H)^(-5/18) sum_(n=1)^H sqrt(x_n),

which is the stated exponent 11/9. Deleting a fixed initial segment
preserves a positive asymptotic lower bound: use the remaining
distinct states and the same denominator (3H)^(5/18).

The proof uses distinct ordinary positive integers, not a measure
law for parities. It uses no reciprocal-summability theorem. A finite
liminf of h alone need not select record times and is not a consumer
proved here. The minus-map cycle 5,7,10 instead has growing h on a
bounded orbit, so the positive-cycle converse is specific to +1.

## Verification

Author-recorded; no independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The exact evidence record]] gives the checked clauses and finite domains. Computation does not prove the universal supplier.
