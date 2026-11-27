---
name: research/models_computation/native_seam_return/source_decoder
title: "Source-closed numerator decoding and its height obstruction"
desc: "A unique word-peeling algorithm, its exact return semantics and matched-width height witnesses."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# Source-closed numerator decoding and its height obstruction

***

Use the cycle notation in
[[research/models_computation/native_seam_return/local_preliminaries|the local arithmetic]].
The native branch of
[[theory/models_computation/L8000_native_binary_neighbor_branch/_index|L8000]]
gives the anchor x_*=(x_0+c)/2^v. Source closure implies

\[
S_*=(S+D)/2^v\in\mathbb Z,\qquad Dx_*=cS_*.
\]

For an ordinary source, D divides S_* automatically. This is a genuine
integer use, but admissible word representation remains a separate question.
All arguments and tests on this page are author-recorded.

## Exact unique decoder

Given odd S_*, n,E and m, set N=S_*. For r=n-1,n-2,...,1 require
N>m^r, set a'=v2(N-m^r) and replace N by (N-m^r)/2^{a'}. At the end
require N=1 and the sum of the exponents used to be less than E; choose the
last exponent as E minus that sum. Failure is exactly a nonpositive leading
remainder, a last coefficient other than one, or a nonpositive final exponent.

This is unique because an admissible numerator has the form
N=m^r+2^{a'}N_tail with N_tail odd. A successful decoder gives a positive
native cycle at x_*: each phase numerator and the denominator are odd, so
the positive word exponents are its exact valuations. Conversely an actual
n-step return at x_* of total exponent E has this same numerator and is
recovered by the peeling. Thus the algorithm decides this specified native
return; it does not prove its existence from the original source closure.

For an ordinary nonterminal 3x+1 source, E<2n. Consequently any decoded
ordinary cycle of the same n,E is nonterminal, since a terminal presentation
would have all exponents 2. Full cycle height still needs a separate bound.
To match the family endpoint, one additionally requires a'_n>=a_n+v.
Then its parameter is p=2^{a'_n-a_n-v}s_*, rather than s_* itself.
Family membership is not membership in the cycle.

Closure at every source rotation gives no independent divisor condition:
2^{a_{i+1}}S_{i+1}=mS_i+D. Since D is odd, D|S_i propagates around
the cycle. The actual positive integer quotients and inequalities between
them can contain information, but repeating the divisibility does not add it.

## Height counterexamples and controls

The source at 33 in the production-five cycle has word (1,5,1), S=99,D=3
and v=1. Its target numerator 51 decodes to (1,3,3) at 17. The widths
match, and whole maximum falls from 416 to 216. The least production-five
cycle at 17 has no such successful neighbor decoder at any phase. The signed
controls and the named 19/5,23/5,5/7 controls fail target decoding. Repeated
terminal words decode their old terminal cycle, with equal height and the
wrong family width for this renewal.

A complete finite word test uses 2<=n<=7, n<=E<=2n, 2^E>3^n and all
positive compositions of E into n parts. Among 4247 words there are 66
successful target decodings, 60 to a different cycle; 16 of those 60 match
the family width. These counts concern rational words, not unknown ordinary
nonterminal source cycles. The decisive witnesses are:

| Source word and anchor | Decoded word and anchor | Whole maxima |
|---|---|---|
| (1,2,1,4), 17/35 | (1,1,1,5), 13/35 | 272/35 to 416/35 |
| (1,2,1,2,3,2), 1469/1319 | (1,1,1,1,2,5), 697/1319 | 14444/1319 to 27980/1319 |
| (1,2,1,1,1,5,2), 4823/6005 | (1,1,2,1,1,2,5), 2707/6005 | 141728/6005 to 107492/6005 |

The first lacks the width match; the last two have it. Thus anchor decrease
and matching widths do not imply whole-height decrease, even for coefficient
three and positive offset. The rational examples do not refute an integer-only
selector. The complete original word test and these exact witnesses are
rerunnable; an expanded trajectory census is not used.

## Available coefficient-three structure

For m=3,c=1, let A_j=a_1+...+a_j. Then v=v2(x_0+1) is one plus the
initial run length of exponent 1: along such an edge x_next+1=3(x+1)/2,
and the next exponent at least 2 forces x=1 modulo 4. Telescoping the first
v terms gives

\[
S_*=2^{E-v}-3^{n-v}
 +\sum_{j=v}^{n-1}3^{n-1-j}2^{A_j-v}.
\]

The negative term is explicit; there is no general admissible normalization
of it here. Rewriting this identity does not force the decoder to succeed.
Incoming exponent a_n must be even for success: if it is odd, x_0=2
modulo 3 and x_* is divisible by 3, impossible on a native cycle. If the
target exists, a'_n=v-1 modulo 2. Therefore a width-matched difference
a'_n-a_n-v is positive and odd, the obstruction used in
[[theory/models_computation/L8001_matched_family_renewal_obstruction/_index|L8001]].

The most direct phase selector fails exactly. Let X>1 be the maximum odd
label of a positive 3x+1 cycle. Its incoming exponent is 1: an incoming
exponent at least 2 would give a predecessor (2^aX-1)/3>X. Its outgoing
exponent is at least 2, giving v2(X+1)=1. The incoming equation gives
X=2 modulo 3, so (X+1)/2 is divisible by 3 and cannot be any native cycle
point. This excludes normalization at the maximum even with changed type.
The first test at 49/5,37/5,11/7,7,91 gives neighbors
27/5,21/5,9/7,3,45, with the last two from the signed control analogue.

The missing implication is a source-dependent choice of a different phase or
a different word transformation which supplies an admissible integer cycle and
its strictly smaller whole maximum. The numerator identity and exact decoder
specify the test but do not supply that implication.
