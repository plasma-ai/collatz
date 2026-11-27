---
name: theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts/_proof
desc: "First relative coefficient dips give disjoint positive Gamma charges, and cutting at exactly those dips gives a complete cover."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts/_proof

***

For the shortcut map T(x)=(3x+1)/2 at odd inputs and x/2 at even
inputs, positive affine carry gives x_j/lambda_j>=m. The shifted
normalized state has the exact updates

    Gamma_(j+1)=Gamma_j                 at an odd input,
    Gamma_(j+1)=Gamma_j+1/lambda_j      at an even input.

For a bad selected link i_k to i_(k+1), let v_k be its first time
with lambda_(v_k)<lambda_(i_k). It is an even step and

    lambda_(i_k)<=lambda_(v_k-1)<2lambda_(i_k),
    Gamma_(v_k)-Gamma_(v_k-1)=1/lambda_(v_k-1)
                            >1/(2lambda_(i_k)).

The equality at the lower endpoint is allowed: the first step of the
selected interval may be even. The marker steps for different selected
intervals are distinct. Summing them, and using that all other Gamma
increments are nonnegative, proves for B>0

    sum_(bad k) 1/lambda_(i_k)
        <2(Gamma_(i_s)-Gamma_(i_0)).

The original carry gives m/x_(i_k)<=1/lambda_(i_k). If every selected
state is below X, each m/x_(i_k)>m/X, proving the asserted bound for B.
No original evaluation or boundary increment is discarded.

## Complete live-chain cover

For distinct times, coefficients cannot be equal: equality would give
3^a=2^b with b>0. Thus a link which is not bad has every intervening
coefficient strictly above its starting coefficient, exactly the
definition of a live subpath. Cut the selected list at each bad link.
It splits into B+1 nonempty contiguous chains, retaining every visit.
Liveness is transitive along a chain: a later interval stays above its
own starting coefficient, which is already above the earlier start.
Consequently every earlier-to-later selected subpath in a chain is live.
At least one chain has ceil((s+1)/(B+1)) visits. This need not be an
optimal chain cover. If B=0 the weighted sums are zero and there is a
single chain; the Gamma difference may also be zero.

## The finite distinct-prefix corollary

Assume that the original live prefix has no repeated state. Its states
are at least m. The finite reciprocal estimate of L6000, applied to
this same prefix, yields x_j/lambda_j<=B_m with the stated constants.
Since lambda_j>=1 and Gamma is nondecreasing from Gamma_0=m+1,

    Gamma_(i_s)<=B_m+1,      Gamma_(i_0)>=m+1.

Substitution proves B<2X(B_m-m)/m when B>0. No cycle-free theorem for
all Collatz orbits is assumed: distinctness is a hypothesis of this
corollary, not of the weighted marker inequality.

## Controls and limits

Original11 follows11,17,26,13,20. Select times1 and4, with states17
and20. The first relative dip is at time3. Its Gamma increment is4/9;
the weighted left side is2/3 and twice the boundary increment is8/9.
The cover has two singleton chains. The fact that20>17 does not make
the intervening word101 live.

For the positive native3x-1 control the reflected shift is x-1, and
its even increment is -1/lambda. On5,7,10,5 it is -4/9. Discarding
this sign would incorrectly transport the positive argument. For
native five the shift is x+1/3 and the even increment is1/(3lambda),
but the primitive coefficient ceiling is5/2, not3/2. No source-price
consumer with q=8/5 follows in that system.

The bound weights a failed link by the reciprocal of its coefficient.
A large coefficient makes the marker cheap. At a fixed original the
height bound is only linear in X; it gives no sublinear loss estimate
on a sparse selected set, no upper bound for the maximal coefficient,
and no exponential ancestry supplier. These stronger inputs remain
open in the linked research argument.
