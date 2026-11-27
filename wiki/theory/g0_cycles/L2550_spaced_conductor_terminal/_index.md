---
name: theory/g0_cycles/L2550_spaced_conductor_terminal
desc: "A spaced rational cycle is terminal in its conductor-divisor class and for dyadic polynomial transport through degree 103073."
tags: []
sources: []
id: L2550
statement: |
  Let b_j=ceil(46(j+1)/29)-ceil(46j/29), 0<=j<29. Its positive
  rational 3x+1 cycle has primitive odd period 29, conductor
  D=1738366812781=39409*44110909, minimum at least 1, and consecutive
  sorted phase gaps at least 2. No nontrivial positive rational cycle
  whose conductor divides D has smaller lexicographic rank
  (primitive odd period, maximum). Moreover, no polynomial of total
  degree at most 103073 over Z[1/2] in its phases evaluates to a phase
  of a nontrivial positive rational cycle of smaller rank. Nontrivial
  means the cycle does not contain 1.
status: proved
tier: 0
depends_on: [L2549]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:30:30Z
---

# theory/g0_cycles/L2550_spaced_conductor_terminal

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2550_spaced_conductor_terminal/_proof|_proof]]: Exact host counts and lifted prime orders exclude conductor-divisor and bounded-degree descents.

[[theory/g0_cycles/L2550_spaced_conductor_terminal/evidence/_index|evidence/]]: Exact minimax samples, conductor-host enumeration, prime-square lifts and bounded CRT controls.

***

**Dependency role.**
[[theory/g0_cycles/L2549_balanced_word_minimax/_index|Balanced minimax]]
excludes all smaller maxima at the same counts. The remaining counts and
prime-square thresholds are checked by exact integer arithmetic.

**Standing.** Author-recorded proof and finite evidence, tier 0. No independent
review or whole-pillar solution is claimed. Read [_proof.md](_proof.md).
From the repository root run `uv run --no-sync python -O wiki/theory/g0_cycles/L2550_spaced_conductor_terminal/evidence/main.py`.

The [[research/g0_cycles/higher_support_literal_descent/conductor_terminal|selection analysis]]
explains the refuted rational-uniform statements and the surviving ordinary
selector. The obstruction does not exclude arbitrary polynomial degree.

## Roadmap

The stated bounded-degree result is complete at author standing. Whether a
smaller cycle exists with conductor supported on the same two primes at
arbitrary powers remains open here. Ordinary-source descent also remains open.
