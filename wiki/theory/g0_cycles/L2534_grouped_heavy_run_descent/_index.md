---
name: theory/g0_cycles/L2534_grouped_heavy_run_descent
desc: "A literal maximum descent absorbs arbitrary V_1 runs after every V_r with r at least three, without exceptional conductor primes."
tags: []
sources: []
id: L2534
statement: |
  Put V_r=(1,1)(2,1)^(r-1)(3), and U_(r,j)=V_r V_1^j for r>=3,
  j>=0. Let a nontrivial positive ordinary 3x+1 cycle have a primitive
  odd exponent word that, after rotation, is a concatenation of such U
  units. At each unit boundary apply h(x)=(299x-301)/288. Replace U_(r,0)
  by (1,1,2)(2,1)^(r-3)(1,2,2,2), and, for j>=1, replace U_(r,j) by
  (1,1,2)(2,1)^(r-3)(1,2,2,1,2)(1,2,2)^(j-1)(1,3).
  The resulting word is a nontrivial positive ordinary literal cycle
  with the same presented length and exponent sum, primitive odd period
  at most the original, and strictly smaller maximum. More precisely,
  if M is the maximum odd source phase, the target maximum is at most
  max((299M-1147)/324,(897M-1213)/1024), which is less than M.
  Therefore its rank (primitive odd period, maximum) is strictly lower.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:51:11Z
---

# theory/g0_cycles/L2534_grouped_heavy_run_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2534_grouped_heavy_run_descent/_proof|_proof]]: Uniform grouped-unit identities, positive peak envelopes, full ordinary closure and descent against the original primitive rank.

[[theory/g0_cycles/L2534_grouped_heavy_run_descent/evidence/_index|evidence/]]: Exact grouped-unit identities, peak envelopes, rational two-prime witnesses and ordinary controls.

***

This excludes the stated grammar from a globally least hypothetical
nontrivial ordinary cycle. In particular it handles every cyclic word
in $V_1,V_3$ containing $V_3$, including sources singular at both seven
and seventeen. More generally it handles all $V_r$ words with no
$V_2$, apart from the pure $V_1$ word, whose cyclic point is $19/5$.
The whole cycle statement remains open.

**Standing.** Author-recorded proof, tier 0. The all-parameter argument
is in [_proof.md](_proof.md); no independent or Lean warrant is claimed.

**Verification.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2534_grouped_heavy_run_descent/evidence/main.py`.
The checker tests the finite affine identities supporting the induction,
the uniform peak envelopes, complete literal returns on retained words,
and the named ordinary controls. Its parameter grid supplements the proof.

## Roadmap

The restricted descent is complete at author standing.
The [[research/g0_cycles/higher_support_literal_descent/grouped_runs|grouping analysis]]
records why absorbing heavy runs changes the available target words,
and keeps the remaining mixed $V_2$ and reset coverage obligations explicit.
