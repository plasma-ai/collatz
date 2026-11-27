---
name: theory/g0_cycles/L12769_paid_seed_conductor_transport
desc: "Proper-arc determinants give the exact conductor gcd of a paid phase-difference seed."
tags: []
sources: []
id: L12769
statement: |
  Let a primitive positive exponent word of length K>=2 have D>0,
  G=gcd(N0,D), c=D/G and native phases X_i=N_i/G. For distinct cuts i,j
  let Delta=|N_j-N_i|, Q=2^v2(Delta)3^v3(Delta), and Y=Delta/(QG).
  Then Y is a positive odd integer. For the proper forward arc i to j
  of length p and sum s, gcd(Y,c)=gcd(2^s-3^p,c). Each actual step
  Ynext=(3Y+c)/2^v2(3Y+c) preserves this gcd. Every actual prefix f
  of length h and sum F satisfies QG2^F Y_h=3^h Delta+QD N(f).
  In particular arrival at Y_h=c requires c|(2^s-3^p), and when Y=cz
  the orbit is c times the ordinary orbit of the positive odd integer z.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T17:29:38Z
updated: 2026-10-29T17:34:41Z
---

# theory/g0_cycles/L12769_paid_seed_conductor_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12769_paid_seed_conductor_transport/_proof|_proof]]: Proper-arc determinants give the exact conductor gcd of a paid phase-difference seed.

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
