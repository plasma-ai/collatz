---
name: theory/models_computation/burst_compression/L4465_no33_integer_separation/periodic_case
title: "Eventual periodicity is excluded"
desc: "One fixed ordinary integer cannot support infinite repetition of an expanding P5 word."
tags: []
sources: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# Eventual periodicity is excluded

***

For a nonempty word let a=3^N, b=2^L. Both branch multipliers exceed one,
so a>b. Its affine map is b u'=a u+E. The rational fixed address is

```text
u_*=-E/(a-b)=-(A-B)/(1-Q),     -1<=u_*<=1/11,
```

using A+11B=1-Q. If the word repeats q times on an ordinary integer source,

```text
b^q ((a-b)u_(qr)+E)=a^q ((a-b)u_0+E).
```

Since a and b are coprime, b^q divides the fixed integer
(a-b)u_0+E. Infinite repetition forces that integer to vanish, hence
u_0=u_*. This is impossible for a positive integer u_0>=1. After a finite
prefix the same argument applies to its ordinary integer endpoint. Thus no
positive integer P5 itinerary is eventually periodic.

For the 3x-1 sign reversal the fixed addresses change sign, and the interval
is [-1/11,1]. The all-depth-two word has u_*=1, the actual n=5 cycle.
This is the exact sign distinction; the positive cycle is not excluded.
The positive 5x+1 cycles do not have the P5 expanding multipliers: at n=1
the burst has (k,e)=(2,3), multiplier 25/32; at n=13 it is (3,4),
multiplier 125/128; at n=17 the two bursts have (2,2),(1,2), total
multiplier 125/128. The signed-budget theorem itself also respects these
controls and gives no divergence theorem.

The finite check enumerated all 8190 nonempty words through length 12,
verified the rational-address interval exactly, and checked the mirror
positive unit examples. It does not establish an aperiodic exclusion.
