---
name: theory/g0_cycles/L2292_short_circuit_descent_traps
desc: "Short additions of overlapping canonical circuits can trap norm descent above one, even from the unique minimum canonical triangle."
tags: []
sources: []
id: L2292
statement: "On the primitive positive rational cycle W2 held with L2289, the unique minimum-norm canonical lowbit triangle has support {1,7,12}. Repeatedly taking the least-norm primitive combination pC+qR, where R is a canonical triangle sharing at least two vertices with the coefficient support of C and 1<=|p|,|q|<=3, leads through the two uniquely minimizing vectors specified in the proof to C=-3e_1+29e_7+e_9-61e_12+34e_16, whose nonzero norm is strictly between 1 and 103/100. All 42280 such next combinations have nonzero value and strictly larger norm. On W1 the vector 3e_1+e_2-4e_3 has norm one and all 12740 such next combinations have nonzero norm greater than two. Thus nonincreasing short canonical addition, including nontrivial plateaus, is not a uniform strict-certificate selector. Both cycles nevertheless have four-point strict certificates."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:20:00Z
updated: 2026-10-26T23:48:13Z
---

# theory/g0_cycles/L2292_short_circuit_descent_traps

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2292_short_circuit_descent_traps/_proof|_proof]]: Exact neighborhoods of a unit trap and the trap reached by steepest short circuit addition.

[[theory/g0_cycles/L2292_short_circuit_descent_traps/evidence/_index|evidence/]]: Exact reconstruction and complete neighborhood checks for short-circuit descent traps and a nonmonotone escape.

***

This is an exact finite obstruction to a particular selection method, not
a counterexample to global four-point selection or to positive integer
Collatz. The four-point certificates that survive
[[theory/g0_cycles/L2289_global_lowbit_selector/_index|L2289's refutation]]
remain valid. The proof specifies the entire neighborhood, primitive
normalization, zero exclusions and the two traps.

The statement is author-recorded. The exact replay reconstructs both
literal rational cycles from the retained exponent words, checks the global
canonical minimum on W2, and exhausts the specified neighborhoods. It also
checks a four-state value-ideal obstruction inside W2 and the integer
3x-1 and 5x+1 controls.

## How to verify

Run from the repository root:

```
uv run --no-sync python -O wiki/theory/g0_cycles/L2292_short_circuit_descent_traps/evidence/main.py
```

The standard-library replay reads the L2289 exponent asset and the shared
exact reconstruction helper. It writes no files. Allow about half a minute.

## Roadmap

The specified descent rule is refuted. A different potential, nonlocal
selection, or a justified norm-increasing move is outside this obstruction.
None is supplied by the finite certificates themselves.
