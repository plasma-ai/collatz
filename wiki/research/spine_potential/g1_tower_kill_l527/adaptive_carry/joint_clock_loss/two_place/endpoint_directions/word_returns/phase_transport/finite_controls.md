---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/finite_controls
desc: Finite actual words and relaxed phase controls separate useful constraints from unproved cofinal selection.
tags: []
sources: []
created: 2026-10-28T17:03:10Z
updated: 2026-10-28T17:03:10Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/finite_controls

***

On the fixed source x0=33,554,431 (w0=0, d0=25, normalized M=1), an unchanged
32-edge floor history has N=249,S=157. At cut e=1 its bank is 77,571,589;
the preceding edge has (D,K,C)=(26,15,23), and the burst has (9,4,1).

The complete necessary-height cover at this cut and endpoint includes every
divisor of that bank, every main-case s,w,z below the necessary height cap,
and every eligible proper convergent. Both saturated valuation cases are
excluded exactly. It checks 80,096 cells and 525,595 eligible candidates;
none has W^100<2^(99N). Independent global denominator/gcd calculations
check each new best candidate. The best within the retained height cap has
log2(W)/N about 1.01773; it is not asserted to minimize W among centers
above the cap. The convergent criterion covers all potential cheap centers
here because 2^ceil(.99N)<2^(N-1).

At N=19,24 of that same history the source price alone already exceeds the
threshold. Later bursts on sources 131,071 and 262,143 are source-price
exclusions too. These histories are not asserted to be H1 or all-pd.

`evidence/util/phase_tests.py` additionally constructs one integer realizing depths
(4,6,10,16,24,6,8,12), intervening 010 segments, w0=0 and all tolls seven.
Its source is 84,947,970,392,873,344,812,214,042,134,063. Its burst (25,9,7)
follows (17,27,7). All specified finite selected-anchor scores decrease.
At N=77,88,103 the source cut costs about 165.465 bits and excludes every
center without needing a divisor enumeration. No future-pd claim is made.

### 4.2 L3808 bursts after a fully paid prefix, original phase fixed at four

Set zeta=D-1 and choose odd G with 0<3*zeta-2G<=20 and

    M=(2^G(2^zeta-1)+1)/3^4

a positive integer prime to six. Start at x0=2^4 M-1. Its original ternary
exponent is zero and its initial post-run phase is four in each control.
Four odd letters followed by G even letters reach the bank-one anchor
2^zeta-1. Its zeta odd letters and the segment 010 give the L3808 burst.
The exact complete normalized edges are

    2^(G+zeta)*1=3^4 M+(2^G-1),
    2^K m'=3^D+7.                                    (16)

`evidence/util/placed_bursts.py` checks every letter, valuation, floor and both local pd
inequalities. The future of the finite control is not used.

| K | D | G | N | log2 of cut source price |
| --- | --- | --- | --- | --- |
| 6 | 126 | 181 | 312 | 480.66015 |
| 8 | 238 | 353 | 598 | 936.66015 |
| 10 | 1966 | 2945 | 4920 | 7848.66015 |

At A=U_1 the exact price is P0=(M+1)(2^G-1)>2^N before any endpoint
choice. The large jump really is after a complete word prefix, with the
cost of building it visible. Each row uses one unchanged integer; M varies
between rows. This is not a cofinal fixed-source construction.

### 4.3 Repair beyond the prefix center: a primitive residual of one

On the same histories choose a fresh non-prefix pair,

    q0=-1/81,                  q_j=-7/2^K.

Both shifted endpoints are positive. Clear BOTH denominators, then take
the full gcd. With S=4+D and N=G+zeta+K,

    gcd=3^(4+D)*2^(G+K),
    P=2^zeta-1,               Q=1,
    W=(M+1)*81*2^K,
    W/2^N=1-2^(-zeta)+82*2^(-G-zeta).                (17)

