---
name: research/moving_height_block_potential/ternary_credit
desc: |
  A proper ternary-credit potential, an all-height local cover and exact reset obstructions, with the residual actual-boundary selector open.
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T23:10:58Z
---

# research/moving_height_block_potential/ternary_credit

***

The target is convergence of every positive integer. This sketch uses
the proper price Phi(n)=n^2/3^v3(n+1), retaining one original positive
integer and its exact moving-height blocks. It is separate from
[[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16]]
and from the ordinary-price inverse selector p<x. All closed claims
below are author-recorded, tier 0. The universal selectors remain open.

## Complete argument and exact gap

1. [[theory/models_computation/moving_height_blocks/L9771_ternary_credit_transfer/_index|L9771 proves properness]]:
   Phi(n)>n-1. Every nonempty set of positive odd integers has a
   least Phi value. In particular a hypothetical nonconvergent set
   has a least-Phi member x.
2. Keep 2^A n=3^T x+C at every actual odd point. The shifted carry
   D=C+2^A-3^T satisfies D_next=3D+2^A(2^a-2)>=0 and
   2^A(n+1)=3^T(x+1)+D. The exact ternary valuation of this last
   sum, including ties of its two summands, determines the credit.
   No representative carry or reset of x is allowed.
3. Let V_D(y) be the minimum Phi price of positive odd sources
   reaching y in at most D native odd edges. L9771 proves both
   attainment and transport V_(D+t)(z)<=V_D(y) along an actual
   t-edge path y to z. Once an actual prefix has smaller Phi than
   the original, it remains a payer at every later boundary.
4. [[theory/models_computation/moving_height_blocks/L9772_residual_credit_cover/_index|L9772 supplies an all-height local cover]].
   Every odd x>1 outside

   \[
   F=\{x:x\equiv17\pmod{36}\}\cup
     \{x:x\equiv185\text{ or }569\pmod{576}\}
   \]

   has a smaller-Phi native prefix within its first three edges and
   at or before its actual first block boundary.
5. **[GAP: residual Phi selection].** Fix
   q(x)=2*v3(x)+4 once at the original. The sufficient assertion
   VP32-F is that for every x in F, some j<=32 satisfies

   \[
   V_{T_j+q(x)}(B^j(x))<\Phi(x).
   \]

   Neither this assertion, its horizon-16 version, nor a universal
   eventual version is proved here. The stronger endpoint-only
   assertions on E={x=5 modulo 12}, with Phi(B^j(x))<Phi(x)
   through 16 or 32, are also open.
6. **Held conditionally.** VP32-F, together with the local cover,
   contradicts the least-Phi choice of any nonconvergent x: its
   smaller-Phi incoming source meets a nonconvergent boundary and
   is therefore nonconvergent. This proves convergence conditionally
   on link 5. No finite convergence premise is needed for the all-x
   form of the selector.

The necessity of a prescribed horizon for convergence is unknown;
no strictly weaker keystone claim is made. An ordinary-price payment
and a Phi payment cannot be mixed in this induction without another
argument. In particular, ordinary-size inverse pruning is not valid
for V merely because it is valid for the size envelope. Properness
gives the legitimate bound p<Phi(x)+1 for a strict Phi payer.

## Paid cells, reset debt and repairs

On valuation-one edges the credit increases by one and Phi decreases.
On an even valuation the credit resets to zero. For an odd valuation
at least three, L9771's piecewise rule keeps the exact tied unit sum.
The example 13 to 5 has equal summand valuations but no extra ternary
cancellation. Thus a lower bound obtained by assuming such cancellation
would be false.

The [[theory/models_computation/moving_height_blocks/L9773_credit_block_families/_index|two parameter cells]]
provide genuine all-height construction tests. For odd h>=5,
x=(2^(h+2)-5)/3 has first word (2,1,...,1), with h-1 ones,
and endpoint 2*3^(h-1)-1. Its Phi ratio is less than 243/256,
although its endpoint/source size ratio is unbounded. This does not
extend ordinary-price coverage: its first successor was already smaller.

