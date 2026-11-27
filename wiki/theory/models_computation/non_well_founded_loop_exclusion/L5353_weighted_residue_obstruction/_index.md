---
name: theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction
desc: "Exact carry ranks exclude positive weighted residue certificates at fourteen specified moduli, including singular digit maps."
tags: []
sources: []
id: L5353
statement: |
  Let m belong to {1,2,3,4,6,9,12,18,27,36,54,81,108,162}.
  For b=2,3 and 0<=d<b, let M_(b,d) send the residue basis vector
  e_j to exp(w_(b,d)(j)) e_(bj+d mod m), with all w finite real.
  Write F=M_(2,0), T=M_(2,1), A=M_(3,0), B=M_(3,1), C=M_(3,2),
  a=e_(1 mod m), and r the all-ones row. There is no such family with
  entrywise AF>=FA, BF>=TA, CF>=FB, AT>=TB, BT>=FC, CT>=TC,
  Aa>=Ta, Ba>=F^2 a, Ca>=TFa, rF>=r and rT>=rC, if either
  rF>r in every column or rT>rC in every column. The same exclusion
  holds for any strictly positive output row after diagonal conjugation.
  More precisely, the six weak carry inequalities force exact carries,
  whose log weights at each listed m have the form
  w_(b,d)(j)=alpha_b+h(bj+d mod m)-h(j).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T19:56:43Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction/_proof|_proof]]: Primitive aggregate support, finite exact carry ranks, and incompatible leading-unit and dynamic inequalities.

[[theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction/evidence/_index|evidence/]]: Exact prime-field ranks of the literal carry equations for the fourteen stated residue moduli.

***

The [proof](_proof.md) combines a trace argument, exact finite ranks of
the carry equations, and four boundary inequalities. The ranks are
recomputed from the literal carry rules by the local evidence. The
statement concerns exactly the fourteen listed moduli; the classification
for arbitrary m remains open here.

This tests a singular construction in the
[[research/models_computation/non_well_founded_loop_exclusion/_index|ordinary real loop-exclusion approach]].
When m has factors 2 or 3, some digit maps are singular, so the
[[theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction/_index|invertible exact-carry obstruction]]
does not settle this family. The trace argument is reproduced below and
requires no invertibility. Several contributing entries in a column,
zero or signed output coordinates, and different supports are outside
the weighted residue class.

Each canonical state has just one nonzero coordinate. Taking its
logarithm also makes this family a special max-plus construction; it does
not represent the general sum-product real branch.

## Verification

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction/evidence/main.py
```

The checker constructs the 6m by 5m integer carry matrix for every listed
modulus, verifies the explicit state-potential solutions, and recomputes
rank 4m-1 modulo the prime 1009. No solver banner or cached rank is used.
The transfer from modular rank to the real classification, and from that
classification to the boundary contradiction, is in the written proof.
Standing is proved, tier 0, without independent review or Lean.

## Roadmap

The finite-family classification and exclusion are complete. The exact
state-potential classification at arbitrary moduli remains open.
[[theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/_index|L5355 excludes a strict certificate at every modulus by applying its uniform-drop theorem to the one-path logarithmic value]],
without supplying that classification. Ordinary matrices with several
contributing paths remain outside the logarithmic max-plus reduction.