The outside residual is eliminated, outside the canonical prefix-center
class. Nevertheless 2^(N-1)<W<2^N on all three controls: both rational
heights restore the price. No fixed fractional saving follows from Q=1.
The global gcd and (17) are independently recomputed. No intermediate
correction-height products are added to the final W.

**Exact failure point.** The paid fixed-phase first test and a genuine
change of source-center class are complete. They supply no cofinal upper W
on one unchanged source. They also do not prove a lower W bound for every
non-prefix center on every H1 path. Joint cofactor/quotient/alignment
selection remains unknown in both slow and spike regimes.

## Monotone entropy repair: failures and scopes

The finite beam uses K,D<=200, width 24, desired depth 30, fixed initial
phase four, and sources 1,5,7,11,13,17,19,23,25. Every edge has exact
positive integer banks and the exact floor. It retains phase balance and
all necessary inequalities (2)-(5), with a word-count witness d_next=2;
it does NOT assert complete-word membership. The score
A_0=(N-log2 M-sum log2 C)/(j log2(e(N+S)/j)), at epsilon=B=0, is a
finite diagnostic only.

The nondecreasing run reaches depth 30. Its largest recorded score is about
1.2603 and its final score is 0.8318. After depth nine, the best retained
paths settle onto a constant-clock cycle. In particular

    2^8*1=3^5*1+13

can repeat with phase three and necessary witness (d_next,G,o,w_next)
=(2,6,3,1). It obeys the floor and h=5. Its implied raw toll is 39, while
the four length-six words with three odd letters and even endpoints have
tolls 75,83,95,113. Necessary phase tests are strictly weaker than word
membership.

This refutes the assertion that nondecreasing clocks themselves remove
repetition controls. It is not a growing-clock counterexample to L3797 or
a counterexample to ESI. A monotone ESI retains at least its equal-clock
cycle obligation; no implication to unrestricted L3789 is asserted here.
This concerns a finite-prefix estimate conditioned on monotonicity and the
necessary phase inequalities. Requiring extendability to an infinite
growing-clock actual word is an additional premise, not a consequence of
those finite conditions.

The strict-clock beam reaches depth 18, then has no retained continuation
below K=200. Its scores are at most about 1.2603. This is beam depletion
under a finite cap, not exhaustion of all chains. It gives no estimate and
does not extract strict monotonicity from H1.

[[theory/g1_tower/L3813_strict_clock_floor_coarsening/_index|L3813 gives the exact four-edge counterexample and all-partitions refutation]].

**Post-mortem.** Unrestricted ESI remains a parked filter through L3809.
The proposed monotone restriction supplies neither an estimate nor automatic
coverage of the target. Ties keep cycles; strictness needs an extraction
whose uniform finite version is false. The beam cannot replace that link.

## Controls, positivity and integrality

`evidence/util/repair_controls.py` replays the negative 3x+1 cycles. The nonzero y=x+1
chart gives

    -5 cycle:   2^3*(-1)=3^2*(-1)+1,
    -17 cycle:  2^4*(-5)=3^4*(-1)+1,
                2^7*(-1)=3^3*(-5)+7.

The mirrored positive 3x-1 equations have negative tolls. The phase windows
still hold, while normalized drift over a cycle is 8/9 or 2048/2187.
U_j>=M and the first-omitted-positive-toll bound used in (15) reverse or
fail. The -1 fixed point has y=0, hence no finite ternary phase or nonzero
bank; the chart's exception is explicit. Their bounded clocks do not
contradict (11)-(14).

The phase laws alone do not separate the conjecture from cyclic controls.
For multiplier five use y=3x+1 with its state congruence; the closing
coefficient .99-.6 log2(5) is negative. The decisive ternary-positive
steps are still the positive-toll bounds together with
.99-.6 log2(3)>0. Seed seven's admissible root is retained; a bounded-depth
cyclic tail is not declared an H1 path.

One ordinary integer fixes all actual prefixes in each test and the absorbed
phase on the conditional infinite branch. Different CRT sources or rows of
(16) are never concatenated as a common source. Necessary phase witnesses
in the beam are not promoted to words.
