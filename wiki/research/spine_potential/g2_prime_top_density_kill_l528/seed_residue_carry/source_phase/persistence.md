---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/persistence
title: Persistent carries and the shallow-return phase gap
desc: Persistent actual carries transport potential; subunit absorption supplies bounded-excess H2 transfer, while the formal clock countermodel explains why displacement alone fails.
tags: []
sources: []
created: 2026-10-28T07:20:21Z
updated: 2026-10-28T08:29:00Z
---

# Persistent carries and the shallow-return phase gap

***

For the shortcut map, F denotes concatenations of blocks 2=110 and
3=1110. A positive integer F-infinite orbit diverges and has infinitely
many block-3 starts, each pd of depth three. An all-2 tail would require
8^j to divide one fixed positive x+5 for every j. No reduction from
general H2 to F is assumed. H2 has the meaning in the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|target sketch]]. All complete arguments here are
author-recorded; open implications and finite tests have their stated scope. The [[theory/g2_divergence/L4725_persistent_carry_potential/_index|persistent-carry theorem]] records its precise claim scope.

This is a consumer for the same source-carry construction. Its actual
occurrence remains open. The
[[theory/g2_divergence/L4726_actual_carry_h2/_index|subunit-carry theorem]]
supplies general H2 transfer under bounded excess and forces a merge
when original halving exponents are unbounded. Only the bounded-exponent,
unbounded-excess transfer case remains open.

## Actual bounded normalized carry gives potential transport

Suppose two ordinary positive odd sources n and y=2^s0 n+K0 have actual
matched odd-step histories. At each odd clock let their states satisfy

    y_j=2^s_j x_j+K_j,
    s_j>=0,  0<=K_j<C*2^s_j,
    s_j=s0+L_j-E_j,                               (P5)

for one finite C. Assume the original orbit diverges. Then y_j>=x_j
and every intervening even state is at least the following odd state,
so the companion also diverges. L4706 applies to both ordinary orbits.
With P_j=3^j/2^L_j and P'_j=3^j/2^E_j,

    y_j/P'_j = 2^s0 [x_j/P_j + K_j/(2^s_j P_j)].

Since P_j tends to infinity, this proves

    Lambda(y)=2^s0 Lambda(n).                      (P6)

Neither eventual merging nor bounded s_j is needed for (P6).
The bounded *normalized* carry and actual positive divergence are needed.
If an extra tail from k reaches y with multiplier P_tail>2^s0,
then k also diverges and Lambda(k)<Lambda(n).

## Globally bounded depths transfer under bounded s

If the original odd-run depths are globally bounded by D and
0<=s_j<=S, the companion depths are bounded by (S+1)D. Indeed a run
of companion exponents e=1 contains at most S original exponents a>=2,
because each increases s by a-1; at most S+1 original odd runs can
be joined. Each has length at most D. Initial finite prefixes cause
only a finite adjustment. Any globally bounded depth sequence has
cofinal bounded-depth pd times: beyond each index its integer score
3d_t-2t attains a maximum, and a maximizing time is pd.

In particular, for an actual F original, persistent carries at cap S
give a divergent H2 companion with depth bound 3(S+1). They can be
useful even in a finite carry component that never reaches zero.

One may normalize by the least Lambda among *all* divergent-H2 positive
sources, since Lambda>=n makes sublevel sets finite. For that source,
a supplier satisfying (P5), the useful tail inequality, and H2 transfer
would contradict minimality without proving a common tail with n.
However, choosing this global minimum does not preserve an F prefix
or an eventual F tail. Conversely, the minimum in the original common-tail
component cannot use an unrelated divergent companion as a contradiction.
Do not silently interchange these two normalizations. For the globally
bounded-depth subclass one can minimize within that subclass, but the
supplier must then handle its full word language, not just F.

## Clock displacement alone fails; actual integer carry repairs it

Bounded odd-clock displacement alone does not preserve H2, even for
formal tapes with expanding positive real affine realizations. For
r_j=3*16^j put a burst at b_j=2r_j and fill gaps with 110. The first
tape uses the burst 1^r_j 0 1^r_j 00; the second uses
1^(2r_j) 000. The lengths and odd counts agree, and corresponding odd
positions differ by at most one. At a_j=4r_j+3, immediately after a
burst, the first tape is pd of depth two: every later burst peak has
score 3r_h-2(b_h-a_j)=-r_h+2a_j<=6, and filler depths are at most two.
In the second tape, peak scores are 6r_j-2b_j=2r_j, unbounded above.
It has no pd times. Both formal block products grow, but neither tape
is asserted to be one ordinary positive source.

This is not a counterexample to the stronger carry hypothesis (P5).
At the first 195 bits, the exact binary residues of these tapes force
K0=r_B-2^s0*r_A mod 2^195. For every 0<=s0<=17 this least residue
has 191--195 bits and lies outside 0<=K0<5*2^s0. It does not meet the
actual-carry hypotheses of L4726. `evidence/util/controls.py` checks 49167
bits of the clock example and recomputes this arithmetic guard.

A useful exact phase identity remains at diagonal carry states
K_j=2^s_j-1. There y_j+1=2^s_j(x_j+1), so d_y=d_x+s_j. Since the
matched shortcut times differ by E_j-L_j=s0-s_j,

    3d_y-2E_j = 3d_x-2L_j + 5s_j-2s0.             (P7)

Thus even a bounded carry phase changes the record score by a finite
amount depending on s_j. A bounded perturbation of record scores does
not by itself control the depths of the new record holders. L4726
instead uses the actual integer recurrence: a persistent subunit carry
merges, and otherwise q>=1 forces globally bounded depths whenever
s is bounded. No alignment of shallow record holders is then needed.
With unbounded s this forcing has no fixed positive lower bound.

## Controls and standing

For multiplier A and offset b, (P1) is

    K'=[A K-b(2^s-1)]/2^e,
    s'=s+a-e.

The same parity derivation determines the allowed e. Direct actual
one-step checks number 5481 for (3,1), 5484 for (3,-1), and 5509 for
(5,1). Signed states reflect K under b -> -b. The positive signed
cycle 5,7,10 still has Lambda=0, so no strictly positive-minimum
contradiction applies to it. The ternary bound K<5*2^s, the F graphs,
and the positive n+5 tail bound have not been transferred unchanged to
the quinary map. The covariance algebra alone is not a divergence
exclusion for any multiplier.

## Remaining proof sketch

Assume a divergent-H2 positive source and minimize Lambda within that
class. Construct a positive ordinary extra-tail source with its full
original price and an actual integer coupling. A merge with an improved
price contradicts minimality. Persistent coupling also contradicts it
if the tail improves the price and the companion retains H2.

The source-dependent occurrence assertion and unbounded-excess H2
transfer are open. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/carry_transfer/_index|actual carry transfer and paid supplier analysis]]
states the completed bounded-excess proof, the bounded-exponent residual
case, and exact useful finite companions. Neither fixed-cap graph
certificates nor a formal clock counterexample supplies infinite
occurrence. F is a test language, not a reduction of general H2.
