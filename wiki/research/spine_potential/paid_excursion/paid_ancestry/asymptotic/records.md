---
name: research/spine_potential/paid_excursion/paid_ancestry/asymptotic/records
desc: "The pointwise record threshold, complete shifted valuations, and the exact overlap charge that still lacks an arithmetic lower bound."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/paid_excursion/paid_ancestry/asymptotic/records

***

These are author calculations for the
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/_index|unchanged-source upper-price sketch]].
They supply no upper price or proof of L529. All paths below use the
shortcut-three map on one positive ordinary original m unless a
finite relaxed control is expressly identified.

## Pointwise record complementarity

Write x_u=T^u(m), lambda_u=3^o_u/2^u, and let sigma be the first
coefficient below one. Define Pi_m(H) as the maximum of
log(lambda_u/(u+1)) over0<=u<=H,4|u,u<sigma. Suppose sigma is infinite.
A repeated state would give a positive affine cycle with coefficient
rho<1, whose repeated laps eventually force lambda below one. Thus
the states are distinct and at least m. The
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|finite reciprocal and visit bounds of L6000]]
give, for every prefix of this same original,

    K=8/(1-2^(-1/40)),     B_m=m exp((K/3)m^(-1/40)),
    x_u/lambda_u<=B_m.

Distinct positive integers eventually escape every bounded set, so
lambda_u tends to infinity. Also Gamma_u=(x_u+1)/lambda_u is
nondecreasing, unchanged at odd inputs and increased by1/lambda_u
at even inputs. It converges to Gamma<=B_m+1.

Put Lambda_H=max_(0<=u<=H) lambda_u and choose k with
2^(k-1)<B_m Lambda_H<=2^k. Every one of the H+1 distinct states
is at most2^k. The finite visit bound yields

    H+1<=4*2^(39k/40)<4(2B_m Lambda_H)^(39/40),
    Lambda_H>=((H+1)/4)^(40/39)/(2B_m).

Round a maximizing time down to the previous multiple of four. At
most three steps have been removed, and each coefficient multiplier
is at most3/2. The original and its liveness are unchanged. Therefore

    Pi_m(H)>=(1/39)log(H+1)-c_m,
    c_m=log(2B_m)+(40/39)log4+3log(3/2).

When sigma is finite, Pi is eventually constant. Consequently, at
each fixed positive original and the stated author premise,

    liminf_(H->infinity) Pi_m(H)/log H<1/39
        if and only if sigma(m)<infinity.

Together with the
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|all-source stopping/divergence bridge]],
this recovers the whole-target strength of the proposed upper bound.
It proves neither sharpness of1/39 nor existence of an orbit attaining
that rate. The interpretation through unrestricted finite correctors
retains its separate repeated-state cycle case; distinct-state
interpolation is not extended across repetitions.

For each of the eleven exact tests, truncate the requested horizon
at its last live time, denoted H in the following finite checks.
Use the observed finite B=max_(0<=u<=H) x_u/lambda_u only to check
the implications

    4^40(2B Lambda_H)^39 >= (H+1)^40,
    max_(4|u) lambda_u/(u+1) >= Lambda_H/((27/8)(H+1)).

The proof above uses the uniform B_m, not that observed finite maximum.

Improving a visit exponent alone changes this lower growth requirement.
It cannot exclude geometric growth, which gives only logarithmically
many visits below a height. For example the relaxed all-odd path from27
has x_u=28(3/2)^u-1, lambda_u=(3/2)^u and Gamma=28. Native parity
fails at the third input62, which would produce187/2. This countermodel
tests only the analytic inference. Excluding geometric growth alone
would still leave the subexponential alternative demonstrated in
[[theory/spine_potential/paid_excursion/L9028_relaxed_unbounded_record_shadow/_index|the relaxed unbounded-shadow construction]].

## Both shifted valuations are required

Put y_u=x_u+1, t_u=Gamma lambda_u-y_u, a=v2(y_u), b=v3(y_u).
For the complete two-coordinate product at infinity,2 and3, on
(2^u y_u,3^o_u), direct cancellation gives

    P_u^+=t_u/(2^a 3^b).

