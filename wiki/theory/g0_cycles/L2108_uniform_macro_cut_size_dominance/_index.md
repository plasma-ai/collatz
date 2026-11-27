---
name: theory/g0_cycles/L2108_uniform_macro_cut_size_dominance
desc: "A primitive rational seed-return word with bounded B runs defeats terminal-run numerator size dominance at every cyclic macro cut."
tags: []
sources: []
id: L2108
statement: |
  Let A(Y)=(531441Y+607537)/131072 and B(Y)=(59049Y+70025)/65536,
  with their literal paired seed realizations specified in the proof.
  For every finite word w over A,B having an odd number of macros and
  a positive affine fixed point, suppose its reconstructed positive
  rational Collatz word is primitive and its normalized half differences
  are ordinary integers. Set (a_j,b_j)=(17,12) at A and (16,10) at B,
  u=sum a_j, v=sum b_j, D=2^u-3^v>0, C=31976931744. For each cyclic
  macro cut i let T_i=sum_(j at A) 3^(sum later b)*2^(sum earlier a)
  in that rotation and let L_i count its terminal consecutive B macros.
  Then some cut satisfies D>C*T_i/3^(10L_i).
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T09:26:58Z
updated: 2026-10-26T10:22:00Z
---

# theory/g0_cycles/L2108_uniform_macro_cut_size_dominance

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/_refutation|_refutation]]: An exact compressed rational source has all seed values above the largest terminal B-run saving, defeating every cyclic cut comparison.

[[theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/evidence/_index|evidence/]]: Exact rational logarithm enclosures verify a compressed primitive rational counterword without expanding its enormous period.

***

The [refutation](_refutation.md) gives an explicit compressed word
$(AB^{13})^k(AB^{14})^\ell$ with odd $\ell$, integral difference data,
positive rational closure and the opposite strict inequality at every cut.
Ordinary integrality of the sum coordinate is not assumed or supplied.
Thus this refutes a size-only relaxation, not the integer selector.

**Standing.** Author-recorded refutation, tier 0. No independent verification
or cycle-exclusion conclusion is asserted. Exact logarithm intervals certify
the compressed input without expanding its enormous word.

The [[theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/_index|complete-block regrouping in L2107]]
nevertheless excludes this entire grouped composite family from ordinary
integrality under its qualified L328 input. This distinguishes a failed
cyclic cut rule from a failed global arithmetic approach.

**Evidence.** From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/evidence/main.py`.

## Roadmap

The stated uniform size comparison is refuted. The
[[research/g0_cycles/coupled_height_excursions/two_run_macros|global macro argument]]
retains complete-block regrouping as a repair. The uniform saving invariant
of [[theory/g0_cycles/L2109_recursive_pair_nonintegrality/_index|L2109]] applies
throughout its recursive-pair grammar; source coverage remains open.
