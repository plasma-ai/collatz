---
name: research/g2_original_source_carry/run_clearing/original_bank_balance
title: Original bank balance and the positive residual repair
desc: A positive carry floor blocks vanishing residuals for the stripped source; an exact finite-bank potential retains the bounded positive residual alternative.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:12:31Z
---

# Original bank balance and the positive residual repair

***

The target remains L528. The statements below are author-recorded; no
infinite positive I/J input is constructed. A finite original floor is
strictly weaker than the complete minimum premise.

## What the state equation supplies

[[theory/g2_divergence/L11541_stripped_source_carry_floor/_index|L11541]]
proves that the stripped original has R/Qbar>=1/9 and actual relative carry
at least 2/[9(X0+6)] on every paired I/J cut. Thus it cannot realize the
cofinal vanishing-carry guards in L4937. The local estimate and conditional
consumer of L4937 remain correct. A theorem acquiring those guards from
an infinite positive I/J input would itself exclude that input class;
there is no positive infinite counterexample to such an implication here.

The remaining repair is finite positive residual, equivalently bounded
normalized reference theta=R/Qbar at cofinal run starts. This suffices for
finite whole source completion and hence divergence. It does not force H2.
Bounded clearing anchors cannot provide it for the stripped source: at a
clearing R=A+1>=Qbar/9, whereas divergence plus finite completion forces
Qbar to infinity. A successful clearing construction must allow A to grow.

[[theory/g2_divergence/L11542_original_bank_deposit_potential/_index|L11542]]
keeps other originally paid lower lifts M_c=M+c*2^(2k+3h), c<=0, M_c>1.
Their initial references may be negative. For any finite available palette,
L_i=min_c(theta_ci-S_i) is nondecreasing. Its boundedness is equivalent
to finite completion for at least one unchanged original. No estimate
bounds this potential using the complete minimum. Its joint acquisition
with full-D exits remains unknown; separate members carrying the two
properties do not suffice.

## Exact original-bank witness

The input in evidence/assets/original_bank.json is the least positive
shifted binary lift congruent to 1 modulo 3 of I^18 J, the listed 80
alternating runs, and one final I. It has 736 bits, complete input D=6,
and the original J9 forward floor throughout that displayed head. The
schedule was selected to grow the stripped source gain, so it supports
no frequency statement. The original integer and every source remain
fixed throughout the check.

All 33 originals c=0,-1,...,-32 are positive, have depth 36, pay J9
strictly, preserve the initial literal source word, and satisfy every
retained two-coordinate recurrence and primitive-conductor check.
For s=R/3^e, the region p=-4,s>=8/9 together with p=-6,s>=0 is absorbing.
The 32 negative-c sources first enter it at runs

```text
25,41,25,33,37,34,43,44,46,34,40,23,42,42,36,29,
34,31,43,29,40,36,50,50,43,40,25,29,40,47,34,42.
```

All their earlier run endpoints have negative R. After entry they cannot
have cofinal nonpositive R on any further I/J continuation. This excludes
the negative-return repair for this palette on this cylinder. It does not
exclude a different palette, bounded positive theta, or arbitrary H2.
Nonnegative R alone on the I side is insufficient: L11542 retains the
literal paired counterexample X=44,Y=219,R=3,e=2 that next has R=-1.

At run 80 the originals have exactly six same-clock common-future classes:

```text
{0}
{-1,-3,-4,-5,-6,-10,-12,-15,-16,-17,-20,-22,-27,-28,-31}
{-2,-8,-11,-13,-14,-21,-26,-29,-32}
{-7,-9,-19,-25,-30}
{-18}
{-23,-24}
```

These are equal positive integer states, not merely equal defects. A
common future among bank members is not a join to the input. The cheapest
original may represent its class without repricing the merged endpoint.
The final complete depths range over {3,5,6,7,12,18}; for c=0,-1,-2 they
are respectively 12,7,5. The stripped source minimizes theta among these
33 at every recorded run from 50 through 80; its final theta is about
50.8652, with the exact rational recomputed by the evidence. None of
these finite exits supplies a cofinal full-D bound.

## Countertests and stronger repairs

Four fixed-precision schedules, with precisions j=0,1,2,4 and twelve runs
each one block beyond its state-priced local guard, end with exponent
defects -161,-270,-363,-194 respectively. Each final Qbar is below one
and theta exceeds a million. Finite precision alone has not bounded the
completion. These tests do not prove asymptotic failure. The lower-bank
entrance is also tested on the 24-run prefix, the same 80-run original,
the twelve j=1 runs, and the mixed schedule [1,2,3,4]^6 with k=2,h=1.
The remaining examples use k=18,h=1. The two lower references cease being
negative; an initially negative reference does not persist automatically.

