---
name: theory/models_computation/L11879_centred_nine_eighths_band/_proof
desc: "Every nonzero real geometric progression of ratio 9/8 leaves the closed centred band of radius 9/145. Argument."
tags: []
sources: []
created: 2026-10-29T16:59:40Z
updated: 2026-11-26T21:53:56Z
---

# theory/models_computation/L11879_centred_nine_eighths_band/_proof

***

Put r=9/8 and L=18/145. Suppose instead that the nearest-integer distance
is at most L/2 for every n. Write
x_n=floor(xi*r^n+L/2), y_n=xi*r^n+L/2-x_n in[0,L], and
s_n=8x_(n+1)-9x_n. Then

    9y_n-8y_(n+1)=s_n+L/2.

The integer s_n belongs to{-1,0,1}, since its absolute value is at most
17L/2=153/145<2. A zero letter is available only on[L/18,17L/18].
After a1 the next y is in[0,1/145]; after a-1 it is in[17/145,L].
A1 can therefore be followed only by-1 or a zero at the endpoint1/145.
In the latter case the entire subsequent path is forced:

    L --1--> 1/145 --0--> 0 --(-1)--> 17/145 --0--> L.

The reflected case has the same four-cycle. Otherwise the nonzero letters
alternate. Initial zeros are unrestricted. Every infinite admissible word
s is consequently eventually periodic, including the all-zero word.

Suppose its eventual period is t from n_0. Subtract the recurrences at
indices differing by t. For d_n=x_(n+t)-x_n one gets8d_(n+1)=9d_n for
all n>=n_0, hence d_(n_0+k)=(9/8)^k d_(n_0). All these are integers, so
8^k divides the fixed integer d_(n_0) for every k. It vanishes. Thus x_n
is eventually periodic and bounded, contrary to |xi*r^n| tending to infinity.
Replacing xi by xi*r^a proves the statement after every starting index.

The same domain argument below L shows eventual alternation without the
four-cycle. This closed-boundary result is not a stronger numerical limsup
constant. No claim of priority or of optimality is made. At the E9
width2/9 all
formal binary tapes remain admissible; this theorem does not exclude an
actual E9 orbit or establish low complexity at that larger width.


## Verification record

Author-recorded argument only. The retained executable evidence checks the stated finite fixtures; no independent or formal verification is claimed.
