---
name: research/spine_potential/paid_excursion/survivor_charges
desc: "Conditional future tails, periodic reserves and signed endpoints locate the remaining source payment."
tags: []
sources: []
created: 2026-10-28T04:56:08Z
updated: 2026-10-28T04:56:08Z
---

# research/spine_potential/paid_excursion/survivor_charges

***

The [[research/spine_potential/paid_excursion/_index|whole-target gap]] is an upper estimate for the original
coefficient maximum. These author arguments distinguish what the full
carry pays from the terminal height it leaves uncontrolled.

## Future tail and its exact relaxed countermodel

[[theory/spine_potential/paid_excursion/L8999_survivor_future_tail_bound/_index|The complete future tail]]
is t_u=lambda_u*sum_(v>=u,even)1/lambda_v. It satisfies
x_u+1=Gamma_infinity*lambda_u-t_u, with odd update 3t_u/2 and
even update (t_u-1)/2. At future coefficient ladder minima,
t_u<=4K*x_u^(39/40) eventually, conditional on L6000/L6001.
This is a small relative error, not a bound on lambda.

If literal parity is discarded, a fixed positive initial 27 admits the
branch-prescribed word (110)^infinity. With q=9/8 it has

    lambda_(3k)=q^k, lambda_(3k+1)=(3/2)q^k,
    lambda_(3k+2)=(9/4)q^k,
    Gamma_infinity=32, (t_(3k),t_(3k+1),t_(3k+2))=(4,6,9).

Its states are 32q^k-5, 48q^k-7, 72q^k-10. They are positive and
distinct. The first six are 27,41,62,31,47,71; at time 5 the prescribed
even branch is wrong at 71, and the next value is 71/2. Thereafter the
reduced denominator doubles every step, proving distinctness from all
earlier values. This is an exact rational countermodel to dropping the
native parity guard, not an ordinary integer orbit.

Even its unweighted census has the same coarse power envelope: for X>=27,
N(X)<=3+3 log(X/27)/log(9/8)<=8X^(39/40); below 27 it is zero.
For the second comparison use log(9/8)>=1/9,
log z<=(z^(39/40)-1)/(39/40), and 27^39>5^40. Thus tail smallness,
positive carry, distinctness and this counting envelope do not replace
integer parity. The negative native cycle -5,-7,-10 instead has
Gamma_infinity=0 and repeated states, outside the positive survivor domain.

## Periodic reserves fail to cover all growth

For an expanding word W of length ell, D=P_W-2^ell>0, literal W^r
at positive m implies 2^(r ell) divides Dm+B_W. Positivity gives
2^(r ell)<=Dm+B_W. The
[[theory/spine_potential/paid_excursion/L8997_original_source_repetition_toll/_index|prefix-inclusive form]]
retains a preceding original carry rather than resetting the source.

The proposed reserve price

    K4(m)=max(1, max_(|W|=4,P_W>16)
        (P_W/16)^floor(v2((P_W-16)m+B_W)/4))

does not upper-bound lambda_u/(u+1). On the fixed source 27,
K4=27/16 but lambda_44/45=205891132094649/87960930222080 is larger.
It also fails for source 63728127 at all three retained horizons:
K4=6561/256 and the optimum is 5559060566555523/45079976738816.
The other six finite examples pass. A word switch can create a new
reserve whose payment is absent from this original price.

On source 27 through horizon 55, the only aligned expanding repetition
has prefix length 12, period length 4 and two copies, ending at 20.
The clock-paid score nevertheless rises from time 20 to the optimum 44
by 301327047/83886080. Covering every rise by such repetitions is false.
The [[research/spine_potential/paid_excursion/repetition_limits|all-offset avoidance construction]] separately
tests a general phase-shift repair.

## Signed correction and the unbounded bank

[[theory/spine_potential/paid_excursion/L9000_signed_four_block_endpoint_identity/_index|The exact centre-switch identity]]
uses c_j=-B_j/(P_j-16), with |c_j|<4. Its switch series is absolutely
summable on a distinct positive survivor, conditional on L6000. After
paying the clock it still contains

    log((x_(4N)-c_(N-1))/(4N+1)).

Omitting this term is not a valid upper estimate. Summability controls
only the switches. The general source-specific bound on this terminal
remains unknown.

Enlarging the periodic bank to all words merely recovers Pi. For every
word W with all coefficient prefixes live, set
r_max=floor(v2((P_W-2^ell)m+B_W)/ell). Divisibility is equivalent to
admission of W^r for r<=r_max: the affine endpoint integer congruence
selects the unique parity cylinder modulo 2^(r ell). Every such endpoint
is an actual live state of the same source. Conversely each actual live
aligned prefix is itself such a W with r_max>=1. Thus, with 4 dividing
ell and r ell<=H, the maximum of log((P_W/2^ell)^r/(r ell+1)),
including zero, is exactly Pi_m(H). This is an identity, not a new upper
certificate. It does not rule out a different nonlocal arithmetic charge.
