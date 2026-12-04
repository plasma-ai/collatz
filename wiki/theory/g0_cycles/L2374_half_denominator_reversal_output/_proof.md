---
name: theory/g0_cycles/L2374_half_denominator_reversal_output/_proof
desc: "Exact argument and qualifications for L2374."
tags: []
sources: []
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T01:35:00Z
---

# theory/g0_cycles/L2374_half_denominator_reversal_output/_proof

***

**Verification record.** Author-recorded complete argument. No independent review.

## Gain with enlarged endpoints

Let R be the positive unsigned numerator of the same normal exponent word,
N=3^n, X=2^A and mu=N/X. Unrolling the difference equation gives

$$dR=Nr+Xs.$$

If R>N, then mu(d-r)<s, hence mu<s/(d-r)<=1. Equality R=N is
impossible modulo three: the last summand of R is a power of two.

For R<N, use L1084's reference recurrence
q_0=1, q_(j+1)=(3q_j-1)/2^alpha_j. The only possible prefixes before
the last letter are all ones, or ones with a penultimate two. Indeed ones
keep q=1; after the first larger letter q<=1/2, one more letter gives
q<=1/4, and another makes q negative. A penultimate letter at least
three also makes the final q negative. The final exponent does not enter R.

Write ell>H for the last exponent. In the first case
R=3^n-2^n and A=n-1+ell, so

$$3^n(d-r)=d2^n+2^{n-1+\ell}s.$$

Its right side has exact valuation n. Since 0<d-r<2^H, n<H,
and mu<(3/4)^H. In the second case R=3^n-2^(n-1), A=n+ell, and

$$3^n(d-r)=d2^{n-1}+2^{n+\ell}s.$$

Now n-1=nu_2(d-r)<H and mu<= (3/4)^H/2. Both are below one.
The proof also gives, without r+s<=d,

$$\mu<\max\bigl((3/4)^H,\ s/(d-r)\bigr). \tag{1}$$

## The discrete ordinary phase

Put g=(B-1)/d. At the two positive reversal outputs define
Y=(S-gr)/(2B) and Y'=(S'-gs)/(2B). They are phases of the same
positive ordinary forcing-one source. Eliminating R between its sum
recurrence and dR=Nr+Xs gives exactly

$$Y'=\mu Y+\frac{\mu r+s/B}{d}. \tag{2}$$

Because Y>=1, mu<1 and r+s<=d, equation (2) gives Y'<Y+1.
Both phases are integers, so Y'<=Y. If their indices differ modulo
the original primitive period, equality would repeat a phase of a
deterministic cycle, contradicting primitivity. Both are odd, so then
Y'<=Y-2. A proper segment between consecutive reversals has distinct
indices: its length lies strictly between zero and the half-period;
exchanging the physical half adds the half-period, still leaving a
nonzero index difference modulo the original period.

The same equation gives nonincrease for an integer mean of two positive
odd source phases. Equality of means does not imply equality of phases;
strictness for that situation uses the pair maximum in L2375.

## The half-denominator event

Suppose every positive reversal output r were below d/2. No reversal is
possible at such r: |3r-d|<d<B. If its normal successor is positive,
it is below d/4, hence already a crossing seed; otherwise it is negative.
Negative states remain negative under normal steps and their next reversal
output is positive. Thus after any positive reversal output all subsequent
reversal outputs are positive. A negative output is followed by a positive
one, so cyclicity makes all reversal outputs positive and below d/2.

Consecutive outputs now satisfy r+s<d. With at least three reversals
each intervening run is proper. Equation (2) strictly decreases an actual
ordinary phase around the half-cycle, a contradiction. Since d is odd,
an equality s=d/2 is impossible. Some positive output therefore exceeds d/2.

Start at the crossing seed supplied by L2017 and follow to the first such
output. Every earlier positive reversal output reaches a crossing seed
within at most one positive normal step, with no high letter. The negative
predecessor of the first output above d/2 is consequently in S(d). Its
valuation exceeds H and it satisfies 2s>d. This proves
H<Lambda_half(d), including when S(d) is infinite.

## Scope and controls

With forcing f>0, equation (2) has f multiplying its additive term and
only yields Y'<Y+f. At H=5,d=31,f=631 the two exact physical paths are
(1925,1)->(3203,317)->(5,791), with paired exponents (1,1),(11,1).
Their normalized endpoints are r=3,s=1 and gain 9/128, but the selected
phase rises from 1 to 5. Both endpoint denominators are the actual d=31.
This is a finite changed-forcing control, not a forcing-one cycle.

Negative forcing changes the crossing direction and additive sign;
negative sources fail Y>0. Multiplier five changes the reference recurrence
and the exceptional-prefix bound. The native controls remain intact.
The one-reversal H31 difference loop supplies neither the three-reversal
premise nor ordinary sum closure. The complete changed-forcing delayed
H31 construction is recorded in the research account; it also remains
outside this theorem's forcing-one domain.
