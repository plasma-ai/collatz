---
name: theory/models_computation/L9885_dyadic_pattern_deviations
desc: "For widths one through six, exact dyadic period deviations span the full zero-total de Bruijn flow space and have a positive zero dependence."
tags: []
sources: []
id: L9885
statement: |
  For k in {1,...,6}, put r=2*3^(k-1). For d=11,...,10+r and
  A in {{1,3},{5,7}}, let c_(d,A)(w), 0<=w<3^k, count integers x with
  ceil(w*2^d/3^k)<=x<ceil((w+1)*2^d/3^k) and x modulo 8 in A.
  Put D_(d,A)=3^k c_(d,A)-2^(d-2) 1. These are zero-total balanced
  flows on the ternary k-block de Bruijn graph. The r vectors with A={1,3}
  have rational rank r, equal to the dimension of that flow space. The sum
  of all 2r vectors from both cosets is zero. Consequently their nonnegative
  real cone is the entire zero-total balanced flow space.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9885_dyadic_pattern_deviations

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9885_dyadic_pattern_deviations/_proof|_proof]]: Author-recorded argument, with exact scope and remaining limitations.

[[theory/models_computation/L9885_dyadic_pattern_deviations/evidence/_index|evidence/]]: Exact dyadic interval counts, flow equations, rational ranks and positive dependence.

***

The [proof](_proof.md) identifies the integer interval counts with exact
cyclic ternary period counts and reduces the bounded-width assertion to
finite rational linear algebra.

**Standing: author-recorded, tier 0.** The widths are exactly 1 through 6.
No extrapolation to all widths or to full finite-machine count vectors is
claimed. The native source/quotient realization of these directions is a
separate part of the [[theory/models_computation/L9888_guarded_pattern_energy_barrier/_index|guarded pattern-energy argument]].

## Verification

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L9885_dyadic_pattern_deviations/evidence/main.py

Both modes recompute every declared vector, every flow equation, the exact
rational ranks, and the positive all-one dependence. Direct small-period
enumeration checks the interval formula separately. No stored matrix rank
or cached summary is read.

## Roadmap

The stated finite-width span has no mathematical gap. Full dense-machine
periodic span or complete contrast detection remains open and would address
a different certificate class.
