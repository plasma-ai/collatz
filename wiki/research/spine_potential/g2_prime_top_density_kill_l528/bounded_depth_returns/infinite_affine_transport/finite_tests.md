---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/finite_tests
title: "Ordinary paid-bank tests and completion controls"
desc: "Exact finite failures, certified periodic zero matches, formal fixed-debt height costs, and bounded pole-return witnesses."
tags: []
sources: []
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T03:30:00Z
---

# Ordinary paid-bank tests and completion controls

***

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|single evidence entry point]]
recomputes these tests using integer and rational arithmetic. All are
author-recorded finite results. None is a counterexample to L528 or a
universal supplier at a hypothetical least divergent H2 source.

## Payment and exhaustiveness

A prefix of length $t$ has one least parity residue $r\pmod {2^t}$.
If its current endpoint is $z$ and its odd count is $q$, adding $2^t$
to $r$ changes $z$ by $3^q$. Therefore the next prescribed bit fixes
exactly one new binary digit. The searches carry $r,z,3^q,2^t$ exactly,
prune $r\ge n$, and stop prefix generation after $2^t>n$.
Each remaining positive residue is then the complete ordinary output
$m<n$, with no unpaid higher binary digits. Its actual future is followed
without any new branch choice.

Disjoint-slide searches enumerate the unchanged source bit and each
allowed alternating swap. Full zero-buffer searches enumerate the allowed
locations of the next output zero within distance $R$ of its corresponding
source zero. Deletion searches enumerate only output bits at most the
actual input bit. The finite prefix automata may admit extra candidates;
literal replay checks every candidate's full tested path. The completion
flag and node cap are retained in the generated report.

For periodic tails, the zero matcher first finds exact repeated **values**
on each orbit. Equal zero densities are necessary for bounded ordered
displacement. With period zero counts $z_x,z_y$, the displacement sequence
is periodic after both prefixes, with period dividing $z_xz_y$ zero
indices. Checking its complete preperiod and period certifies its infinite
radius. A finite survivor is never called infinite from parity agreement
alone. The separate full-buffer cylinder search agrees with direct
eventual-cycle calculations for all $2\le n<80$, all $m<n$, and
$0\le R\le3$.

## Adjacent slides and fixed heads

The complete bidirectional adjacent-slide banks have these latest
failure clocks:

| $n$ | Best $m$ | Failure clock |
| ---: | ---: | ---: |
| 27 | 7 | 5 |
| 31 | 15 | 4 |
| 255 | 127 | 21 |
| 703 | 319 | 12 |
| 871 | 751 | 12 |
| 1023 | 511 | 30 |
| 4095 | 2047 | 15 |

At $n=31$ the first four input ones force the only paid candidate
$m=15$. At time four $(x,y,b)=(161,80,81)$. The input $10$ would
require $b=3\pmod4$, but $b=1\pmod4$, producing the nonintegral
debt $(3b-1)/4=121/2$. More generally the same failure occurs at
$n=2^d-1$ for odd $d\ge3$: the first $d-1$ common bits leave only
$m=2^{d-1}-1$ and debt $3^{d-1}=1\pmod4$.

The free counter with initial debt eight runs for 10000 tested blocks,
15003 bits, with levels between $-1$ and $1$ and final debt of 850 bits.
This is a finite observation, not a theorem of unbounded growth. Its
full finite source lift has 15001 bits. Freezing only its first 32 bits
instead gives $n=2368882799,m=n-8$, whose literal guard fails at time
35 at $(58415095970,58415095775,195)$.

Allowing every proper initial output in that grammar still fails on
three held ordinary heads:

| Fixed $n$ | Complete paid prefix candidates | Last failure |
| ---: | ---: | ---: |
| 2368882799 | 5025 | 53 |
| 1576009775 | 7119 | 52 |
| 3515874303 | 4840 | 50 |

For the first head the best output is $299860711$, failing at
$(487342129,61689316,425652813)$. Fixed source-clock offsets one through
six, retaining the original bank $m<n$, also empty: their latest failures
over all six offsets are 8, 19, 29 and 63 for $n=31,703,1023,2368882799$.
This does not exclude arbitrary transients or larger zero buffers.

## Full buffers and longer slides

The pair $(5,4)$ has full zero radius one and merges at time three,
whereas the disjoint-slide grammar fails at its first step. Thus the
full buffer is a genuine enlargement. Its complete small banks give:

| $n$ | $R$ | Paid prefix candidates | Last failure if all fail |
| ---: | ---: | ---: | ---: |
| 31 | 1 | 1 | 6 |
| 31 | 2 | 2 | 8 |
| 31 | 3 | 5 | 35 |
| 703 | 1 | 5 | 13 |
| 703 | 2 | 14 | 19 |
| 703 | 3 | 19 | 32 |

