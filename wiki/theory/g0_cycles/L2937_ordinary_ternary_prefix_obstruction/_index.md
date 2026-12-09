---
name: theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction
desc: "Unbounded ordinary minimum-guarded prefixes whose smaller ternary quotients reach one."
tags: []
sources: []
id: L2937
statement: |
  For every n>=1, put b=3^n+1, t=(2^(3^n)+1)/3^(n+1),
  Y=2^(n+1)t-1 and X=3Y+2. Then t is an odd integer prime
  to three. Under the positive odd 3x+1 map, Y has exact
  exponent word (1^n,b) ending at one, while X has exact
  prefix (1^n,2^n), with all its later 2n states strictly
  greater than X. At each source cut k=0,...,n, its unique
  integral quotient (X_k+r)/3 with r in {-2,0,2} is Y_k,
  and also reaches one. Thus arbitrarily long ordinary
  minimum guards and arbitrarily many initial cuts do not
  guarantee a nontrivial orbit for the depth-one quotient.
  The sources are open paths; no assertion about a closed
  nontrivial ordinary cycle or deeper quotients is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:52:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction/_proof|_proof]]: Exact quotient forcing, fixed-word correction and the uniform ordinary-prefix counterfamily.

[[theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction/evidence/_index|evidence/]]: Exact ordinary prefix witnesses, ternary forcing equations and native sign and multiplier controls.

***

**Standing.** Author-recorded proof, tier 0. The result refutes a proposed
prefix substitute for nontrivial cyclic target selection. It does not
refute that selection on a complete ordinary cycle.

The [proof](_proof.md) also gives the exact forcing of the ordinary ternary
quotient and explains why a periodic correction retaining the source word
can only recover the source itself. The [evidence](evidence/_index.md)
checks the displayed family, the forcing equations and the native controls.

The complete cyclic constructions in
[[theory/g0_cycles/L2936_ternary_return_descent/_index|L2936]]
retain the counts and full conductor that a prefix guard lacks. The
remaining problem is to select such a strict target from an arbitrary
closed ordinary source.

## How to verify

From the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction/evidence/main.py

All inputs are embedded. The argument is uniform in n; checking finitely
many n is only a check of its exact formulas.

## Roadmap

The stated prefix-substitute obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Selecting a strict cyclic target from an arbitrary closed ordinary source for [[theory/g0_cycles/L2936_ternary_return_descent/_index|the L2936 cyclic descent construction]] remains open.
