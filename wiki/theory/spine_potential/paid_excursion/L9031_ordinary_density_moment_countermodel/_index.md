---
name: theory/spine_potential/paid_excursion/L9031_ordinary_density_moment_countermodel
desc: "A non-native finite stopping profile preserves every fixed stopping density and the finite-precision tails but has a divergent capped eighth mean."
tags: []
sources: []
id: L9031
statement: |
  Let sigma(n) be the native positive shortcut-three coefficient
  stopping time, allowing infinity, and put L(n)=max(1,floor(log2 n)),
  g(n)=min(sigma(n),L(n)). Define s(n)=g(n) off the perfect cubes,
  and s(n)=max(g(n),ceil(n^(1/10))) at perfect cubes. Then s is
  computable, finite, and1<=s(n)<=n. For every fixed integer t>=0 and every
  fixed arithmetic progression, {s(n)>t} and {sigma(n)>t} have
  the same conditional natural density. With a=483/500, every
  integer X>=2 and integer0<=t<=floor(log2 X) satisfy
  X^(-1)#{1<=n<X:s(n)>t}<=2a^t. Nevertheless at X=2^(66r), r>=1,
  X^(-1)sum_(1<=n<X)min(s(n),X^(1/11))^8>=2^(4r-1).
  This profile is not native: s(8)=2 while sigma(8)=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:03:05Z
---

# theory/spine_potential/paid_excursion/L9031_ordinary_density_moment_countermodel

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9031_ordinary_density_moment_countermodel/_proof|_proof]]: Author proof of L9031 with its precise domain and controls.

[[theory/spine_potential/paid_excursion/L9031_ordinary_density_moment_countermodel/evidence/_index|evidence/]]: Exact finite tests supporting L9031, with the infinite scope left to its proof.

***

This result is author-recorded. It establishes only its stated
conditional conclusion or countermodel, with no independent verification
and no proof of L529. Read [the full argument](_proof.md).



## Verification

From the repository root run
`uv run --no-sync python -O wiki/theory/spine_potential/paid_excursion/L9031_ordinary_density_moment_countermodel/evidence/main.py`.
The [evidence scope](evidence/_index.md) distinguishes the finite tests
from the all-horizon argument.

## Roadmap

The stated proposition has an author proof. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/_index|arithmetic continuation analysis retains the unresolved source price and ordinary tail]].
