---
name: theory/models_computation/weak_proper_interpretations/L5325_frozen_quadratic_readout_obstruction
desc: "Two specified rational four-dimensional digit pairs admit no positive quadratic readout even on a finite shortcut window."
tags: []
sources: []
id: L5325
statement: |
  For each of the two exact rational four-by-four pairs F,T in evidence/assets/models.json, with initial row alpha=e1 and z(n)=alpha A_b(n), no positive definite symmetric H makes W(n)=z(n) H z(n)^T satisfy W(2m)>=W(m) and W(2m+1)>=W(3m+2) for all 1<=m<=128. Here A_0=F and A_1=T, evaluated in most-significant-first order below the leading 1.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:45:00Z
updated: 2026-10-26T21:56:18Z
---

# theory/models_computation/weak_proper_interpretations/L5325_frozen_quadratic_readout_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5325_frozen_quadratic_readout_obstruction/evidence/_index|evidence/]]: Exact deterministic finite checks supporting L5325; no numerical solver or cached success is used.

***

## Exact witnesses

The two matrix pairs are the records with denominators 10000 and 1000000
in `evidence/assets/models.json`. Their rational entries are inputs, not
approximations used by the checker. The asset also contains identities for
the windows 128 and 256 at each pair.

For each included weak comparison, let

    Delta_i=z(source)^T z(source)-z(target)^T z(target).

The retained nonnegative rational weights satisfy

    sum_i y_i Delta_i + sum_j v_j u_j u_j^T=0,
    y_i>=0, v_j>=0, sum_j v_j ||u_j||^2=1.

Every vector u_j is given exactly. Pair with a proposed positive definite
H. Each weak term has nonnegative trace pairing. The second sum is a
nonzero positive semidefinite matrix, so its pairing is strictly positive.
The displayed identity is therefore impossible.

For the denominator-1000000 pair at window 128, the weak comparisons are
O(38), E(67), O(68), E(72), E(76), O(77), O(89), O(104). The positive
semidefinite sum is diagonal with positive entries in coordinates 1,3,4.
The checker verifies all four identities with rational arithmetic and
checks their nonnegative weights and stated source bounds.

## Consequence and limits

Changing only H cannot repair either pair. An invariant-cone certificate
for that same pair and any positive quadratic H is consequently impossible.
The result does not exclude a neighborhood, every four-state pair, signed
nonquadratic readouts, or simultaneous changes to the matrices and H.
Failed local optimization of the latter problem supplies no stronger theorem.


## Standing and verification

Author-recorded, tier 0. No independent whole-statement verification is claimed.
Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5325_frozen_quadratic_readout_obstruction/evidence/main.py`
for the exact finite evidence described below. The executable checks
do not replace the universal parts of the proof.

## Roadmap

The stated result has no remaining gap. The construction needed for the
[[research/models_computation/weak_proper_interpretations/_index|whole boundedness sketch]] remains open.
