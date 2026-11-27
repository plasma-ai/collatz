---
name: theory/models_computation/relational_induction/L8252_full_guard_prefix_reduction/_proof
desc: "Whole-carry bounds reduce every paying full-guard head at a long odd exit to a bounded early prefix."
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:34:59Z
---

# theory/models_computation/relational_induction/L8252_full_guard_prefix_reduction/_proof

***

Use [[theory/models_computation/relational_induction/L8251_original_price_half_ladder/_index|L8251's full source reconstruction]],
specialized to r=15, without the optional U=1 modulo 4 guard.
Its notation gives R=2s>=168, W=2^R U, Y=W+5, and

    n=kappa W+eta,
    kappa=2^453/3^286,
    eta=5*kappa-2^168*C5/(3*A^5*3^105)-47/3 < -1.

Here U is positive odd and a unit modulo 3. It lies in the full
reachable ternary class modulo 3^287. An additional binary guard may
be imposed; no additional ternary digit is imposed in this proposition.
For fixed R, the allowed U therefore form an unbounded progression
whose difference has 3-adic valuation exactly 287.

Put n0=W-1 and x=3^R U-1. The auxiliary ray O^R from n0
meets the original trajectory: O(n0)=E(3Y-17), and both reach x.
Thus its clock i>=1 is an actual common tail clock; i=0 names n0
itself, not an asserted earlier visit of the original source.

Let G be a fixed word with k O letters, e E letters, length k+e,
and carry C_G. Its affine inverse head is

    h(U)=[2^(k+e)*(3^R U-1)-C_G]/3^k.

Assume this is integral on the whole progression. Assume also that at
at least one actual positive member it is native and 0<h<n. The
price need not hold on an unbounded set. We prove e<=171 and a
factorization

    G=P O^(R-i),
    0<=i<=min(R,460),   |P|<=i+287+e<=918,
    P(h)=T^i(n0).

The last letter of P is E. In particular P is nonempty.

## Full carry and the even budget

Taking differences of two allowed U values shows k<=R+287.
Binary refinement contributes no factor of 3 and cannot cancel a
larger ternary denominator.

For every word with k odd and e even letters,

    0<=C_G<=2^e*(3^k-2^k).

Indeed the j-th O, numbered from zero, occupies a position at most
e+j. Its contribution to the final carry is at most
2^(e+j)3^(k-1-j); summing this geometric identity gives the bound.
Consequently the whole value, including the constant, satisfies

    h >= 2^e*((2/3)^(k-R)*W-1).                 (1)

If k<=R, this is at least W-1>n, since 0<kappa<1 and
eta<-1. A paying head therefore has k>R. A pure odd word would
then require 3 dividing U, so e>=1.

Set a0=(2/3)^287 and W0=2^168. Exact rational comparisons give

    a0 W0>1,   kappa+a0 eta>0,
    2^171 < (kappa W0+eta)/(a0 W0-1) < 2^172.

The derivative of (kappa W+eta)/(a0 W-1) is
-(kappa+a0 eta)/(a0 W-1)^2, which is negative for W>=W0.
Using (1), k<=R+287, and the actual strict price at the chosen
member gives 2^e<2^172. Hence e<=171. This argument includes
unit-slope gains and larger-slope heads that pay only on finite intervals.

## The early prefix bound

Remove the maximal trailing odd block of G, writing G=P O^b.
Inverse O steps from x require b<=R because U is a unit modulo 3.
Let i=R-b. Then P ends in E and

    P(h)=3^i*2^(R-i)U-1=T^i(n0).

There are k-b>i odd letters in P. Invert P from its endpoint and
replace the variable term by zero, starting the signed anchor at -1.
Before i inverse O steps have been consumed, the variable term is
still divisible by 3. Each of these i inverse odd divisions must
therefore also divide the integer anchor. The first inverse E changes
the anchor to -2. Put H=-(anchor+1), a positive integer. The rules are

    inverse E: H -> 2H+1 <=3H,
    inverse O: H -> 2H/3.

An integral inverse odd step keeps H positive. Starting from H=1,
there are at most e-1 remaining E letters. After the i required
inverse odd steps,

    1<=H<=3^(e-1)*(2/3)^i.

Thus i<=J(e), where J(e) is the largest nonnegative integer j with
2^j3^(e-1)>=3^j. Direct integer comparison gives J(171)=460.
Finally |P|=k-b+e<=i+287+e<=918.

All identities retain the original positive input, the complete native
guard, and the original price. The signed anchor is only an algebraic
device for a finite word.

## General strict-price version and limits

The same anchor argument applies to any full ternary depth g. If a
head pays against kappa*2^R U+eta on an unbounded progression with
0<kappa<1, slope comparison gives

    2^e<=kappa*(3/2)^g.

Writing E for the greatest allowed even count yields
i<=J(E) and |P|<=J(E)+g+E. For the displayed r=15 slope,
this gives E=167,J(E)=449 and length903. The 918 bound is stronger
in scope because it retains finite price intervals.

The theorem is a reduction, not a supplier. It neither proves that any
prefix pays nor excludes heads on a deeper ternary guard. Meetings after
the odd-run exit and recursive relations with varying guards are also
outside its scope. The complete small calibration in the evidence checks
g=8,kappa=4/5,R=1,...,12: 84830 price-eligible words and 3924
integral unit-U clauses. Those finite checks do not supply the proof's
unbounded quantifiers.
