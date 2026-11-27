---
name: theory/g0_cycles/L12771_weighted_cyclic_past_packing
desc: "Exponent mass gives a nonbinary cyclic-past width bound without a bounded alphabet."
tags: []
sources: []
id: L12771
statement: |
  Let a primitive odd integer cycle for positive odd forcing c and
  multiplier3 have K phases, positive exponent sum A with A/K<=8/5,
  and width W=max X_i-min X_i. For every integer r>=1,
  K/65 <= binom(13r,8r)*(1+floor(W/(2*3^(8r)))). Put
  B=(13^13/(8^8*5^5))^(1/8)<3 and gamma=log(3)/log(B)>1.
  If K>=130*B^8, then W>=(2/3^8)*(K/130)^gamma.
  Every nontrivial positive ordinary cycle meets A/K<8/5 because its
  minimum is at least33. No upper bound on W is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T17:29:38Z
updated: 2026-10-29T17:34:41Z
---

# theory/g0_cycles/L12771_weighted_cyclic_past_packing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12771_weighted_cyclic_past_packing/_proof|_proof]]: Exponent mass gives a nonbinary cyclic-past width bound without a bounded alphabet.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
retained exact evidence support the stated scope. No independent review
or arbitrary ordinary-source supplier is asserted.

**Conventions.** Here $c$ is the actual positive odd forcing in
$X\mapsto(3X+c)/2^{v_2(3X+c)}$ and need not be a reduced conductor.
A primitive cycle has distinct odd phases; $K$ is their count, $A$
the sum of their exact positive exponents, and $W$ their width.
The ordinary corollary concerns positive cycles at actual $c=1$.

**Role in the argument.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/_index|The complete-source selection sketch]]
uses these paid-orbit and counting results at their exact scopes.
The binary and independent nonbinary ordinary selectors remain open.

**How to verify.** Read the proof and run, from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/main.py --section excursions
```

The [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/_index|shared evidence account]]
states its exact input paths, finite coverage, runtime and limitations.
Finite checks do not replace the written proof of a universal statement.

## Roadmap

The stated supporting result is complete at author standing. No arbitrary
ordinary-source exclusion follows without the selector in the linked sketch.
