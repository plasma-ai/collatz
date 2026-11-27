---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/nonlinear_forms
desc: |
  A known affine calibration and three exact nonlinear repairs separate
  loss of precision, unpaid coefficient height and incoming-phase cost.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T16:19:55Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/nonlinear_forms

## Affine calibration

For unit gaps and d_i=d+i, put q=2/3, z=2^(d+2)/3^(d+1).
The complete source sum is

    3^d S_N=F_N(z),
    F_N(z)=sum_(i=0)^(N-1)q^(i(i-1)/2)z^i.

The Gaussian auxiliary defined in
[[theory/g1_tower/L11695_affine_patch_source_cost/_proof|the patch proof]]
has exact residual precision and a fully cleared coefficient pair

    E=m(m+1)/2+mn+(d+2)(m+n+1),
    H=(m(m-1)+n(n+1))/2+(d+1)m,
    A=3^(H+d)Q(z),             B=3^H P(z).

For d>=5, z<1/4, 2/3<Q(z)<4/3 and 2/9<P(z)<2. For example
[n choose j]_q<=binom(n,j) gives
|Q-1|<=(1+q^m z)^n-1<1/3, since m>=n and
n q^n<=8/9; the same estimate against the positive partial sums of
F bounds P. Thus A u_0+B is positive for u_0>0 and smaller than
2*3^(H+d)(u_0+1). Both native endpoint and carry residual are kept
in the exact identity of the patch proof. Dividing by the full odd
content preserves valuation E and improves height. Consequently

    log2(u_0+1)>E-1-(H+d)log2 3.                     (1)

At m=3r,n=2r the quadratic coefficient on the right is
(21-13log2 3)/2>0, since 2^21>3^13. This is a calibration of
known affine-depth irrationality, already recorded in
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432]]
and [[theory/g1_tower/L3482_unsigned_theta_value/_index|L3482]],
not a new exclusion of general H1.

The exact d=16 tests use r=1,2,4,8,16, retaining respectively
6,11,21,41,81 rows. Their (E,H) pairs are
(120,57),(243,127),(552,306),(1422,820),(4170,2472).
Bound (1) is approximately 3.298,15.350,40.642,95.971,225.613.
The full outside-content bit lengths are 1,3,5,14,28. These refunds
are computed, not discarded.

## Nonlinear depths: fixed and adaptive filters

For d_i=d+i+floor(sqrt(i)), exact clocks instead give

    K_i=P_i+2i+floor(sqrt(i)),
    3^d S_N=sum_(i=0)^(N-1) f_i z^i,
    f_i=q^(i(i-1)/2+B_i),
    B_i=sum_(j=0)^i floor(sqrt(j)).

The fixed affine filter meets its first defect at i=1: q replaces 1.
Since q-1=-1/3, the defect has exact valuation d+2. All later defects
and the affine cancellation error have larger valuation. At d=16,
for r=1,2,4,8, the tested source values all have valuation 18;
their retained endpoint terms have valuations 132,275,646,1719.
Thus the endpoint does not cancel the early defect.

An adaptive filter solves the actual coefficient equations

    sum_(j=0)^n q_j f_(k-j)=0,    m<k<=m+n.

For this nonlinear grammar, unique extremal valuations make the
relevant tail minor nonzero, so q_0=1 is valid at every order. The
[[theory/g1_tower/L11704_pade_flag_ternary_content/_index|exact Padé-content theorem]]
also proves integer nonvanishing of its full exact line. This
normalization is not a theorem for arbitrary coefficient sequences: the
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/pade_first_test|earlier homogeneous-kernel test]]
already includes a system where q_0=0 is forced. General constructions
must retain that possibility.

After evaluating Q(z),P(z), clear every reduced denominator of
3^d Q(z) and P(z), including primes other than 2 and 3. Divide the
integer pair by its full gcd. The resulting primitive pair (A,B)
satisfies the complete source identity with both residuals. The exact
3:2 tests give the following diagnostics; the logarithms are displays,
while cancellation, valuations, denominators and gcds are exact.

| r | rows | value precision | primitive coefficient log2 height | margin | outside clearing log2 cost |
| --- | --- | --- | --- | --- | --- |
| 1 | 6 | 129 | 124.363552 | 4.636448 | 2.321928 |
| 2 | 11 | 262 | 254.853068 | 7.146932 | 10.769011 |
| 3 | 16 | 424 | 441.605480 | -17.605480 | 53.289636 |
| 4 | 21 | 604 | 670.824261 | -66.824261 | 112.917447 |

The full contents are one. Finite positive margins do not pay an
arbitrarily large fixed source, and finite negative margins are not an
asymptotic obstruction to every adaptive construction. The missing
input for this grammar's exact-cancellation kernels is a cofinal full
height estimate, including all outside cofactors. Its integer nonroot
guard is supplied by L11704. The
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/modular_forms|coefficientwise modular relaxation]]
changes those equations to sufficient binary precision and retains a
priced rational coefficient module. It is outside this exact-kernel
obstruction, not another normalization of the same projective vector.

## Local affine patches

The depth word is affine between consecutive squares. A local
auxiliary at a=s^2 with length L<=2s must be pulled back as

    A'=3^P_a A_l,
    B'=A_l C_a+2^K_a B_l,
    A'u_0+B'=2^K_a(A_l u_a+B_l).

[[theory/g1_tower/L11695_affine_patch_source_cost/_index|L11695]]
proves gcd(A',B')=1 and the upper margin E-Gamma_a. The local
precision is O(s^3), whereas Gamma_a is
(log2 3-1)s^4/2+O(s^3). Every individual patch form in this family
therefore fails to have an unbounded positive original-source margin.
At s=3,6,9,12, with r=floor(2s/5), the measured full margins are
-91.678214,-685.891773,-2697.459101,-7593.135105, with content one.
This is a proved scoped barrier, not a theorem about combinations of
different patches or every adaptive filter.

## Controls and remaining construction

The affine positive-source exclusion uses positive ternary carries,
evaluated nonzero coefficients and 2^21>3^13. Replacing 3 by 5
reverses that last leading comparison. Negative tolls change the real
source comparison. The native quinary chart still requires
2^d u=1 modulo 3. Actual signed and quinary cycles are preserved by
the evidence.

The four-column source-zero fixture is retained exactly as
Delta(u)=9(u-7)/4096. It vanishes at u=7. No formal determinant or
rank computation is substituted for evaluating the source form.

The [[theory/g1_tower/L11696_modular_source_image/_index|modular construction]]
and common-root division give a nonzero evaluated pair with full
potential gain. Integer nonvanishing requires a further guard; the
[[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|ternary coset]]
has that guard at every order, with its cofinal height still open.
No estimate here supplies those properties for every actual H1 carry
sequence. The full source-escape construction remains open.
