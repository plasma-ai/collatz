---
name: theory/models_computation/ordered_phase_cover/L11028_native_support_spacing/_proof
desc: Pure-prime separation, exact support denominators and the unresolved span loss.
tags: []
sources: []
created: 2026-10-29T13:17:22Z
updated: 2026-10-29T13:17:22Z
---

# theory/models_computation/ordered_phase_cover/L11028_native_support_spacing/_proof

***

Let Q2=2^M, Q3=3^n and Q=Q2 Q3. Congruences of rationals below
mean inversion of their denominators in the indicated residue ring.

## One bit at each end

Let u=2^p/3^i and v=3^q/2^s, where 0<=p<M, 0<=q<n and i,s>0.
Suppose a nonzero integer Delta is congruent to +/-u modulo Q2
and +/-v modulo Q3, independently signed. Its exact valuations
are v_2(Delta)=p and v_3(Delta)=q, hence g=2^p 3^q divides Delta.
Write d=|Delta|, so g<=d.

The cleared differences 3^i Delta minus its signed numerator 2^p,
and 2^s Delta minus its signed numerator 3^q, are nonzero integers:
the denominators i,s are positive and cannot cancel their numerators.
They are multiples of Q2 and Q3 respectively. Thus

    Q2<=3^i d+2^p=2^p(d/u+1),
    Q3<=2^s d+3^q=3^q(d/v+1),
    Q<=d(d/u+1)(d/v+1)<=(1/u+1)(1/v+1)d^3.

The final inequality uses the integer bound d>=1. Pure-prime
denominators are essential; matching only valuations and real sizes
does not give these cleared nonzero differences.

## Arbitrary differing supports

Suppose Delta=U modulo Q2 and Delta=V modulo Q3, where

    U=sum_j epsilon_j 2^(p_j)/3^(i_j),
    V=sum_k eta_k 3^(q_k)/2^(s_k).

Each support is nonempty, signs are +/-1, all p_j lie in [0,M),
all q_k in [0,n), and i_j,s_k are positive. In each support both
listed exponent sequences increase strictly with the native position.
These are the coefficient properties supplied by the native cubes
in [[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]].

Define p0=min p_j, q0=min q_k, I=3^(max i_j), T=2^(max s_k),
g=2^p0 3^q0, and let R_U,R_V be the sums of absolute values of
the individual terms. After clearing U by I, only its final term is
not divisible by 3. Hence its exact reduced denominator is I.
Similarly V has exact reduced denominator T. Neither is an integer.
The unique lowest opposite-prime term gives v_2(U)=p0 and v_3(V)=q0;
the congruences therefore imply g|Delta.

The nonzero integers I(Delta-U) and T(Delta-V) are divisible by
Q2 and Q3. Since g<=d=|Delta|,

    Q<=IT(d+R_U)(d+R_V)
      <=(IT/g)d(d+R_U)(d+R_V).

For two distinct integer candidates in a window of width less than
min(Q2,Q3), neither residue can coincide. Both supports are nonempty,
so this applies. If bits of valuation at least M occur at the forward
end they are first omitted as zero increments, exactly as in the cube.

The factor H=IT/g records the exponent span, and no uniform bound on
it is asserted. Actual native translated-window pairs already have
large H; the [[research/models_computation/ordered_phase_cover/joint_majorants|retained examples]]
show why the one-bit inequality is not an all-cluster count proof.

These are elementary arithmetic inequalities, with author standing.
They do not use positivity to exclude any control. Their application
to positive 3x+1 uses the native coefficients and original ordinary
integer join of L11020. No smaller ordinary cycle, uniform count,
or exclusion of a positive native control follows here.
