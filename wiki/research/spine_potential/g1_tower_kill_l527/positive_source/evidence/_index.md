---
name: research/spine_potential/g1_tower_kill_l527/positive_source/evidence
desc: Exact finite reciprocal, Gram, local-center, weighted-source and interval-minimum tests with full primitive normalization and controls.
tags: []
sources: []
created: 2026-10-27T08:16:24Z
updated: 2026-10-27T08:16:24Z
---

# research/spine_potential/g1_tower_kill_l527/positive_source/evidence

[[research/spine_potential/g1_tower_kill_l527/positive_source/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/positive_source/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/positive_source/evidence/main.py
```

The entry point reruns every listed finite domain and propagates every failure,
including under optimized Python. It uses the installed Python standard
library and python-flint. Generated data and logs go only to ignored `output/`
or the explicit `--outdir` directory. The expected runtime is under a minute
on a development machine. Cached outputs are removed before their program
runs and are never inputs to a proof check.

| Program under `util/` | Mathematical coverage |
| --- | --- |
| `source_reciprocal.py` | All 924 sections from seven actual signed/multiplier sources, truncation orders 0 through 32, and powers 1 through 4; original Newton face, exact clearing, full content, actual degree and nonzero original value. |
| `source_moments.py` | All 360 Gram certificates on six sources, n=1,2,3,4,6, L=n+1 or 2n+2, and six centers; full least-squares identity, primitive precision, zero-center prime costs, and actual source controls. |
| `source_moment_crt.py` | The declared n=2,3,4 ramp/curved node-collision primes, powers 1 and 2 and three collision choices, with exact CRT and rational reconstruction; negative gain is checked after complete normalization. |
| `source_moment_hensel.py` | Both projective center charts on ramp, curved and seed-27 cuts, n=1,2,3 and both lengths, through 64 normalized bits; accepted discs are checked coefficientwise, and source stability and full reconstruction costs are paid. |
| `source_moment_functionals.py` | All 2889 specified bounded rational functionals on ramp, curved and seed-27 cuts; the complete quadratic pair, extended-source order and primitive height. |
| `source_weighted_quadratic.py` | Source-coordinate variance identities, four dyadic-congruence budgets at each of L=3,5,7,10,14, weighted reduced vectors and their pairwise sums, plus the declared small native boxes; actual plus, minus and multiplier-five controls. LLL generates candidates and does not certify a global minimum. |
| `source_positive_cone.py` | Signed Euclidean floor sums checked by direct enumeration, all 630 interval optima at every residue through modulus 64 for five intervals, and 42 source optima; witness recovery, zero count below the minimum, and full-content precision. |
| `source_quadratic_image.py` | Exact rational determinant and signature identities in five and six functional coordinates, and the weighted-node interpolation identity. It does not prove the external Meyer theorem. |

The three accepted fixtures in `assets/interval_witnesses.json` specify
source, cut, external order, primitive image, full content and primitive
order. They retain the nontrivial three-node weighted witness, the ramp's
133-to-126 bit normalization, and the actual seed-27 value of order 56.
Every fixture is regenerated from its source and checked against the
mathematical quantities, not a file digest.

All integer and rational claims are checked exactly. Logarithms in generated
diagnostics are descriptive and are never used to decide an inequality.
The actual seeds retain their single original chart bank; formal ramp and
curved words provide compatible two-adic sources only. The minus-map test
permits an exact zero where its compatible sign requires one, and the
multiplier-five test recomputes its own source and denominators.

This supports the finite constructions and examples in the
[[research/spine_potential/g1_tower_kill_l527/positive_source/_index|positive-source argument]].
The all-order bounds have their own written proofs in L3594-L3595.
L3596 explicitly consumes a published, statement-checked external premise.
None of the programs establishes cofinal H1 growth, an infinite positive
integer realizer, a theorem about every reduced lattice basis, or an
independent verification tier.
