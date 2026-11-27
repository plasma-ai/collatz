---
name: research/models_computation/native_quotient/_rational_window
desc: The modulo-35 native obstruction, finite rational-return certificates and exact short-clock scope of power-donor completeness.
tags: []
sources: []
created: 2026-10-28T17:30:31Z
updated: 2026-10-28T17:30:31Z
---

# research/models_computation/native_quotient/_rational_window

At rational source x=13/35 the period is OOOOEEEE and Y=x+10=363/35.
The odd-modulus quotient modulo 35, retaining e modulo 12 but allowing
free companion bits, first reaches its formal target in seven steps.
Its two paths have source `1111000` and companion `1001101` for
d=0 modulo 12, or `1011101` for d=11 modulo 12. Exact exponent
matching would require d=0 and d=-1 respectively.

Neither path has a native lift for any integer exponent d: the actual
initial companion 3^d*(363/35)-1 is even in the odd-denominator
2-adic rationals, whereas both proposed words begin odd. The repaired
decoder forces that bit instead of treating it as a free letter. This
is a universal parity obstruction to these two paths, not a separation
theorem for all offsets or all possible quotients.

For a genuine eight-step return, with companion odd count p and affine
constant K, the exact update is

\[
e'=e+p-4,\qquad
D'=\frac{3^pD+K-65\cdot3^{e'}}{256}.
\]

The existing `recursive_source_guards/evidence/util/window.py` and its
retained `window_inputs.json` supply complete native rational certificates
for d=-80,...,80. Eighteen of these offsets merge numerically, and
143 have disjoint eventual cycles. In particular d=-7 meets at clock
30 with defect -12, and d=55 at clock 486 with defect 60. These are
all-time conclusions for that finite rational palette. They do not
classify every integer d. Expanding a finite palette or checking a
bounded family of arithmetic quotients does not remove that gap.

## What the short positive window supplies

The author-recorded
[[theory/models_computation/source_elimination/L5513_odd_companion_window/_index|L5513 odd-companion theorem]]
applies to the unchanged original progression of L10051, with
W=floor(N/35). Its even-normalization exception remains part of the
interface. Suppose an eligible power endpoint 3^m-1, m>=1, meets
the source x_t after endpoint clock r. Replace it for this argument by
the odd original 2*3^(m-1)-1: its rank is 2^m and one O letter
reaches that endpoint. Its original clock is q=r+1.

If t+r+1<=W, L5513 forces q-t=1 because that odd original's
increment has 2-adic valuation 1. Thus r=t and the meeting is formal.
This explains why the all-offset formal floor in
[[theory/models_computation/source_elimination/L10052_binary_power_barrier/_index|L10052]]
also excludes these literal eligible meetings within this window.
It does not extend that conclusion to arbitrary independent clocks.

For a power original 2^m-1 still in its initial ascent, at clock s<m,
L5513 would instead require s-t=m, impossible whenever t+s<=W.
The reduction from a sufficiently short source clock to that joint
bound is elementary. Write the source as (3^o*3^A+C)/2^t and set
F=C+2^t. This F is nonzero: F=0 would send the formal integer -10
to -1; integral final value would force all letters native, contrary
to its actual cycle -10,-5,-7. Also |F|<11*3^t. Equality with a
pre-ascent power value yields

\[
F=3^s2^{m-s+t}-3^{A+o}.
\]

If A>t+3, the size bound forces s<A+o and v3(F)=s<t+3.
Consequently 2t+3<=W suffices for the joint window condition in the
large progression. This is only a local clock reduction. Broader
pre-ascent and asynchronous exclusions outside the stated window
remain unproved here; no unspecified transcendence estimate fills them.

The shared evidence's `rational` panel reconstructs the two spurious
paths and reruns the full existing window checker. Its inherited
certificates retain their author standing. Rational inputs diagnose
representation and native guards, while an original-priced payment
still requires the actual positive integer and all head clocks.
