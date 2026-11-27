---
name: theory/g0_cycles/L12770_adaptive_dyadic_floor_criterion
desc: "An unbounded dyadic residue floor detects nonintegrality exactly, including on complete paid sources."
tags: []
sources: []
id: L12770
statement: |
  For odd positive integers Y,c, let r_n be the odd representative of
  Y*c^(-1) modulo2^n in[1,2^n). Some r_n exceeds Y/c if and only if c
  does not divide Y. If an actual positive native prefix from Y at forcing c
  has exponent sum F and endpoint strictly below c, then r_(F+1)>Y/c.
  For a primitive positive exponent source with D>0 and A<2K, existence of
  such a floor for at least one fully stripped raw phase-pair seed is equivalent
  to its native conductor c being greater than1.
status: proved
tier: 0
depends_on: ["L12769"]
created: 2026-10-29T17:29:38Z
updated: 2026-10-29T17:34:41Z
---

# theory/g0_cycles/L12770_adaptive_dyadic_floor_criterion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12770_adaptive_dyadic_floor_criterion/_proof|_proof]]: An unbounded dyadic residue floor detects nonintegrality exactly, including on complete paid sources.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
retained exact evidence support the stated scope. No independent review
or arbitrary ordinary-source supplier is asserted.

**Conventions.** For a positive exponent word, $K$ is its length,
$A$ its sum, $N$ the numerator of $(3^K x+N)/2^A$, and
$D=2^A-3^K$. When $D>0$, put $G=\gcd(N,D)$ and $c=D/G$;
native odd phases are the rotated numerators divided by $G$.
Ordinarity means actual $c=1$. A primitive word is not a proper power.
In the first two clauses, $c$ is any positive odd integer forcing;
the last clause specializes it to the native conductor of a source.

**Role in the argument.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/_index|The complete-source selection sketch]]
uses these paid-orbit and counting results at their exact scopes.
The binary and independent nonbinary ordinary selectors remain open.

**Dependency roles.** [[theory/g0_cycles/L12769_paid_seed_conductor_transport/_index|L12769 supplies complete payment and the adjacent determinant gcd used for the source corollary]].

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
