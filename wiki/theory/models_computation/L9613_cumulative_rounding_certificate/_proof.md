---
name: theory/models_computation/L9613_cumulative_rounding_certificate/_proof
title: "Proof of L9613"
desc: "finite cumulative rounding and exact joint divisor-height constraints."
tags: []
sources: []
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T04:57:34Z
---

# Proof of L9613

***

Each cumulative exponent is affine in theta. The only changes to its floor and ceiling occur at the indicated integer crossings. In an open cell the choices are constant. At a crossing its exact integer value is available on both neighboring sides; all other coordinates retain their choices. This proves completeness of the finite cell representation. Endpoints give the original rotations. Each coordinate contributes at most |v_i-s_i| crossings, giving the stated upper bound.

Strictly increasing t_i define positive integer gaps and a word of length p with k odd letters. Since 2^(f_i+xi_i)=2^f_i(1+xi_i) for binary xi_i, the numerator formula is linear in these variables. The full fixed point is dS/D. An integral start and end force every intermediate denominator to cancel: a remaining power-of-two denominator cannot disappear under later odd numerator multipliers. With odd d, consecutive integrality forces exactly the prescribed parity. Conversely an ordinary integer cycle has integral fixed point. This is the native denominator argument of L9606.

For the ith odd cut, affine prefix composition yields

    D*2^t_i*z_i=d*[2^p*sum_(j<i)3^(i-1-j)*2^t_j
                         +sum_(j>=i)3^(k+i-1-j)*2^t_j]=d*L_i.

Every coefficient is positive, so positivity is automatic. For d>0 the complete maximum is max_i(3z_i+d)/2. Multiplying its strict cap by the positive D*u_i gives precisely the listed linear inequalities. These are complete phase caps, not just bounds on the odd entries. Ordering and every cap use the same binary vector as the divisor test.

For a hypothetical nonterminal unit cycle each odd label x_i>1. Multiplying
2^a_i*x_(i+1)/x_i=3+1/x_i gives 2^p<4^k, hence p<2k. A displayed terminal word is a rotation of a power of10 and has p=2k. Thus an integral target of unchanged signature cannot be terminal, irrespective of its least period.

The cell range and binary constraints are finite for each source and have no fixed radius or global period bound. Finiteness is not nonemptiness. The two source rotation numerators are divisible by D at unit offset, but that fact has not been shown to force any changed capped choice. A real intermediate-value argument is insufficient: in the retained native example the rounding cube has S_base12613 and weights1296,864,2304,1536,1024, so all its integer numerators equal5 modulo16. The arithmetic mean16611 of the source numerators11641 and21581 lies inside the real interval but equals3 modulo16.
