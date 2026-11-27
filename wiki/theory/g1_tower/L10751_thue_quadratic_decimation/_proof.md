---
name: theory/g1_tower/L10751_thue_quadratic_decimation/_proof
desc: "Complete author argument with exact source, content, parameter and scope conditions."
tags: []
sources: []
created: 2026-10-28T20:23:41Z
updated: 2026-10-28T20:23:41Z
---

# theory/g1_tower/L10751_thue_quadratic_decimation/_proof

***

Let epsilon_k=popcount(k) mod2 and E_k=sum_(j=0..k)epsilon_j. Put r=2/3 and define

    F(Q,Z)=sum_(k>=0) r^E_k Q^binom(k,2) Z^k,
    Theta(Q,Z)=sum_(k>=0) Q^binom(k,2) Z^k,
    D(Q,Z)=sum_(k>=0) (-1)^epsilon_k Q^binom(k,2) Z^k.

Here r=2/3 is fixed and Q,Z are variables. For the source defined in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/source|the literal-prefix construction]], the source sum is c0 F(q,z0)+c1 F(q,z1). The elementary identities

    E_(2m)=m+epsilon_m,  E_(2m+1)=m+1,
    epsilon_(2m)=epsilon_m, epsilon_(2m+1)=1-epsilon_m

give the exact functional system

    Theta(Q,Z)=Theta(Q^4,Q Z^2)+Z Theta(Q^4,Q^3 Z^2),
    D(Q,Z)=D(Q^4,Q Z^2)-Z D(Q^4,Q^3 Z^2),
    F(Q,Z)=((1+r)/2)Theta(Q^4,r Q Z^2)
           +((1-r)/2)D(Q^4,r Q Z^2)
           +r Z Theta(Q^4,r Q^3 Z^2).              (P6)

These follow coefficient by coefficient, using
binom(2m,2)=4binom(m,2)+m and
binom(2m+1,2)=4binom(m,2)+3m. The identities are therefore formal
identities, not inferred from numerical convergence or a conjectural
irrationality theorem.

The first closure test has an exact failure point. Iterating the two
monomial maps (Q,Z)->(Q^4,Q Z^2) and (Q,Z)->(Q^4,Q^3 Z^2) produces
at depth ell exactly the 2^ell distinct points

    (Q^(4^ell),
       Q^[2^(ell-1)(2^ell-1+2j)] Z^(2^ell)),
           0<=j<2^ell.                            (P7)

This follows by binary expansion of the successive choices 1 or 3.
At the stated rational q, these evaluation points are distinct.
Thus simply listing evaluated auxiliary functions does not close
in finitely many states. Equations (P6) themselves do use a finite
number of functions; (P7) rules out only the naive finite evaluated-orbit closure, not a stronger functional identity or a difference-equation argument. No published independence theorem has been applied
without verifying its hypotheses.

The concrete replacement tool would be a relation or height estimate
for the branching functional system (P6), preserving the original
source combination. Its first direct closure test is now run and
fails by (P7). No such additional relation is presently available.
This is a sharper input requirement than invoking automaticity alone.
