---
name: theory/g0_cycles/nonlinear_supported_generation/L9128_two_prime_run_descent/_proof
desc: "Base conjugacies commute with exponent-one tails; modular closure forces the residual count."
tags: []
sources: []
created: 2026-10-29T06:54:05Z
updated: 2026-10-29T06:54:05Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9128_two_prime_run_descent/_proof

***

Use the word notation and the ordinary payment argument in [[theory/g0_cycles/nonlinear_supported_generation/L9127_residue_selected_binary_suppliers/_proof|L9127's proof]]. Write B_t=2222 1^t. At t=2 the source parameters are (6,10,2855,295), and direct carry calculations give

    C_221122=(29*2855-16*295)/45=1735,
    C_213121=(17*2855-4*295)/21=2255.

Both targets have clock(6,10). These are literal same-clock conjugacies for H5 and H7. Both maps have mu=lambda-1. Since T_1(x)=(3x+1)/2, this identity is exactly H T_1=T_1 H. Appending any number of ones proves the asserted substitutions for every integer t>=2, including odd t.

## Complete peaks and payment

For each base target prefix Q_j, j=0,...,6, the slope of x-Q_j H(x) is nonnegative. Its value at 17 is positive; the least margins are27/20 for H5 and6/7 for H7. Every base target prefix is also greater than 1 at 17. Exact prefix arithmetic checks these seven inequalities in each case. On an appended one-tail, the target state is H(y) at the corresponding actual source state y. Here H(y)<y and H(y)>1 for y>=17. Thus every target phase is positive and strictly below the complete source maximum.

A boundary x=-1 modulo 5 pays the sole factor 5 in H5; x=-1 modulo 7 pays the sole factor 7 in H7. All other denominator primes are2,3. One such boundary suffices: after one common H has produced the whole closed target, its denominator also divides the full odd conductor, coprime to6. L9127's rotated-carry argument gives ordinary odd integrality and exact valuations. The inequalities P4(x)<H(x)<x for x>=17 and the source gcd-of-differences argument give strictly positive dyadic whole-period packet weights. Every target boundary exceeds1, so primitive reduction cannot give the unit cycle. Strict complete-maximum descent contradicts a globally least-maximum nontrivial source.

## Necessary joint count condition

On z=x+1, T_1 multiplies by3/2. Four consecutive twos have

    T_2222(x)=(81x+175)/256,

which is identity modulo 175, because both its carry and conductor are175. Thus on z each B_t acts modulo 175 as multiplication by(3/2)^t. The property that z is a unit at5 or7 propagates between boundaries.

Suppose neither substitution is paid. Modulo25 the source's cyclic closure gives

    z=(3/2)^T z.

Here z is a unit at5, so the multiplier is1 modulo 25. The exact order of3/2 modulo 25 is10. Modulo7 its exact order is6 and z is again a unit. Therefore10|T and6|T, hence30|T. The full source map is identity modulo 175. Any group with a total of30 ones times an integer has the same property; a proper or uniformly bounded such group need not have been supplied.

## Even-run refinement

Let t_i=2k_i, K=sum k_i and N be the block count. On z each block acts as

    z -> (9/4)^k_i ((81/256)z+350/256).

If r=x modulo 5 differs from 4, the preceding modulo 25 closure already gives5|K. Write K=5h. Modulo125,

    81/256=1+25*3, 350/256=25*4,
    (9/4)^5=1+25*4, 9/4=1 modulo 5.

Consequently composition in any order has slope1+25(3N+4h) and translation25*4N: the translations are unchanged by later slope factors modulo 125, and products of two multiples of25 vanish there. Cyclic closure and division by25 give

    (3N+4h)(r+1)+4N=0 modulo 5,
    h(r+1)=N(3r+2) modulo 5.

This deduction requires an actual5-integral closed source. It holds for a normalized native control whose class is prime to5, but that weaker antecedent does not supply ordinary integrality at the final consumer.

## Verification scope

Author-recorded, with no external theorem assumed. The finite evidence checks both base maps, every base prefix, exact modular orders and sample compositions of the displayed modulo 125 algebra. The proof for arbitrary t and block counts is the commutation and modular calculation above. Native examples repaired by H7 remain explicitly native controls. Arbitrary ordinary-source language coverage, a joint selector in the surviving residues and frozen target support remain open.
