---
name: theory/g0_cycles/L10818_normalized_return_trace/_proof
desc: "The first difference of the finite source-clock trace counts all admitted same-count words and loses the reference-word phases."
tags: []
sources: []
created: 2026-10-29T03:54:00Z
updated: 2026-10-29T03:54:00Z
---

# theory/g0_cycles/L10818_normalized_return_trace/_proof

***

The cyclic operator L_e U=2^e_i U_(i+1)-3U_i has an entrywise positive
inverse: iterating a row around the circle gives a positive affine
numerator divided by D>0. This assertion does not require x to be integral.

Every closed path has U_i=2^h_i y_i, with y_i positive odd integers and
actual target exponents f_i=e_i+h_(i+1)-h_i>=1. The sum is A. Composition
gives y_0=c*rho(f)/D, so D|c*rho(f).

Conversely, if D|c*rho(f), every rotated native phase is a positive odd
integer: the rotated numerator and c,D are odd, and the exact recurrence
propagates integrality, since D is coprime to six. The possible heights
are exactly h_i=d_i-min d+j, where j is an integer satisfying

    0<=j<=H-osc_e(f).

For every such choice, L_e U=c2^h and the positive inverse gives
x<=U<=2^H x. Hence every choice is a path and no additional interval
restriction removes it. Distinct choices of f and j give distinct paths;
the actual exponents and minimum height recover them from U. The number
for f is therefore max(0,H-osc_e(f)+1), proving the trace formula.

Write the prefix excess of each word as B(i)-i. It is nondecreasing from
zero to b. On any interval both excess increments lie in [0,b], whence
every difference of two d-values is in [-b,b]. Thus osc_e(f)<=b. Subtract
the formula at H=b-1 from that at H=b: each admitted f contributes one,
including osc_e(f)=b. Because D>0, b>=1, so both traces are defined.
Restricting the same bijection to binary f proves the binary identity.

The admission condition depends on c only through D/gcd(D,c). Accordingly
the normalized scalar trace cannot retain the reference phases. A marked
trace carrying extra source data is outside this conclusion, as is any
ordinary-only inequality not obtained from this count identity alone.

**Verification record.** Author-recorded proof, with no external premise.
The exact replay compares direct closed paths and complete positive-word
enumeration in ten configurations, including nonintegral rational reference
cycles and different forcing moduli. These finite tests support the
implementation; the bijection proves the all-parameter formula.
