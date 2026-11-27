---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/source_meetings/prefix_tests
title: Copying prefixes and enumerating final scales
desc: An exact ternary divisibility guard limits identical incoming prefixes; direct final-scale enumeration recovers omitted entries without supplying the missing complete-price gain.
tags: []
sources: []
created: 2026-10-29T01:18:23Z
updated: 2026-10-29T01:18:23Z
---

# Copying prefixes and enumerating final scales

***

## Identical words preserve price only when they exist

For an actual incoming odd-state word W(n)=(3^k*n+B)/2^L=x, copying W
onto positive odd y requires

    m=n-2^L*(x-y)/3^k.

[[theory/g2_divergence/L4735_full_price_first_meetings/_index|L4735]]
proves that this is literal and positive exactly when the divisibility
guard 3^k divides x-y holds, and that both incoming prices then cancel.
For y<x the positive source additionally requires n>2^L. Equivalently,
a paid source m and original n both below U must differ before L shared
parity bits whenever 2^L>=U, since 2^L divides m-n.

For the known x=36v+31 and y=32v+27 pair, x-y=4(v+1). The three
complete original entries have k=5,12,3 respectively but v3(x-y)=0.
At a later normalized head, the preceding digit satisfies

    128(v'+1)=243v+234+epsilon,
    v3(v'+1)=2 for epsilon=0 and 0 for epsilon=1.

Hence this pair cannot copy arbitrarily many incoming odd steps. All
72 later heads in the three fixtures satisfy that exact valuation.

For the mixed affine source rewrite H(z)=(512z-441)/729, conjugating
by the same incoming word gives

    W^(-1) H W(n)=[512*3^k*n-217B-441*2^L]/(729*3^k).

For k>=1 the deposit B is a unit modulo three, making the numerator a
unit modulo three. This copied word never exists. All 1013 words of
length at most nine containing an odd step check the guard. The
original family is itself divisible by three, whereas a trajectory
after an odd step never is. This failure is specific to that family.

The unit-source pair 1567/703 has difference 864=2^5*3^3. It admits
three common incoming words, with pairs

    2089/937 via 10,
    2785/1249 via 1010,
    3713/1665 via 101010.

Each retains full ratio 3^43/2^67; the next residues modulo three differ.
Their incoming prices are (3/4)^k, so these examples do not model a
minimum's expanding past. They do show that the nonunit obstruction
cannot be extended to all paid pairs. The separate bit-length test
replays 8191 actual prefixes with n odd below 1024 and length at most
24, checking the negative source n-2^L and endpoint x-3^k.

## The unchanged complete fixtures

Let K count retained GE blocks and v the normalized head parameter.
The exact inputs are constants in the evidence helpers and in the
paired-supplier evidence. The original sources, entry exponents, prices
and complete times to the first 1 are:

| K | Original n | Entry odd exponents | P_entry | Odd / shortcut steps to 1 |
| ---: | --- | --- | --- | --- |
| 12 | 27692856713848722376095 | (1,1,1,1,2) | 243/64 | 291 / 536 |
| 24 | 89355408946542630272314463647019585568685167 | (1,1,1,2,1,2,1,2,1,1,1,2) | 531441/65536 | 668 / 1205 |
| 36 | 3716781925285471451377578419896532615307072517619874531207419559079 | (1,1,2) | 27/16 | 837 / 1548 |

The head-only shortcut times are 530,1189,1544. The inherited local
predecessors occur at original odd clocks 3,10,1. Their full prices
relative to the original are 8/27,8192/59049,2/3. All six retained
suffix lengths per fixture give the same ratio, for all 18 witnesses.
These are convergent complete histories, not infinite counterexamples.

## A derived real-interval source operation

For head x and its entire original price P, a hypothetical infinite GE
future gives

    L=(x+251/115)/P < Lambda(n) < U=(x+287/115)/P.

For a positive divergent odd source m, its forcing surplus S(m)>1:
S=sum_(i>=0)2^A_i/3^(i+1)>=1 since A_i>=i, with equality only for an
impossible infinite all-one positive ordinary tape. If a paid competitor
has ratio R>1 and S(m)<=B, then

    L/R-B <= m < U/R-1.

This supplies a finite ordinary-source list for specified R and B,
without proving that a required R,B or meeting exists. With B=16,
1<=h<=16,0<=d<=25 and R=3^h/2^d>1, 224 prices give respectively
1674,1690,1687 distinct odd candidates. Allowing -16<=h<=16 and
-25<=d<=25 gives 841 prices and 6281,6324,6305 candidates. No candidate
meets its unchanged original by the retained GE exit within 1024
competitor shortcut steps. In each bank the first two sets reach 1;
1337 and 3864 candidates respectively in the third remain unclassified
at the competitor horizon. Both banks recover 5151 against the entire
7335 entry with its full gain 729/512. These finite tests leave forcing,
price and meeting-time bounds open.

## Complete bounded final-scale enumeration

For a fixed J-block GE future from x, the
[[theory/g2_divergence/L4730_ge_inverse_entry_factorization/_index|equal-odd factorization]]
gives y=2^s*x+d, s>=0, 0<=d<2^s*287/115, with d even if s=0 and
odd otherwise. For a fixed final cap S, enumerate this finite list and
replay each actual y for 5J odd steps, testing the final endpoint and
total halving count 7J+s. This enumerates every bounded-final-scale
entry without any intermediate-scale restriction.

The scale-zero entry is rigid. If D denotes the normalized affine
deposit, D(competitor)>=1-(2/3)^(5J), and for J>=1

    d=D(original)-D(competitor)
      <287/115-1+(2/3)^5<2.

Since d is nonnegative and even, d=0. J=0 is the identity separately.
Every distinct entry therefore has s>=1.

At S=10 there are 2555 candidates for each fixture. The exact counts are:

| K | All final-scale entries | Intermediate cap 10 | Additional entries |
| ---: | ---: | ---: | ---: |
| 12 | 157 | 143 | 14 |
| 24 | 165 | 145 | 20 |
| 36 | 157 | 145 | 12 |

The 46 additional entries reach intermediate scale 11 or 12. The
explicit (s,d)=(10,1175) entry occurs in all three, meeting at odd clock
six with exponents (1,1,11,1,1,3). It refutes identifying the two
finite domains; the intermediate-cap computation retains its own scope.

Each additional entry fails both a 48-odd-step greedy extension and the
complete earlier-prefix search through 24 odd steps that could exceed
2^s*P_entry. The latter has no separate individual-exponent cutoff:
3^24/2^A>2^s*P_entry supplies the total halving budget, with exponent-one
room reserved for every remaining odd step. The searches visit 44,44,61
nodes respectively. All retained paths are replayed with exact valuations.
Scales above ten, longer earlier prefixes and later original futures
remain outside this negative conclusion.

## Remaining construction

A long identical prefix is obstructed, but an early deviation with an
arbitrarily long different competitor word is not. Deriving such a
source at the actual n, together with a provably paid first meeting,
remains the open input. The finite final-scale correction and interval
banks do not imply that this input is false.
