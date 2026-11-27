---
name: theory/models_computation/moving_scale_hubs/L5974_climbing_residue_multiplicity
title: "Climbing parity residues have unbounded ordinary first-hit multiplicity"
desc: "Common inverse-word residues can contain arbitrarily many distinct positive first hitters, even when the word multiplier is expanding."
id: "L5974"
statement: "For every positive integer m there exist a length t, odd count o with 3^o>2^t, and m distinct length-t parity words with that odd count whose affine constants have the same residue modulo 3^o. Arbitrarily large positive integer endpoints v realize these words as first hits from m distinct ordinary starts 0<n_i<v. More quantitatively, for each even count e some climbing residue has multiplicity at least (3/2)^(e+1)/(2e+2), with that same even count."
status: "proved"
tier: 0
depends_on: ["L5441"]
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T09:15:07Z
---

# Climbing parity residues have unbounded ordinary first-hit multiplicity

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5974_climbing_residue_multiplicity/_proof|_proof]]: Common inverse-word residues can contain arbitrarily many distinct positive first hitters, even when the word multiplier is expanding.

***

**Dependency role.** [[theory/models_computation/moving_scale_hubs/L5441_doubled_parity_horizon/_index|Exact finite parity coding]]
identifies each integer word with its affine formula. The argument is a
construction of ordinary first hitters, not a random inverse-word count.

The [[research/models_computation/moving_scale_hubs/inverse_limits|positive-window analysis]]
explains the scope: the result refutes an absolute multiplicity cap over all
climbing words and residues. It does not refute bounds with the additional
constraints \(n<R\) and \(v\ge R^\kappa\), nor does it sum all first-hit
depths for a fixed start.


The complete argument is in [[theory/models_computation/moving_scale_hubs/L5974_climbing_residue_multiplicity/_proof|the retained proof]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
reconstructs the declared finite witnesses and exact enclosures. Run:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --maximal-only
~~~

The infinite implication is a prose argument. Finite tests establish no
asymptotic upper estimate.

## Roadmap

Author-recorded at tier 0; no independent verification or proof of boundedness
is claimed. The associated upper suppliers remain open.
