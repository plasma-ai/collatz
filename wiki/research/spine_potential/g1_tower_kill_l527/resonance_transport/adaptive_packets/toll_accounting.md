---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/toll_accounting
desc: "The exact staircase and shallow-toll charges, the failure of a uniform rebased height bound, and repeated-block compression with every denominator paid."
tags: []
sources: []
created: 2026-10-26T20:40:00Z
updated: 2026-10-26T22:23:00Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/toll_accounting

***

## The staircase does not remove the bank charge

For shortcut T, put y_t=x_t+1 and let O_t count preceding odd steps.
The exact finite identity is

```
Y_n=2^n*y_n/3^O_n=y_0+sum_(t<n, x_t even) 2^t/3^O_t. (1)
```

Y_n tends to zero 2-adically, giving y_0 equal to the negative of
the infinite series there. Its exact real product is

```
Y_n/y_0=product_(t<n, x_t even)(1+1/y_t).
```

Finite real convergence is equivalent to summability of 1/y_t along
the even steps. For a divergent positive integer orbit that
summability follows from the distinct-prefix reciprocal bound proved
in the
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/real_carry|real-carry
calculation]]. Its positive finite real limit differs from its zero
2-adic limit. Convergence does not remove the real boundary term or
provide a signed-support supplier. No actual divergent orbit is asserted.

An even block of length g beginning at time f contributes
2^f*(2^g-1)/3^O. After clearing the final ternary denominator, its
dyadic clock f increases and ternary clock e decreases, with
Delta(f+e)=g between successive blocks. The outside factor 2^g-1
must be retained. A sum whose every dyadic clock is distinct has
valuation equal to the least clock; the marked bank shares that
least clock with the first toll in the actual anchored identity.
Removing it from the staircase definition removes the resonance.

## Shallow stretches retain a real logarithmic charge

For selected stretches with lengths G_i and tolls A_i, the exact
excess is

```
K-sum_i log2(A_i)=F-sum_i log2(A_i/2^G_i).             (2)
```

The second sum is not uniformly O(r) over finite actual chains with
r stretches. The word 0(110)^n has

```
G=1+3n, o=2n, A=9^(n+1)-8^(n+1),
A/2^G=4*((9/8)^(n+1)-1).
```

The y-map of 110 is (9y+4)/8, which proves these formulas by
induction. Positive integer realizers with endpoint depths four are
checked at n=0,1,4,16,64. They are finite stretch tests, not claimed
late pd selections. The pd estimate bounds the charge using stretch
length; it does not license replacing (2) by F+O(r). The conditional
closure in [[research/spine_potential/g1_tower_kill_l527/resonance_transport/arithmetic_budget|the
arithmetic budget]] keeps the correct charge.

## Fixed windows leave a rebased height term

For r fixed and H arbitrarily large, the positive odd integers

```
M_j=9^j*8^(r-j)*2^H-1, 0<=j<=r,
8M_(j+1)=9M_j+1
```

give actual depth-two, gap-one resets. Their later depth mass is 2r,
while log2(M_0)=3r+H+o(1). Thus a bound on bank height by window
depth mass plus a bank-independent O(r) error is false. A bound
depending on the fixed initial integer, or on H1, remains unknown.

Finite rising-depth realizers d_i=3+i of lengths R=8,16,32,64 give,
at the middle bank and for the next three depths, respectively

| R | floor(log2 M_middle) | Next three depths summed |
| ---: | ---: | ---: |
| 8 | 71 | 27 |
| 16 | 215 | 39 |
| 32 | 719 | 63 |
| 64 | 2618 | 111 |

These exact changing realizers exhibit the unpaid height term; they
refute no fixed-integer H1 estimate. Repeated fixed-dimensional
applications of Evertse do not automatically cancel that term.

## Repeated blocks and the joining cost

A reset block returning to depth h has 2^k M'=3^d M+t. Write
F=3^d-2^k. For r repetitions its toll is
E_r=t*(3^(dr)-2^(kr))/F. At a terminal pole, put
C=3^h E_r+2^(kr). Then

```
F*C=t*3^(dr+h)+(F-3^h*t)*2^(kr).                     (3)
```

Together with the bank this is a three-coordinate identity. All
outside factors are charged:
P=|F|*out(t)*out(F-3^h*t). When its clocks and subsums are valid,
the relative gain is r*(k-kappa*d)-lambda*log2(P).
The tested repeated blocks have fixed P: 84065 for the block 2,3;
24598567483 for 4,1,2,1 with gaps 1,2,1,1; and
1279161817488415075 for 2,3,4,5. At lambda=3/2,kappa=1/2,
positive gain is checked respectively at r=6,6,10. These
bounded-depth repeated words are finite controls, not H1 orbits.

For varying blocks (d_i,k_i,t_i), put
r_i=t_i/(3^d_i-2^k_i) and
Z_i=3^(sum_(j>=i)d_j)*2^(sum_(j<i)k_j). Summation by parts gives

```
E=r_0*Z_0-r_(s-1)*Z_s+sum_(1<=i<s)(r_i-r_(i-1))*Z_i. (4)
```

Clearing the least common multiple H of the reduced denominators is
exact, but H and every repeated coefficient factor are paid. All
64 contiguous partitions across the eight fixture words are tested.
On depths 3,3,2,2 with unit gaps the four products are
1286051305,50400493,481480933,9129329; all lose relative quality.
The direct P=11 support succeeds. Thus even the best tested block
partition is not a universal saving rule.

For the same depths with gaps 2,3,1 the ratios are -3/5,-7/5,1.
With H=5 one gets

```
5*3^10*M-3^11-2^7*3^7+2^12*3^5-5*2^16=5*2^(L+13).
```

Its product P=25 and envelope 11 give positive gain because
25^3<2^17. It violates the strict bank-exponent clock 10, but fits
[[theory/g1_tower/L3532_envelope_signed_packets/_index|L3532's charged
envelope]]. A simpler correction support
42113=1+2^7*3^2+5*2^13 has P=5 and strict envelope 10.
Additional finite repairs are

```
4581091=3^13+2^12*3^6+49*2^4,
77285=-3^3-2^9*3^2+5*2^14.
```

They give positive gain on the alternating and shallow-burst fixtures,
respectively, since 49^3<2^24 and 5^3<2^18. Every coefficient
and sign is retained. Direct replacement can find identities missed
by common-denominator joining; no bound on its accumulated cost
along an H1 orbit follows from these examples.
