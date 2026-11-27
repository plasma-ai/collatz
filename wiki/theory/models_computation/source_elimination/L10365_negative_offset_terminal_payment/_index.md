---
name: theory/models_computation/source_elimination/L10365_negative_offset_terminal_payment
title: "The negative-offset pure-even terminal has one original and a payment"
desc: "The power-constrained chart x=27z-10 has a pure-even companion terminal only at k=5; its original rank 28 has an explicit rank-16 merger."
tags: []
sources: []
id: L10365
statement: >-
  Let k>=5 with k congruent to 5 or 29 modulo 72, R=(2^(k+3)-4)/9
  and Q=2^(k-2). For the shortcut positive 3x+1 map, the heads R-1
  and Q-1 reach x=27z-10 and z=(3^k+13)/32 at head clocks k+8
  and k+3. Put e=v2(z), s=floor(e/3), d=z/2^(3s),
  r=v2(d) in {0,1,2} and h=d/2^r. After the native paired return
  (EOO,EEE)^s, the companion has a pure-even first-hit tail exactly
  when h=1. This occurs if and only if k=5, when R=28, Q=8,
  s=1, r=0 and the original terminal value is 233 at head clock 16.
  That value reaches 23 in 43 further native shortcut steps, while
  the canonical donor head 15 reaches 23 in one step. Thus donor
  rank 16<28 pays this entire pure-even terminal class. No coverage
  of the h>1 exits is asserted.
status: proved
tier: 0
depends_on: ["L10284"]
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:57:21Z
---

# The negative-offset pure-even terminal has one original and a payment

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10365_negative_offset_terminal_payment/_proof|_proof]]: The power-constrained chart x=27z-10 has a pure-even companion terminal only at k=5; its original rank 28 has an explicit rank-16 merger.

[[theory/models_computation/source_elimination/L10365_negative_offset_terminal_payment/evidence/_index|evidence/]]: Recompute the owning claim's exact witnesses and finite reductions.

***

The [proof](_proof.md) consumes
[[../library/bennett_2001_pillai_exponential_equations/_index|Bennett's
fixed-equation at-most-two theorem]] at 2^n-3^k=13. The two explicit
positive solutions exhaust that equation.
[[theory/models_computation/source_elimination/L10284_one_odd_terminal_companion_gaps/_index|L10284 supplies
the original one-odd family and the valid power-companion switch]].

The result closes the pure-even exit of the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/terminal_transport|negative-offset transport chart]].
Its donor rank 16 exceeds the active companion rank 8. This is a completed
literal merger under induction on the unchanged original rank 28; it is
not permission to reset a waiting clock to a larger companion.

**Standing.** Author-recorded proof, tier 0, using the published theorem.
No independent examination or universal original-source supplier is claimed.

## Controls and integrality

The equation 32z-13=3^k comes from the same positive integer original,
not an arbitrary state on x=27z-10. The literal +1 carries determine 13
and the native payment word. The 3x-1 and 5x+1 cycles remain intact;
their terminal equations differ. The shared evidence replays those cycles.

## Roadmap

The stated terminal class is paid. The three h>1 exit relations retain
moving offsets and require an original-priced merger or a covered switch.
