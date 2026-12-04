---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer
desc: "Native quotient transport, later priced mergers, and two exact early-selector obstructions."
tags: []
sources: []
created: "2026-10-29T15:30:00Z"
updated: 2026-10-29T15:49:27Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/evidence/_index|evidence/]]: Exact native replay, complete finite reductions, and bounded quotient panels.

***

The target is a literal merger with a positive canonical head below the
unchanged original price R, or an actual rank decrease. The
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/_index|complete original-price sketch]]
keeps the induction consumer and its separate universal suppliers.
This page retains a successful local transport and the exact limits of
several proposed ways to force payment. All results are author-recorded.

## The native bank after its binary drain

For the L5511 original, write M=N+36, n=2^M/3^23+c,
c=-452462283127/94143178827. Fix an ordinary j and compute

    r=2^u*n mod3^k,
    m=(2^u*n-r)/3^k+v,
    z=(2^u*c-r)/3^k+v.

For 0<m<n, m is a real affordable donor, and z is its center. Its
center prefix is native up to clock M+u because its homogeneous term
has positive binary valuation before that clock.
[[theory/models_computation/source_elimination/L10034_native_quotient_cycle_transport/_index|L10034]]
transports every reached finite integer center cycle to this drain,
including nonzero three-cycle defects. On the -5,-7,-10 cycle, put

    E=3b-2s-sigma(z_s)-(3k-2u)=3d+r0, 0<=r0<3,
    c_r0=10,7,5 for r0=0,1,2.

Then the actual donor reaches 3^(A+d)-c_r0 at clock M+u. If q=v2(m)
and a=v3(m/2^q+1), its canonical head has price

    Q=[2^(u+a)/(2^q*3^(k+a))]*R
      +2^a*((v+2^q)*3^k-2^u-r)/(2^q*3^(k+a)),

and a raw donor clock s becomes s-q+a. The affine constant, not
just the slope, is part of the original price.

At denominator changes (k,u)->(k+1,u+h), the actual carry
c_a=(r'-2^h*r)/3^k gives

    m'=(2^h*m-c_a-2^h*v+3v')/3,
    z'=(2^h*z-c_a-2^h*v+3v')/3.

The close-slope choice u=floor(log2(3^k)) has h in {1,2} and bounded
c_a, but both retained zero-offset paths become nonnegative at every
k<=128. There is no basin-preserving intermediate-value argument for E.
Native inverse extension preserves E: inverse E sends (k,u,D) to
(k,u+1,D-2), and a legal inverse O sends it to (k+1,u+1,D+1).
In each case D-(3k-2u) is unchanged. Merely extending a donor word
cannot correct a wrong early defect.

## Fixed positive tests of the nonzero-defect repair

The two retained originals are specified by

    j32=12286552825538396756702553797112599499716,
    j1024=315862229302457373469187831606755149613019353029628868.

The complete domain 1<=k<=128, 0<=u with 2^u<3^k,
-256<=v<=1 contains 3,392,700 actual quotient donors per original.
Every center trace in that domain completes. There are no E=0 donors,
but transporting E!=0 produces the following exact finite results:

| Original | Distinct admitted germs | Germs with a formal merger through relative 512 |
|---|---:|---:|
| j32 | 102 | 21 |
| j1024 | 84 | 3 |

The 24 witnesses retain actual remainders, native entrance words,
canonical valuations, exact price constants and signed terminal carries.
Two simple ones are m=n/3-71 at j32, price (R-208)/9 and relative
merger 262, and m=n/3-88 at j1024, price (2R-524)/9 and relative
merger 206. Their full source/head clocks are M+262/M+262 and
M+206/M+207. Both originals already have the earlier d13 payment at
relative 121. No whole-bank unpaid interval is asserted.

The actual d13 pair misses its critical zero landing at relative 113:
it needs EE to reach the zero at 115, but the source takes EO. It
still merges at 121 after the actual O update at 120. Through 121 the
source's rank remains above R. To verify this directly, put q_t=v2(x_t),
r_t=v3(C_t+2^(t+q_t)). The retained exact checks give r_t<A+o_t,
A+o_t>bitlength(|C_t+2^(t+q_t)|)+2, and
19*(A+o_t-r_t)>12*(N+t+q_t-r_t+1). Since 3^12>2^19,
these imply log2(rho(x_t))>N and hence rho(x_t)>R.
In the exact endpoint rank charge,
with its signed logarithmic residual difference retained, the main terms are

    64 ->120: 27*log2(3)-53,
    120->121: log2(3)-4,
    64 ->121: 28*log2(3)-57.

For each interval add epsilon_end-epsilon_start, where
epsilon_t=log2(1+(C_t+2^(t+v2(x_t)))/3^(A+o_t)).
These are endpoint identities. They do not furnish a contraction bound
for arbitrary unpaid continuation, and ternary normalization credits
cannot be spent afresh at every center.

