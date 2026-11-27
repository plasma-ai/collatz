---
name: theory/models_computation/burst_compression/L4465_no33_integer_separation/cylinders
title: "Exact cylinders and the remaining aperiodic question"
desc: "Finite least-source minima are exact, but their required unboundedness remains unproved."
tags: []
sources: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# Exact cylinders and the remaining aperiodic question

***

For a finite depth word w, retain E(w), L(w), N(w). Its exact positive odd
integer cylinder, including an odd final u, is

```text
u_0 = (2^L-E) (3^N)^(-1) mod 2^(L+1).
```

The displayed representative is positive and odd. It is the least positive
ordinary source of that cylinder. For words of length r having no adjacent
3's, let M(r) be the minimum of these representatives. All intermediate
bursts of every retained minimizing witness are checked in the original
3x+1 map.

The final congruence also proves the intermediate conditions. Reducing it
modulo each prefix power of two removes all later deposits; the remaining
power of three is a unit, so every intermediate u is integral. Integrality
of the next step forces each preceding u to be odd, and the extra final
bit forces the last one to be odd. In the depth-two branch an odd output
requires u=15 modulo 16, whence v2(3u-1)=2. In the depth-three branch it
requires u=3 modulo 32, whence v2(3u-1)=3. Finally
2z_next=3^k v+1 with z_next even forces v2(3^k v-1)=1.
Thus the cylinder gives exactly the stated odd depths and complete even
tails, not just the terminal affine identity.

The exact enumeration through r=24 checked 317808 nonempty words. Selected
values are

```text
r       M(r)
1       3
6       131071
12      5472971007
15      875343788259
16      875343788259
18      280536334800415
24      10213679725898661603.
```

The equal values at 15 and 16 refute any universal strict one-step growth
assertion M(r+1)>=c M(r), c>1. They do not refute a growth assertion after
an unspecified larger transient, or at a longer fixed step. A test could seek an arithmetic certificate for growth after a fixed number
of cylinder refinements, retaining the integer quotient as well as the
residue. Counting cylinders or their density supplies no such certificate.

M(r) is nondecreasing. M(r)->infinity is equivalent to exclusion of every
positive integer infinite no-33 P5 itinerary: if M stays bounded, the
decreasing nonempty finite sets of sources below its bound have a common
ordinary integer source. Conversely an infinite source bounds every M(r).
This asymptotic is open. It is a restricted integer-exclusion problem, not
a strictly weaker established keystone for L528. Even proving it would
leave other P5 words and general H2 coverage open. The finite table is a
first test of the remaining arithmetic problem, not evidence for a claimed
infinite conclusion.
