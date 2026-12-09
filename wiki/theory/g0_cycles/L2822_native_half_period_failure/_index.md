---
name: theory/g0_cycles/L2822_native_half_period_failure
desc: "A size-compatible native half source at forcing 251 has no nonconstant target below period 40; its unique smaller-period target changes the even-step budget."
tags: []
sources: []
id: L2822
statement: |
  There is a positive primitive accelerated 3x+251 cycle of counts
  (K,A)=(50,80), with native conductor 251, minimum 1445, maximum
  319051, and distinct halves of counts (25,40) satisfying full
  plus-factor cancellation. The only positive nonconstant 3x+251
  cycle of primitive odd period below 50, up to rotation, has counts
  (40,74), minimum 91 and maximum 15787. Hence a native half-source
  supplier allowing any target clock but requiring period at most
  half the source period is false. Even allowing any smaller period
  fails if the normalized target minimum must be at least 1, or if
  the number A-K of shortcut even steps may not increase. Deleting
  source exponent letters, even with arbitrary reordering, cannot
  supply the only smaller nonconstant target. These are native-forcing
  counterexamples, not refutations of the ordinary forcing-1 instance.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:34:10Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2822_native_half_period_failure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2822_native_half_period_failure/_proof|_proof]]: A size-compatible native half source at forcing 251 has no nonconstant target below period 40; its unique smaller-period target changes the even-step budget.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed.

The [[theory/g0_cycles/L2822_native_half_period_failure/_proof|proof gives the exact reduction and scope]].
The [[research/g0_cycles/nonaffine_words/source_constraints/evidence/_index|shared executable evidence checks its finite inputs and literal controls]].
The [[research/g0_cycles/nonaffine_words/source_constraints/_index|whole-source sketch keeps ordinary coverage open]].

## Roadmap

The stated native half-period obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Resolving unrestricted ordinary-source coverage in [[research/g0_cycles/nonaffine_words/source_constraints/_index|the whole-source sketch]] remains open.
