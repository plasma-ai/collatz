---
name: theory/spine_potential/paid_excursion/L8988_original_source_core_price
desc: "Exact symbolic positive originals refute the constant-one source-core coefficient price."
tags: []
sources: []
id: L8988
statement: |
  For every positive integer m, write m+1=2^a*3^b*d with a,b>=0 and
  d>=1 coprime to 6. Along its shortcut 3x+1 orbit let
  lambda_u=3^(#{j<u:x_j odd})/2^u and
  sigma(m)=min{u>=1:lambda_u<1}, with infinity if absent. For every
  u divisible by four with 0<=u<sigma(m),
  lambda_u/(u+1)<=(3/2)^a*(b+1)^(2/3)*(d+1).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T04:56:08Z
---

# theory/spine_potential/paid_excursion/L8988_original_source_core_price

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8988_original_source_core_price/_refutation|_refutation]]: Eight exact aligned counterexamples to the original source-core price.

***

The stated constant-one price is false on the unchanged positive original
m=2^4*3^100634785-1 at aligned time u=164, with o_u=122 and every
prefix live. Seven exact originals give eight retained failures.
The [[theory/spine_potential/paid_excursion/L8988_original_source_core_price/_refutation|integer comparisons and literal-admission argument]]
give the refutation without constructing the enormous original in memory.
The source coordinates, not those of a modular representative, pay the price.

This refutes the explicit supplier, not L529. All eight cubed violation
ratios are below eight, so these witnesses do not even refute twice the
stated price. They do not establish infinitely many failures or rule out
every exponent below one. The [[research/spine_potential/paid_excursion/source_budget|corrected suppliers and their scope]]
state the remaining arithmetic question.

## Verification

Author-recorded refutation, tier 0. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py --quick`.
The exact inputs are retained in evidence/assets/price_counterexamples.json
under the linked [[research/spine_potential/paid_excursion/evidence/_index|evidence owner]]. No independent tier is asserted.

## Roadmap

The statement is refuted. The [[research/spine_potential/paid_excursion/_index|whole-target sketch]] uses open
replacement prices and does not consume this false universal inequality.
