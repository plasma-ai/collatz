---
name: theory/g0_cycles/L2652_canonical_lift_inversions
desc: "Canonical exponents stay binary at every ordinary height; integer numerator inversions have an exact dyadic defect."
tags: []
sources: []
id: L2652
statement: |
  For a positive literal 3x+b cycle with b>0 and minimum m>b,
  let M be the maximum, h_i=floor(log_2(M/x_i)), Z_i=2^h_i*x_i,
  and v_i=e_i+h_i-h_(i+1). Then v_i is 1 or 2, with no bound on h_i.
  For two positive integer lifts Z<Z' with heights h=nu_2(Z),
  h'=nu_2(Z'), if 3Z+2^h>3Z'+2^h', then H=h-h'>=3 and
  Z'-Z=2^h'*d with d positive odd and 3d<2^H-1. Their odd parts
  satisfy y=2^H*x+d. Under ordinary odd iteration, put
  a=nu_2(3x+1), c=nu_2(3y+1). Then H'=H+a-c>=2 and
  d'=(3d+1-2^H)/2^c is a negative integer, with y'=2^H'*x'+d'.
  The single ordinary trajectory starting at 27 contains the inversion
  x=5,y=161 and the defect transition (H,d)=(5,1)->(7,-7).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:13:17Z
---

# theory/g0_cycles/L2652_canonical_lift_inversions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2652_canonical_lift_inversions/_proof|_proof]]: Canonical exponents stay binary at every ordinary height; integer numerator inversions have an exact dyadic defect. Argument and scope.

***

The first clause covers every nonfixed ordinary cycle because its
minimum exceeds 1. It does not imply an order-preserving rank map.
The local counterexample is an orbit segment, not a countercycle.

**Standing.** Author-recorded mathematics by Plasma AI, tier 0;
no independent review or Lean warrant. Read [_proof.md](_proof.md)
and run, from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/_index|evidence contract specifies the exact inputs and complete finite checks]].

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/trace_integrality/ordinary_cofactor/_index|ordinary-source sketch keeps target selection and uniform return exclusion open]].
