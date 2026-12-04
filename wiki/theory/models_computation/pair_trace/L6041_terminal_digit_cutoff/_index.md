---
name: theory/models_computation/pair_trace/L6041_terminal_digit_cutoff
desc: "The ternary digit length of a bounded physical source does not bound the excess odd count of an existing gaining head, even at the natural terminal lift."
tags: []
sources: []
id: L6041
statement: |
  Proposed cutoff for the shortcut positive 3x+1 map: let a positive
  integer n have an actual prefix of length t and odd count O,
  with n<2^t and endpoint x<3^O. Put
  L_t=2^t*x/3^O and let e_B be least with 3^e_B>L_t. If any
  positive-integer incoming head gains over 3^O/2^t at x, then one
  does so with odd count P satisfying P-O<=e_B. This is false:
  n=1567,t=11 gives x=5024,O=8,L_t=10289152/6561 and e_B=7,
  while the minimum excess of any gaining head is 42.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:59:44Z
---

# theory/models_computation/pair_trace/L6041_terminal_digit_cutoff

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6041_terminal_digit_cutoff/_refutation|_refutation]]: A complete positive-source pool at the naturally lifted endpoint 5024 certifies minimum excess count 42 against the proposed digit cutoff seven.

[[theory/models_computation/pair_trace/L6041_terminal_digit_cutoff/evidence/_index|evidence/]]: A complete finite positive-source search verifies all heads in the digit-cutoff counterexample and replays their unreduced conductors.

***

The [refutation](_refutation.md) resolves every possible positive source
using the physical bound $m<L_t$, and every incoming length using
first hits and cycle attenuation. It does not impose a head-depth cap.
The [evidence](evidence/_index.md) reconstructs all six gaining sources
and their whole affine guards.

The counterexample refutes this exact digit-length cutoff. It does not
refute every larger source-dependent bound or a construction that moves
to later endpoints. At time thirteen, the same original acquires new
one-edge and empty gains.

## Verification

Author-recorded, tier 0. The finite source pool is closed and all
obligations run with exact integer arithmetic.

## Roadmap

The missing supplier
must keep the excess cofactor, or prove a different paid cutoff;
terminal zero digits alone do not erase incoming conductors.