A no-loss steering tree from e=0,B=0,p=-4 has no first edge for any r>=1:
the native reference word is 0^(3r) and its gain is 8^(-r)<1. Allowing
transients of 10 or 20 runs of the retained schedule still gives no first
nondecreasing-gain edge for any r=1,...,12. This is a failure of the
stepwise restriction; later growing paths can pay earlier losses. A search
must allow cumulative debt or compare longer blocks, and then address
ordinary-input coverage. Entropy alone cannot exclude a countable set of
ordinary integer realizers.

The native gain inequality lambda<=R_end/R_start for positive R is valid.
Its product over runs l,...,i-1 is bounded by

```text
(R_end,i-1/R_start,l) * product_(h=l..i-2) R_end,h/(R_end,h+kappa_h).
```

There is no final switch factor at h=i-1. Including it is false already
for a reachable J run of length one with e=-2,B=-1/9,p=-6 and source
word 111: the true gain is 27/8, while the extra-factor expression is
243/80. Asymptotic defect comparisons similarly require the exact
constant log(9/8)/log(3), not a rounded decimal. Finite random formal
schedules establish no almost-everywhere or generic-periodicity statement
for positive I/J originals.

An expanding periodic negative-reference word cannot itself be promoted
to a positive supplier. A repeating parity word of gain above one has a
negative affine fixed point for the native plus map. An ordinary realization
of its infinite repetition is forced to that rational fixed point by all
binary prefix congruences. A useful negative-reference mechanism must
permit departures while retaining the actual source and complete guards.

## Missing whole-target input

The complete J9 minimum excludes every cheaper DIV-H2 source, including
ones with disjoint futures. Divergence alone is insufficient because the
source may fail H2. No theorem requires component multiplication; a
cheaper join to the input remains allowed by L4912. A finite atlas along
one path is not automatically an atlas with the full-alphabet anticipation
hypotheses of an existing obstruction.

Arbitrary H2 need not enter the I/J alphabet. The Mersenne and
three-divisible entrance obligations remain, as do unrestricted GE_bin,
B9/8 and B2187/2048. A minimum excluded from a language does not exclude
all ordinary realizers when the paid output leaves that language.
The unrestricted conjunction of acquisition, source divergence and H2
at the complete minimum is L528-equivalent, not a demonstrated weaker K.

The proposed estimate is a credit bound on increments of L_i using
the whole original price and the complete minimum, after identifying
common futures. The finite entrance and component census above supply
no all-time upper bound. The
[[research/g2_original_source_carry/original_atlas/credit_limits|exact 47-member tests on all six heads]]
show that 43 finite passes per head are forced by a word-independent
completion bound; the four upper members have exact finite failures.
The [[research/g2_original_source_carry/original_atlas/_index|variable-state repair]]
supplies restricted originally paid joins and isolates the positive-cone
case. Its next estimate retains literal integer diagonals and actual
reciprocal-cofactor costs on the same original. A cheaper original join
remains an alternative. Neither repair can omit the entire future-depth
charge, and the complete-minimum credit is unknown.

The [depth program](depth_program.md) retains L4938's finite-clearing
obstruction, L4939's large-exponent counterexample and the surviving
unproved doubled-log estimate. The exact closed-burst score
5*l+3*h-2*(boundary_clock-clearing_clock) has no bounded all-time supremum
proved here. The original source must carry both completion control and
cofinal bounded complete D.

## Evidence and controls

The [evidence](evidence/_index.md) runs 4096 exact formal paths, 32 seeded
literal pairs and the retained 80-run pair, the fixed-precision repairs,
and the complete 33-source census. It checks literal words, unchanged
prices, both coordinates, primitive denominators, absorbing entries,
common futures, the bank potential and complete depths with the proved
universal cutoff. Its fixture and checks resolve from an ordinary clone.

Native 3x-1 cycles through 1,5,17 have gains 3/2,9/8,2187/2048.
In shifted coordinates x-1 their even deposits are negative, so the
positive-deposit inequality fails. Native 5x+1 cycles through 1,13,17
have gains 25/32,125/128,125/128; the unchanged ternary graph identities
fail. Positivity, literal ternary constants, binary guards and fixed
ordinary originals are substantive hypotheses, not generic affine facts.