## Other center cycles do not force a short meeting

Admitting every actually reached cycle was tested on the full domain
1<=k<=32, 2^u<3^k, -16<=v<=1, with 15,354 donors per original.
All traces complete, with the following cycle counts:

| Cycle | j32 | j1024 |
|---|---:|---:|
| 0 | 216 | 707 |
| 1,2 | 14872 | 12626 |
| -1 | 204 | 1410 |
| -5,-7,-10 | 47 | 417 |
| Eleven-cycle through -17 | 15 | 194 |

For every tested nonzero cycle other than -5, its drain exponent B
satisfies |B-A|>512 and min(A,B)>4*512+bitlength(|z|)+10. These
inequalities exclude a literal meeting with both relative clocks <=512.
Indeed equality at t,s<=H would imply

    2^s*3^(A+o_t)-2^t*3^(B+b_s)=2^t*D_s-2^s*C_t.

The right side is divisible by 3^min(A,B), but its exact elementary
carry bound is smaller than that power. Thus it must vanish. The left
side then forces t=s and A+o_t=B+b_s, impossible when |A-B|>H.
No conclusion follows if one or both clocks are allowed to be longer.

The zero-cycle donor m=n/3-16 is valid for the entire family. Its
center reaches 0 at clock 39 with 24 odd letters, so T^39(m)=2^(N-3)
and T^M(m)=1. At that same clock the source is 3^A-10. Convergence of
a cheaper donor alone does not transfer convergence to the source.

## Two early selectors are ruled out at exact scope

[[theory/models_computation/source_elimination/L10035_first_digit_unbounded_early_peak/_index|L10035]]
shows that even v3(R-28)=1 with either fixed first nonzero digit
allows an arbitrarily large required early inverse excursion at source
cut four. The comparison prices 124 and 220 have complete smaller
positive banks avoiding their fourth iterates. Their finite inverse
components transfer to actual positive CRT originals, which still pay
later at 121. A bound based only on leaving the comparison price 28
therefore fails. A later-cut selector using the full original remains open.

[[theory/models_computation/source_elimination/L10036_negative_cycle_defect_height/_index|L10036]]
proves a height reduction for rational centers reaching the negative
three-cycle with nonnegative defect. For additive donors m=n-delta,
it reduces every possible early formal payer to delta=1,...,2053.
Complete exact iteration excludes all of them. This closes that
additive zero-defect route for every offset, without ruling out later
payments or literal equalities with unequal affine parts.
The same height inequality bounds the first integer landing of a
zero-defect strict quotient by s<=u+34. It does not bound the center's
later cycle-entry time or the first merger time.

## Keep the two certificate clocks separate

[[theory/models_computation/source_elimination/L10033_shallow_meeting_delayed_descent/_index|L10033]]
constructs canonical sources with first odd run length five, a cheaper
literal merger by clock nine, and arbitrarily long own-descent delay.
An own-descent lower bound cannot be applied to every payment certificate.
A finite meeting-time table also cannot refute a bound tau_c<=f(v2(n+1))
without specifying f or proving unbounded tau_c at a fixed first-run length.

For the huge terminal source x0=3^A-10, every step satisfies T(x)>=x/2.
Thus an own descent below n requires

    t>log2((3^A-10)/n),

which grows linearly in A. This is a clock bound for own descent, not
a lower bound on proof length or on the number of digits a symbolic
certificate must inspect. A residue class alone has infinitely many
ordinary representatives. Countable clopen covers of the ordinary
integers are possible, so a topological nonidentity-germ blocker does
not decide ordinary whole-bank payment.

## The remaining argument

The all-original induction consumer is held. General entry remains open.
Native quotient transport is held with all carries and normalization;
selection of an actually merging admitted germ or a rank decrease for each
fixed positive source remains open. The full signed rank charge is held
as an identity; a source-conditioned bound making unpaid continuation
impossible is open. Exhaustive assembly and the three separate GE duties
remain open as stated in the parent research sketch.

A concrete continuation is to seek a signed charge on the joint state
consisting of the actual quotient carry, relative cycle defect and full
canonical price. The carry identity and the integer-landing height bound
supply its exact transitions and a pruning inequality. Its first test is
whether a charge telescopes through the actual missed windows of the two
retained originals, including changes of center basin, without resetting R
or adding a fresh ternary rebate. A scalar first-departure depth and a
zero-defect-only bank have already failed. No such joint charge or forcing
inequality is claimed here; a numerical panel cannot supply universality.

Every positive result fixes an ordinary original and its actual remainders.
The complete smaller bank of original 5 under 3x-1 is {1,2,3,4}, and
under 5x+1 is {1,2,3,4,8}; its positive orbit avoids that bank in each
case. The local transport and defect arguments are compatible with these
control failures of generic global payment. No new published equivalence
or independently confirmed weaker keystone is asserted.
