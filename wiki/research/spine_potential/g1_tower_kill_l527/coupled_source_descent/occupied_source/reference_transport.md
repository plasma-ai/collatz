---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/reference_transport
desc: Fixed-bank exclusions and exact deferred denominators show why reference clearance cannot be assumed without loss.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/reference_transport

***

## The complete source and its rational reference

Use native Z=(a-2)x+c for (a,c)=(3,1),(3,-1),(5,1).
Fix the ordinary original n and Y=(a-2)n+c, with Y nonzero.
An original prefix of length t has s odds and carry C:

```text
Z_t = (a^s Y+C)/2^t.
```

Reverse an actual legal incoming word. After ell reverse letters
containing q odds, write Z_cut=lambda*Y+rho. The maps on the
reference are O:rho->2rho/a and E:rho->2rho-c. Thus

```text
lambda = 2^(ell-t)*a^(s-q),
den(rho) = 2^max(t-ell-v2(|Y|),0)
           *a^max(q-s-va(|Y|),0).
```

The denominator equality, not merely a divisibility bound, follows
because Z_cut is integral, so rho and lambda*Y have the same reduced
denominator. This is
[[theory/g1_tower/L3920_deferred_reference_conductor/_index|L3920]].
After q>s+va(|Y|), the odd denominator is permanent and increases
at every subsequent odd inverse. The actual state can remain integral.
Requiring the reference to remain integral would discard such heads.

At Y=0 this valuation formula is not applied. The signed fixed point
x=1 remains admissible; the algebra does not delete it.

## A fixed-bank obstruction at every incoming clock

The
[[theory/g1_tower/L3919_finite_prefix_signed_boundary_compiler/_index|finite-prefix compiler]]
constructs paid ordinary extensions. It does not claim that its
fixed M=30 bank works for each original source.

For n=159, the prefix 111110 ends at y=607, with t=6,s=5,C=32.
The M=30 bank is

```text
b30 = 64*(607+1)-30 = 38882 = 3^5*160+2.
```

Its word 01010000 reaches T^8(159)=1367. Every source 1,...,158
reaches the 1-2 cycle, and the maximum of the union of their entire
orbits is 4616. Therefore no smaller source reaches b30 at any
clock. No choice of terminal mixed word above that fixed bank
can descend 159.

The M=3 bank b3=4*(607+1)-3=2429 does carry a useful head.
Source 27 reaches it at clock 38 by the literal word

```text
11011111010110111011110100111011011111
```

and its suffix 100 reaches 911=T^7(159) at clock 41.
But even one forced inverse E moves the bank to 4858, above the
complete smaller-source maximum 4616. In the initialization
b3=(3^5/16)*160-1, four E steps would clear the dyadic coefficient.
Even the first of those steps already loses every smaller donor.
Hence binary padding is not an innocuous normalization of all heads.

For n=871, the prefix 1110 ends at y=1471, with t=4,s=3,C=8.
Its b30=94178 and b3=5885 are both absent from the entire union of
the orbits of sources 1,...,870. Those orbits reach the 1-2 cycle,
and their maximum is 125252. Their exclusion of 94178 uses actual
membership, not the maximum alone. The same union excludes the
early endpoint 8383=T^11(871), while the later endpoint
797=T^35(871) is reached by source 531 through the one-letter word 1.

The evidence also enumerates every minimal-period integer-reference
transport choice j in{0,...,5} at each old ternary reserve step.
There are 32 paths for source 159 and 8 for source 871.
Their final exponent ranges are respectively 9..23 and 7..15,
and their positive reference ranges are 1..64277 and 1..565.
Every path leads back to the same excluded b30. Larger padding
choices cannot evade that fixed-bank all-clock exclusion.
This finite test does not refute the varying-source CRT theorem.

## What preserving the reference recovers

For the complete 159/27 merger, use

```text
w = 111110111110
v = 1101111101011011101111010011101101111110011110
T^12(159) = T^46(27) = 2308,
lambda = 2^34/3^23.
```

The following states occur while reversing v:

| Reverse length ell | Reverse odds q | Actual x | lambda | Native rho |
| --- | --- | --- | --- | --- |
| 13 | 10 | 319 | 2 | 0 |
| 15 | 11 | 425 | 8/3 | -2/3 |
| 46 | 33 | 27 | 2^34/3^23 | -112770062284/3^23 |

The reference becomes nonintegral immediately after the matching cut,
while every actual state stays integral and the final source is paid.

For 871/531 at endpoint 797, the original word is
11101111110111111010001011011000100, with t=35,s=22;
the incoming word is 1. Here
lambda=3^21/2^34 and rho=2282801609/2^31.
The dyadic denominator survives legally because v2(872)=3.
Both excess-odd and odd-deficit heads therefore require the full
denominator interface.

## Why an integral reference is too restrictive after reserve exhaustion

For the positive map, suppose a compiled unshifted state is
X=2^L*(n+1)+p, with L>=0 and p a positive integer.
If the same reverse tail keeps both actual and reference states
positive integers, and has m letters with q odds, their difference
is 2^(L+m)*(n+1)/3^q. Hence q<=r=v3(n+1). The final actual
source is strictly greater than

```text
2^L*(2/3)^r*(n+1).
```

This follows from m>=q and positivity of the reference.
When 2^L*(2/3)^r>=1, this channel cannot pay. In particular L>=r
suffices. This is a theorem about the common integral-reference tail;
it is not a bound on actual integral tails with rational references.

The signed cycle 5,7,10 gives, after one reversed cycle, Y=4,
lambda=8/9 and rho=4/9. The quinary cycle through 13 with word
1110000 gives Y=40, lambda=128/125 and rho=-24/25.
They satisfy the same denominator identity without descending their
cycle. The seed-seven expression 9*(7-7)/4096 stays zero.
The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/evidence/_index|exact checker]] replays all of these
words and entire finite smaller-source intervals.