The next a actual steps are odd. Their shifted shadows multiply by
3/2, giving the equivalent expression

    P_u^+=t_(u+a)/3^(a+b).

The factor3^b cannot be omitted. The product is invariant across
the actual odd run, since both t and2^a3^b multiply by3/2. At original27,
H22,u1, x_1=41 and a=b=1. Using the declared finite terminal Gamma
from the evidence gives P_1^+=374075/1594323; the expression with
denominator3^a alone is three times as large. This Gamma has a symbolic
odd tail with an explicit native parity failure. It is a finite test
parameter, not an ordinary infinite continuation.

The
[[theory/spine_potential/paid_excursion/L9027_native_dual_height_product/_index|unshifted product floor and GE-specific shifted floor]]
retain their scopes. In normalized GE, b=0; its shifted interval
[17/115,43/115] is unaffected. In general, small shifted products
cannot be attributed only to long odd runs without also controlling
the three-adic factor. Algebraicity of Gamma is a separate unproved
input, not supplied by the product identity.

## Four-step overlaps and fresh valuation mass

For an actual four-step word w write P_w=3^o(w) and
16x_(u+4)=P_w x_u+B_w. Set D_w=B_w+16-P_w. Then

    16y_(u+4)=P_w y_u+D_w,
    16t_(u+4)=P_w t_u-D_w.

D_w is nonnegative, and is zero precisely for1111. The complete table
of sixteen words has max v3(D_w)=3 over the mixed words. For those
words the non-Archimedean triangle inequality gives

    min(o(w)+v3(y_u), v3(y_(u+4))) <= v3(D_w).

When the two valuations on the left differ, their minimum equals
v3(D_w). When the two input terms P_w y_u and D_w have equal
valuation, cancellation can create a larger output valuation.

The proposed bound v3(y_(u+4))<=v3(y_u)+o(w) is false inside an
unchanged live original. At original27, the aligned times40 through44
give

    1822 -> 911 -> 1367 -> 2051 -> 3077,       w=0111,
    v3(y_40)=0,       v3(y_44)=4,       o(w)=3,
    D_w=27,       lambda_44=1853020188851841/17592186044416>1.

The whole original prefix is live. The displayed suffix starts with
an even step and is not live from1822; resetting there would change
the obligation.

A local family shows that merely keeping states prime to3 is not a
repair. For b>=2, original m_b=32*3^(b-1)-11 follows10000 to3^b-1.
Every state is prime to3, while v3(m_b+1)=0 and the final shifted
valuation is b. The complete coefficient is3/32 and its first dip
occurs at time2. These moving originals are local counterexamples;
no admission inside a hypothetical fixed-source survivor is inferred.
The related100 family m_b=8*3^(b-1)-3 has coefficient3/8 and the same
dip; its large sources are divisible by3 and cannot substitute for
interior post-odd states.

Summing the complete signed four-step charge at aligned starts gives
only the identity

    sum_(u=0,4,...,v-4) D_w/(P_w lambda_u)
        = Gamma_v-Gamma_0 = t_0-t_v/lambda_v.

The original term and terminal are both present. Large coefficients
make these costs smaller. A lower charge that controls the coefficient
records, rather than this already bounded sum, remains open. This
failure concerns the displayed charge; it does not rule out other
paid arithmetic forms.

Native reflection replaces the shift by x-1 and reverses D's sign.
Absolute valuation identities may remain, but the positive signed
argument does not transport to the3x-1 cycle5,7,10. Native five has
different coefficient growth: at original7,time12 its finite coefficient
is1953125/4096 and its state3583; the ratio to(7+1)(12+1) is
1953125/425984>1. No infinite native-five orbit is asserted.

The [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/evidence/_index|exact record and overlap evidence]]
retains these witnesses, all eleven finite optima, full original mu0
corrections and repeated odd-core controls. There is no all-horizon
upper certificate or independent verification claim.
