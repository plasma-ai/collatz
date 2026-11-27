---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/finite_controls
desc: Exact finite merger words, occupied-guard failures, branching returns and declared ramp/burst tests.
tags: []
sources: []
created: 2026-10-28T01:15:06Z
updated: 2026-10-28T01:15:06Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/finite_controls

***

These are finite ordinary integer controls for the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/_index|fixed-source sketch]]. All are recomputed by the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/evidence/_index|shared evidence]], with no convergence oracle or cached certificate.

## Large paid entries after the original cell becomes zero

For p=1^D0, L3913 gives bank 2^(D+2)Y+2 through
W=1^D0 1^E0 1^F0. The incoming word is

```text
v=1^K (10)^D 100 1^E00 1^(F-1)0,
Y=2^D*(2^(E+1)*q-1)/3^D,
U=2^K*(2^(D+2)*Y+2)/3^K.
```

The following exact inputs give positive integers u=U-1<n=Y-1:

| D | E | F | q | K | Bits of n | First original entry clock | Donor clock | Full price |
|---|---|---|---|---|---|---|---|---|
| 2 | 24351 | 3 | 13 | 7 | 24355 | 24356 | 24367 | 2048/2187 |
| 3 | 45065 | 3 | 37 | 9 | 45070 | 45071 | 45085 | 16384/19683 |

Both displayed original prefixes stay at least n. The first intersection
of the two displayed arcs has n<2^t. If x is the original point just
before it, the donor's preceding maximum is exactly 6x+2. This attains
L3912's relevant bound while retaining strict full price. The base-two
integer logarithms of entry value divided by n are 14244 and 26361.
Only the displayed finite arcs are asserted; their later behavior is unused.

The checker also tests all 142 prefixes p of lengths 3 through 11
that start in 1, end in 0, contain no 00 and have at least two ones.
It verifies the whole affine transport identity. Ten further symbolic
extensions use the first one through five ramp blocks 1^(j+3)0,
or the first one through five burst blocks 1^(j+4)010, starting j=0.
Exact exponent congruences force final depth F=7 and the whole
source-plus-head conductor. Their huge sources remain exact formulas;
they are not alleged to lie on one infinite orbit.

## Fixed original guards and all matching cuts

At n=871, transport through p=1110 gives j=5,b=2 and
B=32*872+2=27906 with v3(B)=1. Nine pure odd inverses would
pay the clock, but their full conductor 3^9 does not divide B.
Increasing the first padding by 2r gives j=5+2r and
b=(4^(r+1)+2)/3. For a positive bank, any smaller pure-stem
source has K<=floor(log2 n)=9. For r>=1, even K=9 has
2^(j+K)>=3^K, so it cannot pay; r=0 fails its guard.
This rejects that pure repair at this fixed source, not mixed heads.

The original word 111110111110 from 159 has a legal merger from 27
with incoming word

```text
1101111101011011101111010011101101111110011110.
```

Its equal-odd bank is B=320=2*(159+1), with suffix
1111110011110. The mixed excess prefix has 23 odds and length 33;
the whole incoming word has length 46 and 33 odds. Its full price is
2^34/3^23. Thus v2(27+1)=2 does not cap total mixed excess.
The evidence prepends every letter and checks each updated carry,
source, full odd denominator and original price.

The same source 871 reaches endpoint 8383 at clock 11, and no
positive u<871 ever reaches that endpoint: all 870 finite source
orbits are checked to their repeated 1,2 cycle. Allowing a later endpoint
does matter. The earliest entry clock among these smaller sources is
35, at endpoint 797, reached from 531 by the single letter 1.
The original word is

```text
11101111110111111010001011011000100.
```

It has 22 odds; the incoming word has one. The full price is
3^21/2^34=10460353203/17179869184. Restricting to nonnegative
odd excess would omit this literal later-endpoint repair.

## Long primitive returns

Every smaller source u<61 is traced completely until a repeated value
or its first hit of 61. Six sources hit. The minimum incoming odd count
is 33; among them the shortest word has length 52 and starts at 47:

```text
1111010110111011110100111011011111100111100010101000.
```

Its inverse first return is 61 to 47 with maximum intermediate value
4616 and price 2^52/3^33. The independent inverse enumeration finds
no return through 32 odds and finds one at 33. This finite minimum
agrees with, but does not prove, L3914's unbounded general theorem.

## Declared ramp and burst searches

Here the ramp word has J blocks 1^(j+3)0 and the burst word has
J blocks 1^(j+3)010, starting j=0. This shallow-burst test differs
from the depth-at-least-four transport family above; no deeper-block
theorem is silently applied to its initial shallow block. Take the least
positive literal realizer n of each word.

The matching-cut enumerator uses cap parameter 8, allowing the
unprocessed-even adjustment at intermediate cuts. At each bank it
keeps all numerical first returns with at most eight odds per return,
then all branches of their decreasing graph. It finds:

| Schedule | J | n | Smallest source found |
|---|---|---|---|
| Ramp | 1 | 7 | None below n |
| Ramp | 2 | 103 | 27 |
| Ramp | 3 | 19559 | 13039 |
| Ramp | 4 | 1952871 | None below n |
| Burst | 1 | 7 | None below n |
| Burst | 2 | 1351 | None below n |
| Burst | 3 | 910663 | None below n |
| Burst | 4 | 359523655 | None below n |

A direct search removes the bank and per-return caps and tests total
incoming odd count at most s+24, with no height, price or clock cap.
For ramp four and burst two, three and four, the total odd bounds are
42,33,39,46, and the exhausted state counts are respectively
9477,5514,14515,38081. No smaller source occurs within those bounds;
the declared state ceiling of 200000 is never reached. Ramp two
already has a nine-odd incoming head from 91 at full price 8/9;
ramp three has a thirteen-odd head from 13039 at full price 2/3.

These failures leave unbounded heads and later endpoints open. They
do not settle even every finite control, much less the H1 supplier.
