---
name: theory/g0_cycles/L11684_balanced_unit_phase_boundary/_proof
desc: "Simultaneous balanced unit divisions have a fully priced phase expression and fix the ordinary admission boundary."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11684_balanced_unit_phase_boundary/_proof

***

The interval [-D,D) contains exactly D odd integers. Since D is odd,
they represent all residue classes modulo D exactly once. L is a unit
modulo D, so the specified Q exists uniquely. It is odd and nonzero,
and the congruence defines integral k. Substituting
D=2^a_i C_(i+1)-3C_i proves the phase identity. Multiplication by a
unit preserves gcd with D, while

    |k|=|C_i/D-LQ/D| <= C_i/D+L.

The only odd representative of the zero residue is -D. Thus Q=-D
if and only if D|C_i; otherwise |Q|<D. Unit clearing preserves the
full divisor. Although LQ can be even, Q is explicitly odd, so there is
no numerical nonvanishing gap. L11683's consumer applies after these
unit divisions.

At a minimum r>1, recurrence and minimality give

    2^a_i=(3r+1)/r_(i+1) <= 3+1/r <4,

hence a_i=1. Multiplying the phase recurrences around the cycle gives

    Lambda=sum_i log(1+1/(3r_i)) <= K/(3r).

Therefore

    |1+3k|+2|k| <= 1+5|k| <= 1+5K/(3Lambda)+5L.

Every chosen unit depth is paid through L. This uses no external
logarithmic lower bound.

For odd Q in [-D,D), define

    B2(Q)=(Q-D)/2 if this quotient is odd, else (Q+D)/2,
    B3(Q)=(Q-2eD)/3,

where e is the unique member of {-1,0,1} giving an integral quotient.
Both outputs are odd and lie in [-D,D). They represent multiplication
by 2^(-1), respectively 3^(-1), modulo D. Uniqueness gives B2B3=B3B2.
Both maps fix -D. Thus arbitrary interleaving and depth preserve the
ordinary boundary: for an ordinary phase x_i, k=x_i+L, Q=-D, and the
unit-cleared core is exactly D. The weak bound cannot be made strict
by these centered operations alone.

The [[research/g0_cycles/nonaffine_words/phase_certificates/boundary|forcing-lift analysis]] shows precisely what is forgotten by the residue recurrence and
why restoring its positive integral lift remains the original problem.
This is not an impossibility theorem for all source-dependent arguments.