For $n=1023,R=2$ there are three candidates and one certified infinite
match, $m=767$, which merges at time 41. For $n=2368882799,R=1$ there
are 10013 candidates and one certified infinite match,
$m=1579255199=(2n-1)/3$. It satisfies $T(m)=n$, so it is already a
proper ancestor and cannot occur at a least divergent H2 input.
The same large source at radii two and three reaches the 500000-node
cap; those searches are incomplete and prove no exclusion.

With zero-index shift fixed to zero, the exact least radii over all $m<n$
are respectively 20, 4, 2, 10, 9, 2 for
$n=27,31,255,703,871,1023$. Arbitrary transient removal and index shift
make convergent native-cycle tails easy to match; that observation gives
no supplier for a divergent input.

For the disjoint longer-slide grammar, $n=31$ improves from failure at
four steps for $R=1$ to 21 for $R=4$, but every paid output still
fails. For $n=703$ the maximum improves from 12 to 16 at $R=2$ and
does not improve further through $R=8$. The pairs $(255,127)$ at
$R=2$ and $(1023,511)$ at $R=4$ survive 2000 tested steps; the slide
reports themselves remain prefix-only. All longer-slide guards and
updates are replayed on the 4851 pairs $1\le m<n<100$, for
$R=1,2,4$.

## Sparse deletion

Complete dominated banks give failure clocks 13, 19, 14, 28, 26, 19, 36
for $n=27,31,255,703,871,1023,4095$. The best output for $n=703$ is
$m=315$, failing after eight deletions at
$(x,y,j,C)=(9148,1,8,-2587)$ at time 28. The input's first numerical
descent is only at time 81, to 628. Thus this finite no-descent condition
does not supply the next source guard. The large-source dominated bank
also reaches its 500000-node cap and is incomplete.

The free-input greedy policy chooses the longer of the constant common
blocks available from $v_2(C)$ and $v_2(C+3^j-1)$; an exact pole is
waited on for 32 steps and then escaped. Seven fixed initial debts
$1,2,4,8,9,16,32$ yield 5000-step formal paths with 2155–2162 deletions
and 993–1122 output ones. These are finite statistics, not limiting rates.
The exact maximum of $t-2q_y(t)$ is respectively

$$
2759,\ 2760,\ 2761,\ 2762,\ 3014,\ 2762,\ 2762.
$$

By [[theory/g2_divergence/L9385_sparse_odd_deletion/_proof|the positive initial-height bound]],
the policy for debt eight already requires $m\ge2^{2762}$ on this
prefix. It cannot be paid by a fixed 32-bit original input. Fixed
rational coefficients have moved the unpaid cost into the input's high
binary digits.

Starting at $(j,C)=(1,-14)$, a breadth-first search of all admissible
negative-counter states through 32 further steps and $j\le12$ visits
1060 states. Nonnegative $C$ is absorbing and cannot return to the
negative poles. State deduplication keeps the shortest path, sufficient
for existence within an upper step bound. No state after a further
deletion has pole $C/(3^j-1)$ in $\{-5,-7,-10\}$. The only hits
among these native poles and $-1$ are:

| $j$ | $C$ | Input witness | Output witness |
| ---: | ---: | --- | --- |
| 2 | -8 | `1001` | `1000` |
| 4 | -80 | `11101111` | `11001010` |
| 6 | -728 | `11111110111111` | `11011010110010` |
| 9 | -19682 | `111111111111101101111111111` | `110110110110101100111110100` |

Each has pole $-1$. The written invariant in L9385 excludes the proposed
recycling of those poles. The finite search does not exclude longer
returns to other poles or any successful original-source construction.

## Formal countermodel and native controls

The finite realization of
[[theory/g2_divergence/L9386_formal_bounded_level_depth_separation/_index|L9386's infinite construction]]
uses stages 40 through 52 and the specified prelude, totalling 51137
steps. The level is in $\{0,1\}$; all 13 source anchors have truncated
envelope zero. The minima of the 12 complete output stages range from
734 to 930. Exact positive lifts have depth two, are paid by $m<n$
and $u(m)<u(n)$, and the input retains its forward odd-part minimum
through the prefix. The written proof, not these finite minima, gives
the full infinite envelopes and nonordinary input.

The cyclic controls have exact full zero radii one for the ternary pair
$(2,1)$, two for the signed pair $(10,5)$, three for the quinary pair
$(26,13)$, and one for the disjoint quinary cycles through $(17,13)$.
Their normalized affine recurrences are replayed for complete periods.
The last pair disproves a map-independent bounded-zero-lag merger claim.
The negative ternary pair $(-5,-14)$ is dominated with one deletion and
then merges; the unpaid pair $(1,0)$ is dominated with linear deletions.
No control is mistaken for a divergent positive path.