For odd k>=5, x=6*8^k-7 instead has first word (2,1)^k,1,1,1.
Every prefix in that block is unpaid in Phi, and the endpoint Phi
ratio tends to infinity. The family belongs to E. Other incoming
branches are not excluded. At the member 196601, a prefix in block
two pays, while the first endpoint payment is at block three.
The Mersenne family 2^(2k)-1 for odd k>=3 separately shows that
a long decreasing Phi prefix can end in an unpaid boundary. Common-tail
transport repairs that loss by preserving the prefix as an incoming
witness; it does not repair the fully unpaid first block above.

The [[theory/models_computation/moving_height_blocks/L9774_credit_selector_limits/_index|closed-set hard instance 161]]
has no smaller-Phi incoming source at any depth at its first five
boundaries. Its strict Phi sublevel contains exactly thirteen sources
and is forward-closed. Boundary six, equal to 5, pays. Thus an
arbitrary reserve cannot give a universal horizon at most five.
The same claim proves that Phi payment does not imply ordinary-price
payment: B(27)=71 has smaller Phi, but a forward-closed set contains
every odd source below 27 and excludes 71 at all depths.

A tested local charge prices the entire native expanding (2,1) run
in advance at r=1, leaving Phi unchanged elsewhere. It is proper,
but loses the earlier easy-region inequality: for every odd k>=1,
the credit-zero source 4*8^k-5 maps to 6*8^k-7 and increases this
charged potential by an unbounded factor. At k=1 the factor is
2209/2187. Charging only the reset region cannot be a uniform repair.

The next construction must carry the charge across its incoming phases,
retaining (x,C,A,T,D,r) and each actual height, while V transport
preserves payments already earned. This is a precise remaining input:
an original-threshold estimate on successive reset phases in F. A
piecewise charge that also accounts for the incoming credit-zero phases
is not ruled out by the tested local-charge counterexample. No such
universal inequality has been established or inferred from the panels.

The ordinary-price branch p_s=2^s(z+1)/3^s-1 remains usable only
under its exact native guard, with s<=v3(z+1) and s<=T_j+q(x).
Its price is below the unchanged x precisely when

\[
(2^s3^T-2^A3^s)(x+1)+2^sD_T<0.
\]

This keeps the original ratio and carry together, but does not cover
all remaining sources or permit pruning other partial inverse runs.

## Finite tests, controls and scope

The [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point]]
with `--credit-only` reconstructs the exact transfers, two forward
closures, parameter tests, all seven retained originals and the native
control cycles. On all odd 3<=x<2^16, the first endpoint Phi
payments at boundaries 1 through 7 have counts
28628,3088,726,223,62,31,9. The first prefix payments carried to
boundaries 1 through 6 have counts 32601,127,25,8,4,2.
These are finite censuses, not evidence of a universal six- or
seven-boundary theorem.

All seven retained originals have v3(x+1)=0 and pay Phi on their
first odd edge. Their first endpoint Phi payments are
7,8,12,3,3,4,13. Their ordinary first boundary descents remain
7,8,12,3,3,4,14. The 14-boundary witness's early ordinary edge
and the 788-bit cost through sixteen blocks for 2081751768559
remain unchanged facts about those actual sources.

The native 3x-1 cycle sources 5,17 and 5x+1 sources 13,17
remain unpaid under the prefix test through 32 blocks. The 5x+1
source 27 pays via 17, but that smaller-Phi member of its nontrivial
cycle remains unpaid. This is consistent with a least-price argument
failing on that map. The shifted-carry increment at a=1 is zero
only for 3x+1 among these three maps; both controls have a negative
increment. No control is declared convergent.

## Periodic words do not have one credit behavior

The [[theory/models_computation/moving_height_blocks/L9781_periodic_ternary_credit/_index|exact repeated-word formula]]
distinguishes D=C+2^A-3^t=0, which holds precisely for an all-one
word, from D>0. In the first case k native repetitions give endpoint
credit kt+v3(x+1). In the second case, when that source valuation
exceeds v3(D), the endpoint credit equals v3(D). The guard is strict;
it makes the least-valuation summand unique.

Thus no general bounded-credit claim covers all expanding words.
The native family x=2^m-1 realizes m-1 initial ones with credit
increasing from zero to m-1, and each of those edges strictly decreases
Phi. Positive-D periods have the other behavior, but neither result
excludes payment in an incoming phase or resolves VP32-F. The
shared `--weighted-only` evidence reconstructs both cases exactly.
