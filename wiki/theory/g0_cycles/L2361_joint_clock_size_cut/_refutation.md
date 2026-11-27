---
name: theory/g0_cycles/L2361_joint_clock_size_cut/_refutation
desc: "A prime height-49 divisor passes the joint square clock while exceeding the proposed size cut."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/g0_cycles/L2361_joint_clock_size_cut/_refutation

***

**Verification record.** Author-recorded exact counterexample; no ordinary source is claimed.



The uniform implication

    d|2^H-1 and -1 in <4,9> modulo d
      => d^64 <= 2^(50H+35)

is false. The exact witness is

    H=49, d=4432676798593, (2^49-1)/d=127, ord_d(2)=49.

The integer d is prime (checked by complete trial division). The joint
clock holds with

    b0=4432676798592, n0=554084599824,
    4^b0+9^n0=0 modulo d.

Yet d^64>2^(50*49+35). This is only an arithmetic counterexample to
the proposed implication, not an excursion or an ordinary source.

Adding the nontrivial sum divisor 43 and full joint binary order does
not repair that implication. Let

    n=562950507505783824,
    b=900720812009254138,
    s=1125899906842625.

Then n is an odd multiple of n0, b is a multiple of 98,

    3^(2n)=-1 and 2^b=1 modulo d,
    3^n=2^b=1 modulo 43,
    ord_43(2)=14, lcm(14,49)=98=2H,
    (8/5)n<=b<2n, b>=n+Hs, s>2^(H+1).

Therefore with t=2n,a=2b the two coarse conductor guards, positive
conductor sign, the nontrivial sum exponent clock and the relevant scalar
high-column budget are compatible. No word-produced unsigned or signed
numerator has been supplied; no ordinary rows, primitivity or leastness
are inferred. The example does not refute a source-conditioned repair.
