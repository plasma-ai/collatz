---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/dual_controls
title: Dual tails, density and common-past controls
desc: |
  Exact dual interpolation, a formal unbounded-tail witness, density equivalence and scoped past-word divisibility.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Dual tails, density and common-past controls

***

**Standing.** Author-recorded proofs, counterexamples and open links are
distinguished below; no independent review is asserted. Use the fixed-source
prefix notation and original weighted price from
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/all_scalar_prices|the scalar-price calculation]]. No real-tail
convergence is used as an integer nonvanishing premise.

## Finite dual interpolation and its scope

For a finite endpoint L, set C_L=E_L/a_L and lambda=z+C_L. Then

    tau_t=(a_t*C_L-E_t)/2^t,
    -tau_(t+1)=3*(-tau_t)/2                  on E,
    -tau_(t+1)=(-tau_t+1)/2                  on C,
    z_t+tau_t=lambda*a_t/2^t.

These are correct. For the positive chart tau_t>=0. The finite path is
driven by the SOURCE's branch word and ends at zero. It need not be an
ordinary integer orbit of either map, and its infinite continuation is
not proved uniformly bounded. Calling it a bounded real 3x-1 trajectory
adds an unproved property and suppresses its externally prescribed branches.

For F=sum v_j*2^(L-t_j)P_(t_j), F(z)=2^L w, put
D=sum v_j*tau_(t_j). Direct interpolation at z and -C_L gives

    (A,B')=(2^L/lambda)*(w+D,C_L*w-z*D),
    Q=lambda*2^extra*g/(|w+D|+|C_L*w-z*D|).              (F)

For z>1 the denominator over real D is uniquely minimized at
D=C_L*w/z, with value |w|*|lambda|/z. In the positive chart lambda>0.
Thus, with d=|w|/(2^extra*g),

    d is a positive odd integer,      Q<=z/d.           (G)

The signed finite identity uses the absolute value if needed; when the
shifted endpoint z_L is positive, lambda=2^L z_L/a_L is positive. A signed
path reaching shifted zero instead has lambda=0, so that degenerate
interpolation is excluded. The signed fixed point z=0 and vanishing forms
remain outside this nonzero consumer.

Statements (F) and (G) are proved. They do not show that every conditional
supplier is impossible. Reaching d=1 and a favorable deposit ratio is a
near-ceiling calibration; it is not itself a contradictory supplier. A proof
of d<1 would already contradict integer divisibility, but no such proof is
provided by rewriting the consumer.

### The exact primitive d=1 envelope

For fixed N with 2^N>=z and N>v2(z), put

    r_N=(2^N-z) mod (2z),
    J_N=min((z-1)r_N,(z+1)(2z-r_N)).

Among primitive rows (u,2^N-z*u) with u odd, the exact maximum is

    Q_N=z*2^N/(2^N+J_N),                               (H)

by checking the two odd integers bracketing 2^N/z. The unequal factors
z-1 and z+1 matter: naive nearest rounding alone is not an exact optimizer.
Here J_N>0. Its dependence on N is eventually periodic modulo the odd part
of z, and Q_N approaches z. When N>=L, both first-return images attain these
directions after an odd scalar; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/all_scalar_prices|The complete scalar calculation]] charges its preimage.

(H) is the d=1 class, not a blanket assertion that odd primitive failures
d>1 cannot improve a small-N optimum. For Q>z/3, (G) forces d=1, but at
small N other d can matter. The exact driver checks (H) in 140 cases.

### A paid dual-tail inequality

The useful version of the dual comparison must retain coefficients. For a
bank with terminal indices in I, define

    M_I=max_(t in I) |a_t*C_L-E_t|.

If F=s*(u,r) is primitive after dividing by s, then the exact identities
give 2^L D=s(C_L*u-r). Consequently

    B >= s*|u|/a_L,
    B >= s*|C_L*u-r|/M_I,                              (I)

when M_I>0. These follow from the original weighted l1 price, not a
shifted-source norm. They were checked on every selected long-C row.

If C_infinity exists, then in the positive chart
M_I<=a_L*(C_infinity-C_tmin), where tmin=min I. Thus (I) can make a
near-zero constant coordinate expensive. It is a LOWER price bound.
No matching small original-price upper bound on a genuine useful row is
forced by DIV+H2 here. Signed coefficients prevent replacing this missing
bound by a termwise comparison of tau_t and z_t.

### A finite real sum does not bound dual tails at pd anchors

The exact product identity is

    (z+C_t)/z = product_(s<t,C step) (1+1/z_s).          (J)

Hence C_infinity is finite exactly when sum_(C steps)1/z_s is finite:
for positive integer states, log(1+1/z_s) is bounded above and below
by positive constant multiples of 1/z_s. In this subsection write
tau_T=(a_T*C_infinity-E_T)/2^T for the infinite tail. When it exists,

    tau_T/z_T=(C_infinity-C_T)/(z+C_T) -> 0.

This is a RELATIVE statement. It does not bound tau_T itself.

An explicit formal counterexample even has positive exponential homogeneous
growth. Concatenate, for j=1,2,...,

    (EEC)^(2^j) EE C^(j+1).

