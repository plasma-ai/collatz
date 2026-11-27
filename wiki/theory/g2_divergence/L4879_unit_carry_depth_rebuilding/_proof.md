---
name: theory/g2_divergence/L4879_unit_carry_depth_rebuilding/_proof
title: "Unit-carry rebuilding — exact ordinary witnesses"
desc: "Frozen connecting words, whole-original floor and inverse checks, and a zero-lift entry after the original's last binary digit."
tags: []
sources: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:20:00Z
---

# Unit-carry rebuilding — exact ordinary witnesses

***

## A local valuation drop does not propagate

For p=3^max(a,0), q=3^max(-a,0) and b=c-q+p, an output bit e
forces f=(b+e) mod 2. The exact integer recurrence is

    a'=a+f-e,    k=f+min(a,0)-min(a',0),
    b'=(3^k b+q'f-p'e)/2,    c'=b'+q'-p'.

At a=1,c=-2^j, an actual Y-run longer than j gives input 1^j0
over the next j+1 output ones. It ends at
(a,c)=(0,(1-3^j)/2). For odd j the latter carry has valuation zero.
For even j its valuation is 1+v2(j): factor 3^j-1=(9^(j/2)-1)
and use v2(9^m-1)=3+v2(m). The latter identity follows by factoring
out the odd part of m and repeatedly using
v2(z^2-1)=v2(z-1)+1 for z=9^(2^r), since z+1 has valuation one.

Nevertheless the exact following connectors rebuild a larger entry,
always inside 0<=a<=2:

| Entry depth | Output burst | Output connector | Input connector | Next depth |
| --- | --- | --- | --- | --- |
| 2 | 111 | 1100101011 | 1111011010 | 4 |
| 4 | 11111 | 011011011101011011 | 011101110111011110 | 8 |
| 8 | 111111111 | 000000111100111111110101110101110 | 000011110110101111111011100110110 | 12 |

The initial output 0011 sends (a,c)=(1,0) to (1,-4).
Prepend one common odd guard, concatenate that initial word and the
three rows, then append thirteen ones. This is the 96-letter word

```text
100111111100101011111110110110111010110111111111110000001111001111111101011101011101111111111111
```

## One ordinary realization, with full prefixes

For a binary output word w of length L and weight s, define its
affine constant A by A_0=0 and
A_(t+1)=3^e_t A_t+e_t 2^t. Then its ordinary source residue is
h=-A_L 3^(-s) modulo 2^L. The stated word gives the original
residue r=2h+1=110626555824265715710498121723 modulo 2^97.
Fix once and for all

    n=r+2^97=269082880852794390897586022395.

All subsequent comparisons use this n and its same h=(n-1)/2.
Direct replay gives:

| Pair clock t | a | c | v2(X+1) | v2(Y+1) |
| --- | --- | --- | --- | --- |
| 5 | 1 | -4 | 2 | 5 |
| 18 | 1 | -16 | 4 | 5 |
| 41 | 1 | -256 | 8 | 9 |
| 83 | 1 | -4096 | 12 | 15 |

The exact values of X,Y,P=3^s_n(t+1),Q=3^s_h(t) and the least
original residue at each row are retained in the
[[theory/g2_divergence/L4879_unit_carry_depth_rebuilding/evidence/_index|witness data]].
The replay checks every intervening parity, the full powers P,Q,
0<=a<=2 through pair clock 96, and T^j(n)>=n for 0<=j<=97.
Also n is 3 modulo 4, is not 2 modulo 3, and v2(n+1)=2.
The depth-12 row therefore exceeds v2(n+1)+2K=6 at displayed K=2.

There is a further finite inverse-minimum check. For any displayed
positive input x put v=v3(x+1). Its consecutive odd inverse ancestors
are 2^r(x+1)/3^r-1 for 0<=r<=v. They decrease with r, so their
minimum is 2^v(x+1)/3^v-1. The replay checks that this minimum
is at least n at every original time 0 through 97. It does not check
all possible mixed inverse chains or assert full common-future minimality.

Following the actual pair reaches a repeated triple (X,Y,a): there
are 741 transient triples and a two-state periodic tail. Both positive
coordinates reach the usual cycle. On that certified complete history,
the maximum of |qX-pY|/(n3^|a|) is

    119574/53816576170558878179517204479 < 1.

Thus this witness does not contradict the all-clock normalized price.
The repetition is checked directly, not inferred from a general
termination conjecture.

## No unread source bit is needed for an entry

For the separate fixed original n=5535, direct iteration to pair
clock 16 gives

    X=22447,    Y=2495,    a=2,    c=-16.

The remaining input and output odd runs have lengths four and six.
The original is 13 bits long. At pair clock t the source cylinder
fixes n modulo 2^(t+1), so before this entry every further source
lift already has digit zero. The preceding lag has |a|<=3 and
every original input through time 23, the end of this companion run,
is at least 5535. The same consecutive-odd inverse-minimum check
also passes through that time. Its complete replay reaches the usual
positive cycle.

This disproves a requirement for a new nonzero high source bit at
each such entry. It leaves open estimates depending on the whole
fixed n, including payment along quiet cuts.

## Integrality and controls

The residue formula chooses a single ordinary source before any replay.
No source is changed between the four displayed entries. All signs,
prefix multipliers and boundary values remain actual. The finite floor
checks are necessary conditions only; these convergent controls are
not hypothetical divergent H2 histories.

The signed local maps retain the 3x-1 shadow cycle -9,-4,-6, whose
images under V->1-V are 10,5,7. The conditional transport argument
requires bounded interruption count rather than claiming that this
cycle disappears. For 5x+1 the growth discount needed for the related
quiet-cut consumer fails. No rigidity statement or these finite ternary
controls asserts quinary convergence.
