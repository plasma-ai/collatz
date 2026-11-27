---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/finite_controls
desc: Exact paid bank families, finite pure-versus-mixed comparisons and complete all-clock controls keep the source supplier honest.
tags: []
sources: []
created: 2026-10-27T20:16:18Z
updated: 2026-10-27T20:16:18Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/finite_controls

***

All words are chronological for the shortcut map; Y=x+1. Each
displayed progression consists of ordinary integer sources with its
entire literal word. None is asserted to satisfy infinite H1.

## Conditional mass and later structural entry

For w=1^D00 and v=1^(D-1)01, every positive realizer n has the
paid donor (n-1)/2, while both words have D odds. This is the
conditional-mass-one family of L3903. A different family rules out
an inference that structural gain can only enter in the first two
windows:

```text
w=11101111011111010000,       v=11,
n_r=576615+1048576*r,         u_r=389655+708588*r,
T^20(n_r)=T^2(u_r),           r>=0.
```

The difference is 186960+339988*r>0. The complete zero-excess
clock-gain search at every prefix first admits a gain at clock 20.
That assertion is about the specified odd cap, not the first merger
over all donor clocks and odd counts.

## The earlier bank, its failed fixed tail and a replacement

At w0=1110111101, the fixed tail a=001101000011100 gives

```text
F_a^(-1)F_w0(Y)=288Y+45.
```

Two inverse odds normalize it to the equal-odd bank 128Y+20.
Twelve more produce U=(524288Y+81920)/531441, with full guard
3^12 dividing 32Y+5 and price 7153Y>81920. A paid family is

```text
n_r=162969703+544195584*r,
u_r=160776191+536870912*r,
T^10(n_r)=T^29(u_r),          r>=0.
```

Keeping a fixed does not extend this pattern to arbitrary depths.
On w=1^d0 1^4 01, with n+1=2^d*m, its bank is
256*3^(d-1)*m+45. For d>=4 it has exactly two ternary factors;
removing them still leaves a source larger than n. At d,e in 3..10
with e different from four, the same tail is nonintegral. The first
failure has the stated all-d proof; the latter range is a finite test.
The variable-depth identity of L3905 changes the tail and repairs
this specific valuation failure.

That identity's local bank (6,2) at 1^4 0 1^5 01 fails under the
earlier prefix 1110, because its first even transport gives (5,34)
and 34=1 mod 3. A different seed at the same word gives (7,4),
which transports through

```text
(7,4) -> (6,68) -> (7,90) -> (7,60) -> (7,40).
```

Thus the fourth ramp block has the bank 128Y+40, preserved by its
remaining common suffix. Twelve inverse odds give

```text
U=(524288Y+163840)/531441,
3^12 | 16Y+5,             7153Y>163840.
```

At w=1110111101111101111110, let
v=1^12 followed by 11101100010101001111100111110. The paid family is

```text
n_r=1482319318119+2229025112064*r,
u_r=1462367846399+2199023255552*r,
T^22(n_r)=T^41(u_r),
n_r-u_r=19951471720+30001856512*r>0,      r>=0.
```

Its cell n=166074 mod 3^12 has all three lifts absent from the
earlier three-block gain set through excess thirteen. The family
therefore enters later at that bound. No all-order first-merger
claim is made. Checking the base pair and the source increments
proves the whole progression: both increments preserve the full
parity words and give identical endpoint increments.

## Why the mixed excess remains in the state

Let the ramp have blocks 1^d0 for d=3,4,...; the burst variant
adds 10 after every block. Complete strict clock-gain searches at
excess cap K=13 give the following numbers of admitted classes
modulo 3^13. A pure excess is measured after the first-s-odd bank
cut. There is no excursion-height cutoff.

| Finite word | Pure excess | All mixed heads | Additional classes |
|---|---:|---:|---:|
| Four ramp blocks | 554313 | 806223 | 251910 |
| Three burst blocks | 554490 | 806976 | 252486 |

For the latter word a literal paid example is

```text
n=805932229959,       u=795084679167,
B=64Y+56,
h=1111111111101,
a=111001111100001010011111000,
T^21(n)=T^40(u).
```

