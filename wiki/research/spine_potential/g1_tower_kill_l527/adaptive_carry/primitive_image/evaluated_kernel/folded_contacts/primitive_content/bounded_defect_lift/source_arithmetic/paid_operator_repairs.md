---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/paid_operator_repairs
desc: Digit separation, affine deflation and two finite-tail normalizations retain their full prices and exact unresolved scope.
tags: []
sources: []
created: 2026-10-29T03:14:08Z
updated: 2026-10-29T03:14:08Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/paid_operator_repairs

***

These repairs target cofinal primitive height in the [whole-source sketch](_index.md).
They use the complete source and notation of
[[theory/g1_tower/L3981_two_prime_complete_price/_index|the two-prime price theorem]].
Its evidence rebuilds every parameter in the tables below, including all
coefficients, primitive gcds, exact source valuations and integer-root guards.
The negative tests decide these finite choices only.

## Digit-tree first test and degree-one repair

The exact digit identity retains every branch:

    S(Q,W)=sum_(v<b) tau_v Q^binom(v,2)W^v
      S(Q^(b^2),Q^(binom(b,2)+bv)W^b), b=2^J.

[[theory/g1_tower/L3972_signed_branch_function_zero/_index|The signed-branch descent constraint]] still applies. Branch auxiliaries do not
become polynomials in their one specified sum without invariance along
its kernel or an additional actual special-value relation.

Tested fully descended matrices at k=a+b i+j, with entry
q^(-4 binom(k,2)) r^(-gamma epsilon_k) A_k(X). All earlier heads remain.
J=2,3 and N=4,8 were all tested at gamma=0,1. For a=0,N<=b the
leading TM matrix has rank two, since epsilon_(bi+j)=epsilon_i XOR
epsilon_j. The rank improvement is exact.

| b | N | gamma | H | log2 primitive norm | gain |
|---|---|---|---|---|---|
| 4 | 4 | 0 | 9160 | 10375.737 | -1215.737 |
| 4 | 4 | 1 | 9358 | 10584.525 | -1226.525 |
| 8 | 4 | 0 | 26488 | 31487.438 | -4999.438 |
| 8 | 4 | 1 | 26806 | 31835.702 | -5029.702 |
| 4 | 8 | 0 | 80274 | 94422.197 | -14148.197 |
| 4 | 8 | 1 | 81795 | 96275.316 | -14480.316 |
| 8 | 8 | 0 | 246373 | 296980.348 | -50607.348 |
| 8 | 8 | 1 | 248061 | 299630.761 | -51569.761 |

For b=4,N=8, carries increase the leading rank to three. At a=b=4,
N=4 the two gains are -2316.773 and -2306.816. Odd content is paid:
the b=N=8,gamma=0 polynomial retains 896.665 bits of it.

The larger span has an exact baseline cost. At gamma=0 put
S_b=sum_i binom(a+(b+1)i,2), mu=a+(b+1)(N-1)/2. The critical
two-face is 40S_b+87Nmu+11N and the three baseline is -53Nmu.
The Gaussian leading coefficient yields the baseline

    (40-32l)S_b+(87-53l)Nmu+(11-3l)N,

plus the two cancellation dividends, odd content and the exact
Vandermonde correction at ratio lambda^b. For fixed small a this
baseline is of order -b^2 N^3. Rank two does not itself pay the bill.
No universal upper bound on the dividends is inferred.

**Repair tested:** lambda=1,gamma=0 makes the slope matrix rank one,
so its determinant is affine. At (b,N)=(4,4),(8,4),(4,8),(8,8) the
gains are -2578.255,-6766.419,-20268.163,-48123.166. The last example
retains 1342.272 bits of odd gcd. The contiguous comparison loses by
480.224 and 4226.277 bits at N=4,8. Every finite form has positive
coefficients and nonzero value.

**Post-mortem:** digital separation and degree-one deflation both work
algebraically; neither tested version removes the full original-span
price. This does not close every digit operator or bound all content.

## Universal finite-tail normalization, then a denominator repair

For complete heads on any tape, let Delta_(k,J)=alpha_(k+J)-alpha_k.
There is an exact same-source identity

    A_k(xi)/Delta_(k,J)=-1+A_(k+J)(xi)/Delta_(k,J).

This supplies a rank-one common term without TM structure. It was an
attempt at the arbitrary-word link; its missing input is affordable
primitive coefficients. Fully primitive Hankel determinants at a=1 give:

| N | J | H | norm bits | gain |
|---|---|---|---|---|
| 4 | 1 | 3418 | 5475.273 | -2057.273 |
| 4 | 2 | 4157 | 9528.822 | -5371.822 |
| 4 | 4 | 6000 | 19453.654 | -13453.654 |
| 8 | 1 | 20542 | 39999.611 | -19457.611 |
| 8 | 2 | 23394 | 70168.086 | -46774.086 |
| 8 | 4 | 29931 | 139182.756 | -109251.756 |
| 8 | 8 | 46365 | 311290.365 | -264925.365 |

The reciprocals introduce denominators from separate finite-tail
numerators, which full primitive division does not remove.

**Repair tested:** normalize the actual tail by its first c0 mode,
write its mode (j,s) at formal degree 2j+s, and invert this formal
series to degree L before evaluating at one. Its coefficient is

    r^(E_(2k+j)-k-epsilon_k) q^binom(j,2) z_s^j
      (c_s/c0)(z_s/z0)^(2k) q^(2kj).

The constant is one. This cancels the first L formal degrees exactly,
uses the actual TM bits, and introduces only 2,3,17 in the weights'
denominators. It repairs the specific odd-denominator defect.
For N=8,L=0,2,4,8,16, the gains are
-1968.117,-3263.927,-4252.762,-6512.757,-12246.822.
L=0 agrees with the primitive gamma=1 critical polynomial. At L=16,
H=28634 but the norm has 40880.822 bits. The N=4 tests at L=0,1,2,4
also lose. All coefficients are positive.

**Post-mortem:** the repair removes the newly introduced denominator
problem but still loses at full height. Neither finite failure is an
all-order upper bound. No arbitrary-H1 price theorem follows.

The separate [[theory/g1_tower/L3982_affine_mode_image/_index|affine mode image]]
has positive finite improvements after integer combinations, with its
cofinal actual-nonzero supplier equivalent to specialized irrationality.
The [[theory/g1_tower/L3983_cofinal_critical_faces/_index|paired critical faces]]
instead isolate the complete coefficient gcd on an infinite selection.
Neither result acquires this grammar from H1, including shallow bursts.

The individual mode-annihilating affine forms at a=1 and
N=2,4,6,8,12,16 have gains +23.150,-39.166,-298.030,-753.401,
-2763.250,-6657.589. Replacing each retained mode by a whole
summand gives -4.376,-194.775,-768.828,-1886.768,-6591.990,
-15824.722. These finite comparisons are rebuilt by the affine-image
evidence. The complete term columns cancel their matching initial
tail summands; their first remaining term has the unique strict
binary assignment. This explains the finite exact valuation check,
without a bound on all primitive combinations of these forms.
