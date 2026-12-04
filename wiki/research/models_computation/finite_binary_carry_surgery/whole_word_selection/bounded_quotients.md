---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/bounded_quotients
title: "Paid parity prefixes and the closed-source continuation gap"
desc: "Highest-bit seeds and exact backward divisibility give bounded initial arcs; native offset tests succeed, but continuation and nonterminal recovery remain open at unit offset."
tags: []
sources: []
created: 2026-10-28T03:18:55Z
updated: 2026-10-28T03:18:55Z
---

# Paid parity prefixes and the closed-source continuation gap

***

## Highest-bit construction

Let n be a phase of a hypothetical nonterminal unit integer cycle of
maximum M. No phase is a power of 2, since that would reach {1,2}.
Set h=floor(log2 n) and z=n-2^h>0. The starts n,z share exactly
h native parity letters. If j_i is the number of odd steps before
phase i, their difference for 0<=i<=h is

    T^i(n)-T^i(z)=2^(h-i)3^(j_i).

Every T^i(z) is a positive ordinary integer, so these h+1 labels lie
strictly below the corresponding source labels and below M. At phase h
the difference is odd and the parities disagree. By
[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583]],
h<p. The finite binary upper boundary gives a paid positive prefix,
not an indefinite cap.

Starting from any integer seed below M, exact iteration either exits
[1,M-1] or repeats within at most M-1 distinct labels. A repeated label
extracts a genuine native cycle, even if the seed was transient. Its
whole numerator satisfies literal closure by composition. If the cycle
is nonterminal and has primitive length p', displaying it q times for
q=floor(p/p')+1 gives length greater than p without changing its maximum.
No unbounded search over edited lengths is required for a fixed seed.

For a positive unit nonterminal cycle every odd label is at least 3.
Product closure gives

    2^p'=product_(odd n)(3+1/n)<4^k',

so E'=2k'-p'>0. The unit terminal cycle has E'=0. At other offsets,
E'<=0 need not mean the terminal cycle, so native cycle identities must
also be retained when testing transport claims.

**Open link.** Use the complete closed unit source to force at least
one selected phase seed to remain below M and reach a nonterminal
cycle. The all-phase construction is first-tested and survives as a
unit-source question. The following tests rule out proposed shortcuts
to that missing implication.

## Exact successes and failures

On the offset-13 source through 131, the fixed-depth h=10 seeds
n_i+/-1024 that lie in [1,2785] give 30 candidates: 21 exit, six
reach a nonpositive-E cycle, one is directly on a positive-E smaller
cycle, and two reach such cycles after a transient. The successful seeds
are

| Source phase | seed | transient length | output minimum | maximum |
| ---: | ---: | ---: | ---: | ---: |
| 1445 | 421 | 0 | 319 | 842 |
| 1048 | 2072 | 2 | 259 | 1364 |
| 524 | 1548 | 8 | 287 | 1148 |

For the phase-dependent highest-bit rule the complete source phase
tests give:

| Offset and source minimum | positive-E output | nonpositive-E output | exit |
| --- | ---: | ---: | ---: |
| 235,893 | 0 | 4 | 1 |
| 13,131 | 3 | 9 | 12 |
| 71,3985 | 0 | 24 | 3 |
| 149,667 | 0 | 0 | 42 |
| 991,6481 | 0 | 0 | 42 |
| 2617,10339 | 0 | 0 | 15 |

At offset 13 the three successes come from
419-256=163, 635-512=123, and 1445-1024=421. They have
transient lengths 1,5,0 and lead to minima 251,259,319. The exact
primitive cycles used by these tests are

    251,383,581,878,439,665,1004,502;
    259,395,599,905,1364,682,341,518;
    287,437,662,331,503,761,1148,574;
    319,485,734,367,557,842,421,638.

Each has type (8,5), D=13 and unit numerator equal to its displayed
minimum. Four repetitions have D=808182895 and unit numerators
15604146665,16101489985,17842191605,19831564885 respectively.
Every complete phase and 13B=D*start is checked. None is a unit
integer cycle after dividing the offset away.

## Prefix information does not force continuation

At unit offset the source trajectory from 236 stays at most 236 and
reaches {1,2}. Deleting its highest bit gives 108. The new trajectory
starts

    108,54,27,41,62,31,47,71,107,161,242,

and exits the cap 236. Thus a bounded ordinary unit source path and the
paid prefix do not suffice. This is an open path, not a counterexample
to the hypothesis of a nonterminal closed source.

Even protecting the first changed parity does not protect the future.
Take M=1316, h=10, z=1316-1024=292. The source trajectory stays
at most 1316 and reaches {1,2}. At the first disagreement,

    T^10(1316)=314,       T^10(292)=71,
    3*71+1=214<314,
    T^11(1316)=157,       T^11(292)=107.

Despite that extra strict cap comparison, the first exit of the new
trajectory is T^42(292)=1619, from 1079. The extra local guard is
false as a continuation theorem. A successful repair must use information
not present in these bounded paths, such as the full source closure.

## Backward guards have a second arithmetic cost

Suppose an integer anchor y=n-delta is required to have the same
prescribed backward source branches containing j odd steps. Its backward
labels are all native integers if and only if 3^j divides delta.
After a backward prefix of length a with b odd steps, its difference
from the source is 2^a delta/3^b. Necessity follows at the last
odd denominator; sufficiency follows at every prefix and its native
parity. These assertions concern integrality; positivity and height must
still be checked separately. They hold also for odd positive offsets.

Together with h forward parity letters, coprimality gives
2^h 3^j dividing delta. For distinct labels in [1,M],

    2^h 3^j<=|delta|<=M-1.

The exact backward criterion is checked in 6370 cases from the native
235,13,71 fixtures. Backward history is therefore not independent free
information that can simply be added to a maximal forward guard.

For odd v, capped odd predecessors of the 3x+s map have

    u=(2^a v-s)/3,       a>=1,
    1<=u<M,             2^(a-1)v<M,

with u odd and integral. The second inequality pays every phase of the
compressed arc. If gcd(s,3)=1, multiples of 3 cannot lie on a cycle
and can be discarded.

At s=13, cap 2786 and anchor 421, successively choosing the smallest
capped admissible inverse gives

    421 <- 557 <- 367 <- 485 <- 319 <- 421,
    inverse exponents 2,1,2,1,2.

This reconstructs the known smaller cycle. The same greedy rule fails
on the actual source through 131, even after removing multiples of 3:
its actual odd predecessor is 1393 with exponent 5, but the smaller
legal predecessor 83 has exponent 1. The greedy backward path
131,83,217,1153 then has no capped predecessor under cap 2787.
The rule therefore does not preserve cyclicity even when its initial
anchor is on a known cycle. In the 5x+1 control through 13, the raw
smallest predecessor 5 is excluded as a multiple of 5; the actual
predecessor is 83 with exponent 5. Removing multiples alone is not
the missing selection theorem.

A backward path that repeats has its initial anchor already on a cycle:
following the deterministic forward edges from the repeated cycle reaches
the anchor. It cannot produce a cyclic ancestor of a transient or exiting
seed. Allowing a forward transient and selecting a backward branch are
different repairs.

## Native controls and next mathematical input

Highest-bit deletion over all phases of the 3x-1 cycle through 5
gives three terminal outcomes. The cycle through 17 gives five terminal
outcomes, five descents to the actual cycle through 5, and one exit.
For 5x+1 through 13 the counts are two terminal and five exits; through
17 they are three terminal and four exits. The original all-r divisor
exclusions remain unchanged; they are proved on the
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/window_repairs|certificate page]].
Integer seed subtraction does not remove the odd denominators of the
rational controls 19/5 and 5/7.

The next input sought is a coupling between the highest-bit continuations
at different phases of **one closed unit source**, forcing a capped
nonterminal component. The first tests above already use all source
phases and find both direct and transient successes at offset 13;
offset-uniform forcing and prefix-only forcing have exact failures.
The unit closed-source version is unknown, with no existence theorem
here. Another local cap guard, an independent-residue heuristic, or a
larger finite r census does not supply that input.