Here h has twelve odds and one even, and the incoming word is h a.
The source is 359136 mod 3^13, outside every pure clock-gain cell
at that excess cap. This is not an all-order pure-absence assertion.

The source-cell enumeration stops a branch at its first strict clock
gain because descendants add no new admitted source class. It must
not be interpreted as exhaustive numerical optimization: a first
gain can fail the full source price while a later head pays it.
All-clock source absence below uses a separate complete method.

A complete bank enumeration through cost j<=16 gives counts
60,353,827,1203,1337,1348 over ramp windows 1 through 6, and
143,995,2360,2971,3075,3087 for the burst. Growing the allowed
cost therefore exposes banks beyond a lower-cost plateau. It does
not force their source guards. No new negative bank appears at
ramp windows 3 through 6 or burst windows 2 through 6 in this
enumeration. The largest normalized negative offset -b/2^j there
is 21845/32768<2/3. This bounded-cost negative-offset repair
does not pay a bank descent for Y>=2 on the tested words; it
does not exclude arbitrary mixed heads or larger costs.

## All-clock controls on fixed ordinary sources

The finite source induction considers u=1,2,...,n-1 in order.
The base source has full cycle {1,2}, disjoint from the target
prefix. For each later u, trace until a state below u is reached,
checking that no target state was hit. The whole remaining future
then inherits the settled answer for that smaller source. Failure
to settle any trace aborts; it is never reported as absence.
This proves absence at every donor clock, without a height bound.

It verifies no smaller source reaches the original prefix through
clock 11 for n=871, whose endpoint is 8383. It also verifies:

| Original n | No smaller contact through | First contact clock | Smaller donor u | Donor clock | Endpoint |
|---|---:|---:|---:|---:|---:|
| 114687 | 44 | 45 | 49713 | 1 | 74570 |
| 1952871 | 42 | 43 | 1128669 | 1 | 1693004 |

In particular the deep initial twenty-step core-seven word and the
four-block ramp prefix of length 22 have no smaller ancestor at
any donor clock. They later descend after leaving those patterns.
The 159/27 control is replayed as T^12(159)=T^46(27)=2308.
These examples distinguish a finite head obstruction from H1.

At any fixed finite prefix, let Gamma_t=(x_t+1)*2^t/3^s.
Every incoming head satisfies U<=lambda*Gamma_t because its
3x+1 carry is nonnegative. Thus all heads with lambda<=C come
from u<=floor(C*Gamma_t)-1. A completed forward-source census
over that interval is another all-clock method, independent of
an excess-odd cap. Its unbounded-orbit analogue is L3907; no
finite census is used to assert divergent-source occurrence.

## First tests of the bounded-spectrum supplier

Use one six-block source throughout each schedule, namely
31123688551 for the ramp and 1133187752125767 for the burst.
At the specified endpoints, enumerate all nonempty heads through
excess sixteen with final incoming parity opposite to the original's
last parity, at price lambda<=C. This is a necessary primitive-head
criterion on a divergent orbit. For these finite realizers, call
the outputs candidates, since future cyclic returns have not been
excluded by a distinct finite prefix.

For the ramp there are no such candidates at clocks 16,23,31
with C=4, or at 23,31 with C=16. For the burst at C=16 there
are none at 22,31,39,41,50, and one at 29. The enumerations
complete at their stated odd cap; no all-order absence follows.
The experiment supplies no positive per-window forcing rule.

## Controls and interpretation

The evidence compares 48 one-odd transports and 15 whole earlier
prefixes with direct bank enumeration; tests 54 seed/depth cases,
three literal lifts each, and the entry of (d+2,2) for d,e=3..10;
and checks 72 literal native transports. Signed cycles at 1,5,17
and quinary cycles at 1,13,17 return their original sources with
the full affine offset. The signed 5-cycle, for example, has clock
8/9 and offset 4/9 in Y=x-1, giving equality, not descent.
The admissible seed-seven zero is retained.

The pure specialization is refuted; the complete mixed-bank supplier
is open. A growing family must retain the actual ternary branch,
avoid or replace forbidden offsets, and pay every step on the same
original. Neither the tested seed replacement nor positive-density
families establish that cofinal construction.
