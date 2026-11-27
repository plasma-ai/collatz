---
name: theory/g0_cycles/L2480_selective_lap_cone
desc: >-
  L2480: exact selective full-lap transport gives an interval criterion
  for a strict affine-cone comparison, with a conditional arithmetic
  certificate from a small positive gap.
tags: []
sources: []
id: L2480
statement: >-
  Let positive rational shared values satisfy 3y_i+1=2^e_i*y_(i+1)
  on a closed word of length K, with e_i positive integers. Put
  E=sum e_i, Q=2^E, P=3^K, D=Q-P and N=D*y_0. Then D,N are
  positive integers. Write an actual signed occurrence comparison as
  2^S*x=U_0*y_0+V_0, using its affine prefix weights in a common
  denominator 2^S. Move a selected set of its signed occurrences one
  full lap forward, with no occurrence collision, and let U_L be their
  original signed slope numerator. The new coefficients in denominator
  2^(S+E) are U_mix=Q*U_0-D*U_L and V_mix=Q*V_0+N*U_L.
  Thus U_mix>0 and V_mix>=0 exactly when
  -Q*V_0/N<=U_L<Q*U_0/D. Its right endpoint minus its left
  endpoint is 2^S*x/((1-P/Q)*y_0); the interval is empty when x=0.
  For any actual prefix, distinct subsets have distinct affine slope
  numerators. A coordinatewise comparable pair with strict slope
  increase has a positive value gap x. If 0<x<M and
  x belongs to M*Z_(6), where M=2^a*3^b, a,b>=0, and Z_(6)
  consists of rationals with denominator coprime to six, then
  core(x)=abs(x)/(2^v_2(x)*3^v_3(x))<1. Such a comparison is
  impossible when all shared values are integers.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:00:21Z
updated: 2026-10-27T09:00:21Z
---

# theory/g0_cycles/L2480_selective_lap_cone

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2480_selective_lap_cone/_proof|_proof]]: Literal affine coordinates, a unique dyadic slope, and the selective full-lap interval prove the conditional cone certificate.

[[theory/g0_cycles/L2480_selective_lap_cone/certificates|certificates]]: Explicit signed occurrence comparisons on small-denominator unit cycles, a mechanical word, and the retained long word check selective transport.

***

The [proof](_proof.md) constructs both affine coordinates from the literal
rows and derives the exact interval for selective transport. Its
[worked certificates](certificates.md) include a closed 15,601-state
example whose folded forcing is negative and becomes positive after
selective full-lap placement.

**Standing.** Complete author-recorded argument, tier 0. The finite
certificates have exact executable checks, without independent review or
formalization. Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_transport/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/cyclic_transport/evidence/_index|evidence
scope]] distinguishes certificate checks from exploratory finite absences.

**Scope.** The interval criterion consumes a comparison. It neither makes
an exact zero positive nor forces a permitted slope subset into a nonempty
interval. The [[research/g0_cycles/shared_integer_values/cyclic_transport/_index|shared-value
sketch]] isolates that supplier as the unresolved step toward L526.

## Roadmap

The transport and conditional arithmetic implications are closed at author
standing. The existence of a suitable comparison is separately open in
[[theory/g0_cycles/L2483_two_lap_cone_supplier/_index|L2483]], whose two-lap
bound is not a consequence of this claim.
