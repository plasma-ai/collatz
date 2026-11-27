---
name: theory/g0_cycles/L12768_large_raw_seed_excursion
desc: "A complete binary source has all raw pair seeds above 35c and an actual strict subunit excursion."
tags: []
sources: []
id: L12768
statement: |
  Let w be the binary word in the phase-local evidence asset mod12_word.json
  with zero-based letters 15517 and 15576 interchanged. It is primitive with
  (K,A,G)=(15601,24727,1) and E=b=9126. For its rotated numerators N_i,
  put U_ij=|N_j-N_i|/(2^v2(N_j-N_i) 3^v3(N_j-N_i)). The minimum U is
  (N_15569-N_15583)/2^19=(N_15579-N_15593)/(2*3^10), with
  35.84966651<U/D<35.84966652. Thus every raw native seed U_ij/G exceeds
  35c. Nevertheless the exact native orbit from U/G has first strict
  subunit crossing at step11 with word13122131324, sum23 and numerator1860191;
  its endpoint/c lies in(0.97880981,0.97880982). The segment at positions5..8
  has word131 and even error epsilon=Y8-Y5 satisfying
  5Y5=31c-32epsilon, -1.85c<epsilon<-1.84c and every segment state>10c.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T17:29:38Z
updated: 2026-10-29T17:34:41Z
---

# theory/g0_cycles/L12768_large_raw_seed_excursion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12768_large_raw_seed_excursion/_proof|_proof]]: A complete binary source has all raw pair seeds above 35c and an actual strict subunit excursion.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
retained exact evidence support the stated scope. No independent review
or arbitrary ordinary-source supplier is asserted.

**Conventions.** For a positive exponent word, $K$ is its length,
$A$ its sum, $N$ the numerator of $(3^K x+N)/2^A$, and
$D=2^A-3^K$. When $D>0$, put $G=\gcd(N,D)$ and $c=D/G$;
native odd phases are the rotated numerators divided by $G$.
Ordinarity means actual $c=1$. A primitive word is not a proper power.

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
