---
name: theory/g0_cycles/shifted_gcd/L11917_localized_repetition_changes/_proof
title: "Proof: Full denominators after a localized change of a tripled word"
desc: "A nontrivial equal-count edit in one period-sized window of w cubed has actual-offset denominator greater than 2^1460."
tags: []
sources: []
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T13:25:00Z
---

# Proof: Full denominators after a localized change of a tripled word

***

Use the conventions on the [claim page](_index.md).


## An unavoidable factor of the complete divisor

Choose a cyclic cut outside the edited window; rotating w only changes
its S, so write P,Q,S for that rotation. Put D0=Q-P>0 and
F=Q^2+PQ+P^2. Repetition gives

\[
D(U)=D_0F,\qquad S(U)=SF.
\]

Equal counts preserve P,Q and hence the full divisor of V. If h and
ell are the first and last mismatches, their span t=ell-h+1 satisfies
2<=t<=m. The endpoint identity in
[[theory/g0_cycles/shifted_gcd/L11910_reference_interchange_arithmetic/_index|L11910]] gives

\[
S(V)-S(U)=2^u3^vH,\quad\gcd(H,6)=1,\quad H\ne0,
\]

where u=422+sum_(k<h)(422+U_k) and
v=266+sum_(k>ell)(266+U_k). Since F is prime to six,
gcd(F,S(V))=gcd(F,H). The elementary prime-by-prime identity
gcd(df,x) dividing d*gcd(f,x) retains common factors and multiplicities.
It implies

\[
d_0(V)\ge\frac F{\gcd(F,H)}\ge\frac F{|H|},\qquad
q_C(V)\ge\frac F{\gcd(F,CH)}\ge\frac F{C|H|}.       \tag{1}
\]

## Bounding the nonzero residual

Connect the two equal-count t-letter windows by at most floor(t^2/4)
adjacent A/B interchanges. After removing the common exterior powers
and ab, a single interchange contributes
+/-Q(prefix)*P(suffix). Its prefix and suffix have t-2 letters in
total. Each factor is at most 3a, since 2b<3a. The factor removed
is exactly 2^u3^v by the endpoint identity, giving

\[
0<|H|\le\lfloor t^2/4\rfloor(3a)^{t-2}
       \le(m^2/4)(3a)^{m-2}.
\]

The exact slopes satisfy 3a<b^2/4, and m^2<=4^(m-1) for m>=2.
Therefore abs(H)<=b^(2m-4). On the other hand F>Q^2>=b^(2m).
Combining these inequalities with (1) proves d0(V)>b^4 and
q_C(V)>b^4/C. Finally C<2^228 and b=2^422 give q_C(V)>2^1460.
For m=2 the estimate is abs(H)<=1 and F>b^4, so the endpoint is included.

## Relation to the ordinary-source attempt

Editing only the zero-based positions m+1,...,2m of w^3 preserves
both full radius-(m-1) contexts at phases zero and one. Thus this class
includes genuine reference completions with both contexts retained.
The evidence checks thirty complete changes at base lengths
2,3,4,5,6,9,12,17,25,40, including the noncoprime-count cases.

If w itself were ordinary at C, its unmodified repetition U would still
have q=1 and zero reference coordinate. Then H=0, so (1)'s final
inequalities cannot be used. Nor does a lower denominator bound alone
bound q*abs(z-reference)/M. A paid selector or an argument forcing the
source word itself into the stated nontrivial edit class remains missing.

The residual formula uses 3-2=1; multiplier five adds a factor three.
The proof also assumes positive C and positive D. Native negative-offset
cycles need not have D>0. Neither control map is claimed to be excluded.