Every E run has length two, so every EE start is globally pd of depth two.
The E-density tends to 2/3, giving a strictly positive limiting homogeneous
growth rate and a finite real deposit sum. At the EE start before C^(j+1),

    tau_T >= (4/9)*(2^(j+1)-1) -> infinity.

This follows from the exact backward recurrence
tau_T=(4/9)(2^k-1)+(2^(k+2)/9)tau_(T+k+2). The eight-block exact test
checks the pd cone and that identity, not merely numerical growth.

This is a formal tape, not a claimed integer DIV counterexample. It refutes
a bound deduced from pd and positive multiplier growth alone. The stronger
integer-specific bound remains open. L4326 separately already gives a full
interval of real tail values for the 110/1110 family, so its fractional
parts do not lie in a proper closed interval merely because of H2.

Comparing finite dual distributions from a convergent ternary orbit with a
quinary finite trace cannot repair the missing theorem: their dependence on
the truncation endpoint is different. No statistical coincidence or
difference in such distributions supplies single-orbit nonvanishing.

## Density and signed controls

The density threshold can be proved without assuming C_infinity finite.
Let e_t be the number of E steps up to t. On an ordinary DIV orbit,

    log2(z_t)=log2(z)+e_t*log2(3)-t+R_t,
    R_t=sum_(s<t,C step) log2(1+1/z_s)=o(t).

The last equality is Cesaro convergence since z_s tends to infinity.
Therefore

    liminf e_t/t >= 1/log2(3).                          (K)

This is proved. The quinary calculation replaces 3 by 5, retaining
z=3x+1=1 mod 3. It does not force either map's actual integer word to have
frequency one half.

The assertion that positive 3x-1 cycles satisfy 2^P>3^e is **false**.
They satisfy the opposite inequality. Exact witnesses are

    1:          3>2;
    5,7,10:     3^2=9>8=2^3;
    17,25,37,55,82,41,61,91,136,68,34:
                3^7=2187>2048=2^11.

A bound ruling out every signed orbit above the ternary density threshold
would therefore exclude real control cycles. A DIV-conditioned statement
may still be valid: on a signed cycle the additive logarithmic correction
is not o(t), whereas DIV makes it o(t). This is the required hypothesis,
not the incorrect cycle inequality.

There is also no proof that EVERY route to L528 must contain a particular
large-deviation estimate. That is a proposed strategy, not a necessity
theorem. In fact the simplest proposed LD replacement is still the whole
target in another form. A non-DIV positive integer orbit visits a finite
set infinitely often, so some state repeats and the orbit eventually
cycles. Every positive 3x+1 cycle has E-density strictly below
1/log2(3), by its positive affine deposit. Combined with (K), this shows

    DIV iff liminf e_t/t >= 1/log2(3)

on ordinary positive integer sources. Restricting this equivalence to H2
does not supply a strictly weaker keystone or a new estimate.

Finite pd counts do not establish an asymptotic positive density of the
infinite set. Likewise a binary-word counting or
entropy estimate is not a probability bound for this specified integer's
orbit. No such transfer is proved here.

### Future-minimum repair and its failure point

DIV gives cofinal times T that minimize the future tail. If z_T>=R and
z_(T+s)>=z_T for s>=0, the same logarithmic identity gives, for every n>=1,

    e_(T,T+n)/n >= (1-log2(1+1/R))/log2(3).              (L)

This is a valid quantitative ballot restriction. To contradict it one
needs a deficient prefix of this SAME integer orbit. Neither H2 nor the
binary rank lower bound supplies one. Furthermore there is no proved
cofinal intersection of these future minima with the bounded-depth pd
anchors. A descent below each separate anchor is insufficient to disprove
DIV. The future-minimum route is open precisely at these occurrence inputs.

## Balanced recent-past divisibility

The following balanced common-past calculation retains its full scope.
If two distinct source times share a past word of length l with e E steps
and a future word of length m, then

    2^l(z_t-z_t')=3^e(z_(t-l)-z_(t'-l)),
    2^m*3^e divides z_t-z_t'.

Under DIV the difference is nonzero, and its resulting size gap is exactly
the earlier one-place gap 2^(l+m)<=|z_(t-l)-z_(t'-l)|.
The shared future word fixes a residue modulo 2^m; the past identity gives
the coprime three-power divisibility. For a common-past bank with terminal
indices t_j, let E_W be the additive coefficient of its shared past word
and F'=sum_j v_j*2^(L-t_j)*P_(t_j-l). The prefix concatenation identity gives

    F=3^e F'+2^(L-l)*E_W*(sum v_j)*(0,1).

If sum v_j=0, the 3^e is a formal scalar and primitive Q is unchanged.
If sum v_j!=0, divisibility is not automatic; an additional congruence on
E_W*sum v_j may still preserve it. The unbalanced case is not universally
indivisible.

What this proves: balanced common-past divisibility supplies no new
primitive gain. What it does NOT prove: that all ternary arithmetic,
coefficient-forced congruences, or numerical content across changing banks
reduces to this one mechanism. The short-C phase family on the calibration page is
a reason to retain the exact original arithmetic. No broad
divisibility no-go or mandatory-LD conclusion is licensed.
