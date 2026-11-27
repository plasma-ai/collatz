---
name: theory/g1_tower/L3861_bounded_two_phase_consumer/_proof
desc: Proof and exact scope of L3861.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# theory/g1_tower/L3861_bounded_two_phase_consumer/_proof

The [[theory/g1_tower/L3861_bounded_two_phase_consumer/_index|claim card]] states the complete hypotheses and standing.

Write x=s 2^a q^b and remove the full gcd of (x,Z-x,-Z).
For b>0 and a<N the primitive triple is

    (s q^b, 2^(N-a)u-s q^b, -2^(N-a)u).

For b>0 and a>N it is

    (s 2^(a-N)q^b, u-s 2^(a-N)q^b, -u).

The residual is odd and prime to q, so R=H/(u|residual|).
At positive sign, write the fixed primitive endpoint as T and the
positive first coordinate as p. Below balance the weight is
T^(63/64)/(u(T-p)), increasing in p; above balance it is
p^(63/64)/(u(p-T)), decreasing in p. These are the weights R/H^(1/64).
Consequently only the two neighboring q powers, clipped to the range,
are needed. At negative sign R=1/u and H=T+|p|; the positive sign
at the same exponents has larger R and no larger height. When a>N
and 2^a q>=Z, all b>=1 are already above balance, and larger a makes
the best such weight decrease. At a=N the residual can have a large
binary valuation; the reduction retains this entire finite column.

For b=0, off the clock the q valuation v of the residual gives
R=q^v/u for negative sign. Its primitive height decreases up to a=N
and increases afterwards. For positive sign, on a<N put
T=2^(N-a)u: the weight is q^v T^(63/64)/(u(T-1)), increasing with a.
On N<a<log2 Z it is q^v/(u-2^(a-N)) divided by u^(1/64), also
increasing; after real balance it decreases. The clock is retained
separately. Thus at a fixed valuation, the best candidate is nearest
the indicated center on its side, with both window ends respected.

One need not enumerate exact-valuation strata. For an exponent of
valuation v, the class of exponents with valuation at least v contains
it. A nearer representative in that class has at least its q factor and
at least its smooth-height weight. If that representative is the zero
residual, its two neighboring class members suffice. Starting with the
level-zero class also covers valuation zero. Clipping to the first and
last admissible class members is necessary when the window stops
before balance.

The order of 2 modulo q is q-1 for q=3,5, and v_q(2^(q-1)-1)=1.
The binomial expansion shows that taking a q-th power raises this
valuation by exactly one. Induction gives order (q-1)q^(L-1), the
full unit-group size. Every root therefore lifts uniquely among the q
extensions. Root representatives are nondecreasing with L. The search
ends when the representative exceeds A_max; if it is an exact zero
residual and the period already exceeds A_max, only that omitted
exponent remains. Every other fixed exponent has finite valuation,
which proves termination.

For R_1=n_1/d_1 and R_2=n_2/d_2, exact comparison of R^64/H is

    (n_1 d_2)^64 H_2 versus (n_2 d_1)^64 H_1.

The evidence first rejects disjoint rational mantissa bounds and uses
this comparison whenever those bounds overlap. Logs report sizes only.
For an endpoint z=2^N q^nu v and any chosen G dividing v, factoring
q^nu G reduces outputs (s G q^nu 2^a q^b,z-s G q^nu 2^a q^b)
to this theorem with u=v/G. It does not choose a useful divisor G.
The same full norm is used before and after the signed lift.
