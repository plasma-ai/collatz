---
name: research/moving_height_block_potential/source_carry_phase/carry_moments
desc: |
  A count-normalized moment and original-source carry potential pay the first boundary; native exchange allocation isolates the open uniform residual estimate.
tags: []
sources: []
created: 2026-10-29T08:55:00Z
updated: 2026-10-29T13:30:47Z
---

# research/moving_height_block_potential/source_carry_phase/carry_moments

***

The [[research/moving_height_block_potential/source_carry_phase/source_norms|native maximum-charge failure]]
leaves a tested repair: bound a moment close to the first moment, paying
the original source count explicitly. This page gives a conditional
all-height normalization theorem, an explicit full-carry potential, and
its unconditional first-boundary norm. The second native transport is
an open signed aggregate inequality. None of these implications proves
HIGH, OH, later block payment, TAIL, D16 or convergence.

Use exactly A_h, F, Qhat, Lhat and D_h from the source-norm page, with
both k=t and k=t-1 retained. All second words start from the actual first
endpoint of the same original x. The auxiliary clock is the homogeneous
first endpoint height H, not a newly sampled height.

## Conditional moment input

[[theory/models_computation/moving_height_blocks/L12337_moment_high_reduction/_index|L12337 proves the count-normalized moment implication]].
Put p=33/32,s=33/64,q=3^s,v=2^s and

    lambda_p=(1+q)/(2v), a_p=q/(2v-1),
    b_p=2q^2/[v(1+q)], c_p=1/[2(1-2^(-1-s))], eta=4999/5000.

Its explicit native signed input P_p<=W_0 lambda_p^(2h)/2 would imply
MG_p:sum_Ah F^p<=(13/5)W_0 lambda_p^(2h), and MG_p would imply HIGH
for h>=4200. The exact count bound, Holder normalization, terminal
identity and signed telescoping are in the proof. Both native hypotheses
and the finite range71<=h<4200 remain open. No ordering with the
original OH is asserted.

The
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/_index|terminal cancellation reduction]]
also permits the weaker signed hypotheses sum_Ah(M_H-M_0)<=L_p
or sum_Ah(Y_H-Y_0)<=L_Y. Each implies its existing terminal consumer
without paying positive reveal increments separately. These terminal
inputs and their uniform center bounds remain open; the same height
thresholds and later-block gaps persist.

## The full-carry initial norm is paid

[[theory/models_computation/moving_height_blocks/L12338_first_boundary_carry_norm/_index|L12338 proves the uniform first-boundary carry norm]].
Retain the original identity 2^A n=3^T x+C and put

    R=C/3^T, Z=2^A/3^T, alpha=1/32,
    V(R,Z)=R^alpha+6000 Z^alpha,
    M_(p,r)=a_p lambda_p^(H-r)[3^(t+w_r)/2^(A+r)]^s.

The current endpoint is (x+R)/Z. Exact zero and one bit transfers are
(R,2Z) and (R+Z/3,2Z/3). The complete weighted first-word population
has an exact tilted law under which V contracts. Carrying that norm
through the actual first block and forced second odd bit gives

    J_0=sum_(x in A_h) M_(p,0)(x)V(R_*,Z_*)
       <18002 W_0 lambda_p^(2h), every h>=1.

The proof keeps both first-word families and uses the exact core power
guards to show R_*<R_h+1 and Z_*<1. It pays only the initial norm;
the reference tilt is not a new law after the source is fixed.

## The remaining transport and its failed local substitute

Let (R_r,Z_r) retain the full original carry after A+1+r shortcut bits
and set Y_r=M_(p,r)V(R_r,Z_r), frozen at r=H. Sum its actual increments
over the whole A_h at each depth, obtaining U^Y_r, and put
P_Y=sum_r max(0,U^Y_r). The first odd bit contributes 1/3 to R and R
never decreases. Therefore V>=3^(-alpha), and

    sum F^p<=3^alpha c_p^-1[J_0+P_Y].              (CT)

An explicit sufficient carried input is

    P_Y<=18002 W_0 lambda_p^(2h).                 [OPEN]

Together with (CN) it gives sum F^p<50000 W_0 lambda_p^(2h), and the
same count normalization yields HIGH for h>=55000. The exact checks are

    3^alpha c_p^-1*36004<50000,
    12*50000^32<40000^33,
    40000 eta^55000<6/5.

This is a more expensive sufficient input than (MP); no claim is made
that it is easier, weaker than the original OH, or an improvement of
HIGH. The range 71<=h<55000 is unpaid by this implication.

Automatic native contraction is false. At height 4 the whole core is
A_4={27}, and its first actual increment satisfies
(Y_1-Y_0)/Y_0>0.2598360762887824>1/4. Moreover P_Y/J_0>1.17683119.
Thus the all-height stronger assertion P_Y<=J_0 also fails.
On the retained conditional four-source cells

    h=75: x=3558041424740990114919+2^73 q, q=4,5,6,7,
    h=90: x=8261535110399321114279479+2^88 q, q=4,5,6,7,

the ratios exceed 8.91650 and 34.84127, respectively. These are cell
tests, not whole-height counterexamples to the global allowance.
Complete h=8 and h=12 tests instead give ratios below 0.157532 and
0.130207. The global native debt remains unknown.

## Controls, verification and next construction

The unsigned carry recurrence and first-word inequality transport to
3x-1; they exclude none of its cycles. In particular the native guarded
populations can differ: at h=4 the plus-map core is {27}, whereas the
minus-map core is {23,25}. Low control cycles do not refute a statement
only above height 71, but the minus map fails the consumer's finite
convergence base. For 5x+1 the analogous lambda_p exceeds 1, so the
decreasing initial source factor used here is absent.

The [[research/moving_height_block_potential/source_carry_phase/evidence/_index|exact evidence]]
checks the constants, complete small native cores, the two conditional
cells, and unchanged-source affine identities at every tested reveal.
It also checks the terminal moment identity at rational p=2 on all
seven retained originals, including the fourteen-boundary witness and
2^3000-1, and on native 3x-1 sources 5,17 and 5x+1 sources 13,17,27.
The general identity (T) has the algebraic proof above. These are author
checks, not independent review or proof of a uniform signed estimate.

The next missing input is precisely a bound on P_p or P_Y over the
unchanged A_h using the exact carry language and original guards.
The [[research/moving_height_block_potential/source_carry_phase/native_transport/_index|native exchange construction]]
joins actual originals whose first parity words exchange a one and zero.
For demands D_u and supplies S_v it uses each full native supplier load
L_v=sum_(u~v)D_u. Its simultaneous feasible flow bounds the positive
whole-core debt by sum_u D_u(1-sum_(v~u)S_v/L_v)_+ at each reveal.
The uniform sum of these residuals below the respective P_p or P_Y
allowance remains open. Both first families, original guards and full
carries persist.

Exact finite whole-core payments, shared-capacity cuts and a sparse
infinite paired family establish the construction's stated local scope.
Pointwise zero deficit fails even at heights 75 and 90 when every
supplier's competitors are retained. The signed edge-energy alternative
also has passing finite tests; its specified unsigned simplification
fails. The remaining gap is a native weighted bound on deficient
neighborhoods. Later-block estimates, the finite high-height ranges,
and pointwise TAIL remain independent obligations in the end-to-end sketch.
