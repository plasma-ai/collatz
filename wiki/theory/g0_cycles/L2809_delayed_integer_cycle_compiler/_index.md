---
name: theory/g0_cycles/L2809_delayed_integer_cycle_compiler
desc: "Finite compatible cycle rows extend to a positive integer binary map with input delay; the prime control has an eight-bit realization."
tags: []
sources: []
id: L2809
statement: |
  Let x_i be finitely many distinct odd integers, let y_i be odd
  integers with y_i>0 whenever x_i>0, and let h>=0. There is a finite
  binary transducer with h bits of initial input delay, thereafter one
  output bit per input bit, inducing f:1+2Z_2->1+2Z_2 with f(x_i)=y_i
  and positive integer output on every positive odd integer, if and
  only if v_2(y_i-y_j)>=v_2(x_i-x_j)-h for every pair. Here v_2(0)
  is infinity. Such an f satisfies v_2(f(x)-f(z))>=v_2(x-z)-h.
  In particular, for p=186793, d=13p, the native integer cycle with
  exponent word (1^12,2,3,7) maps phasewise to p*(211,323,491,743,1121)
  repeated three times with minimum delay h=8. Its primitive period
  decreases from 15 to 5 and its maximum decreases. The specified
  identity control rows can be included with the same delay.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:38:48Z
---

# theory/g0_cycles/L2809_delayed_integer_cycle_compiler

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2809_delayed_integer_cycle_compiler/_proof|_proof]]: A prefix-filtering transducer extends compatible signed integer rows, with explicit zero-tail positivity and source inverses.

***

**Standing.** Author-recorded proof and exact finite construction, tier 0;
no independent review or Lean warrant. The [_proof.md](_proof.md) argument
proves the extension for supplied rows, including global integer positivity.
It does not supply a lower target cycle from an arbitrary ordinary source.

**Control rows.** Prescribe identity on all odd phases in the cycles through
1 under 3x+1; 5 and 17 under 3x-1; 13 and 17 under 5x+1; -1,-5,-17 under
3x+1; 19 and 187 under 3x+5; 211 under 3x+13; and 1 under 3x+125.
Their union contains 50 distinct integers. All are fixed by the constructed
map, independently of which forcing defined their control cycle.

**Scope.** Native forcing is 13p on the prime source and target. Unit
normalization changes the conductor from 13p to 13; neither normalized
cycle is ordinary. The map commutes with that native map on the source
cycle, not on every integer. A finite source-phase decoration gives a
cycle inverse; infinite global fibres are not excluded.

The [[research/g0_cycles/nonaffine_words/integer_codes/_index|weighted-return join]]
constructs these target rows from an actual weighted seed and retains its
literal inverse. Its uniform ordinary-source selection remains open.
The [[research/g0_cycles/nonaffine_words/integer_codes/evidence/_index|evidence contract]]
reconstructs all rows, transducers and guards without cached outputs.

## Roadmap

The supplied-row compiler is proved at author standing. The missing input
is a nontrivial lower-rank ordinary target selected from full source closure.
