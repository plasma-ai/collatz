---
name: theory/spine_potential/L11968_adaptive_band_cut_supplier
desc: "A uniform construction of paid signed-defect boundaries and their preceding windows remains an alternative sufficient nondivergence supplier."
tags: []
sources: []
id: L11968
statement: |
  For q=1/4 and the quantities of L11965, for every K>8 there exist
  finite integers b_K>=0 and real A_K>=0 such that
  C(K,b_K,A_K)<=9/10 and u_t(K)<=9/8 for every 0<=t<K+b_K.
  All original and comparison-law futures and prices in C are retained.
status: open
depends_on: ["L11960", "L11965"]
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:27:25Z
---

# theory/spine_potential/L11968_adaptive_band_cut_supplier

[[theory/spine_potential/_index|..]]

***

**Standing.** Open. No verification tier or keystone classification is claimed.

L11965 proves that this assertion, with the certified Base(8), implies
the uniform band bound and L529. Three complete finite certificates
with A=0 are given by L11960. They pay the future before every
original source reaches {1,2}, but in those examples every image has
already descended below its birth band. No independent uniform
descent theorem is obtained from them.

The raw choice b_K=10K is the refuted assertion
[[theory/spine_potential/L11966_linear_raw_reset_clock/_index|L11966]],
whose counterexample is the positive source 63728127. A universal shallow
pointwise comparison without a paid remainder is also excluded by
L11964. Neither obstruction refutes the adaptive statement above.
The remaining input is a construction of b_K,A_K and a bound on the
whole finite preceding window, without assuming the descent or
periodicity that the consumer is intended to prove. The signed
class ratios in L11963 specify another possible boundary condition,
but neither their uniform capacity nor an adequate merger time is
known here. No necessity for L529 is claimed.

**Dependencies.**

- [[theory/spine_potential/L11960_finite_band_renewal_certificates/_index|L11960]]: Exact radical enclosures certify the complete small-band base, FF for band 9, and three paid delayed reset boundaries.
- [[theory/spine_potential/L11965_delayed_band_renewal_consumer/_index|L11965]]: An explicitly paid positive remainder of the transported signed defect yields a delayed renewal with both clocks earlier than the target.

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated infinite estimate remains open at the exact missing input above. Finite certificates are not an all-band proof.
