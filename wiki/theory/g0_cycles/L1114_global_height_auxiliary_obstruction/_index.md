---
name: theory/g0_cycles/L1114_global_height_auxiliary_obstruction
desc: "Primitive decorated rational words admit no nonzero auxiliary within the global integer-window height budget, for any dyadic modulus."
tags: []
sources: []
id: L1114
statement: |
  For every integer r>=7, specialize the decorated word of L1143
  to base gaps (1,2,2), p=r and s=r+1. It is primitive and nonintegral,
  with N=10r(r+1), K=6r(r+1), D=2^N-3^K>0. Put
  B=floor(2^(N-K)(3^K-2^K)/D)+1 and let rho_i be its rotated
  numerators. For every dyadic M and every integer vector c,
  if M divides c.rho and norm_1(c)*(B-1)<M, then c.rho=0.
  Thus a global-height nonzero auxiliary need not exist even for a
  primitive nonintegral rational word, regardless of the chosen modulus.
status: proved
tier: 0
depends_on: ['L1143']
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T21:43:31Z
---

# theory/g0_cycles/L1114_global_height_auxiliary_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1114_global_height_auxiliary_obstruction/_proof|_proof]]: Primitive decorated rational words admit no nonzero auxiliary within the global integer-window height budget, for any dyadic modulus.

[[theory/g0_cycles/L1114_global_height_auxiliary_obstruction/evidence/_index|evidence/]]: Reconstructs the r=8 primitive decorated word, all rotations and its exact closed form; checks the global-height obstruction and the word-height two-coordinate repair.

***

**Standing.** Author-recorded proof, tier 0. The universal assertion is
proved in [_proof.md](_proof.md); finite evidence checks the explicit
r=8 word and a repair using its actual rational height.

**Dependency role.**
[[theory/g0_cycles/L1143_decorated_denominator_family/_index|L1143
supplies the precise decoration, primitivity, nonintegrality and denominator
bound]]. The obstruction concerns the global-height sufficient condition
described by [[theory/g0_cycles/L1113_auxiliary_height_criterion/_index|L1113's
auxiliary criterion]]; that reference supplies context, not a premise
needed by the proof below.

## Evidence

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1114_global_height_auxiliary_obstruction/evidence/main.py
```

It reconstructs all 720 bits and rotations of the r=8 word, verifies
primitivity, its closed form, reduced denominator, numerator bound, and
an explicit two-coordinate separator for its smaller word-specific height.
No large input asset or discovery search is needed. Runtime is seconds.

## Roadmap

The obstruction is complete at author standing. It does not refute a
word-specific-height separator or a result restricted to actual integer
paths. [[theory/g0_cycles/L1148_compact_return_window/_index|L1148's
canonical-window cutoff separately removes this family]]; a filtered
argument must still handle the denominator-one case it aims to exclude.
