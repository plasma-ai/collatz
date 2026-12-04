---
name: theory/models_computation/L11186_quadratic_kernel_flag
title: "Exact local coordinate ideals in the quadratic kernel flag"
desc: "The flag has explicit binary and ternary coordinate ideals, but its Euclidean geometry also contains projection factors."
tags: []
sources: []
id: L11186
statement: |
  Use L11178's A,W and Gamma. For n<=j<=d let Gamma_j be its
  kernel restricted to columns 0,...,j, and g_j the positive
  generator of the possible j-th integer coordinates in Gamma_j.
  Then g_j is odd and
  v3(g_j)=8binom(n,2)+30n+sum_(t=0..n-1)epsilon_(J+j-n+1+2t).
  Every nonzero lambda whose highest nonzero coordinate is j obeys
  log_2||W lambda||_infinity >=
  (8log_2(3)-10)(binom(j,2)+Jj)+(8binom(n,2)+30n)log_2(3).
  If E_j is the real span of W Gamma_j and e_j the j-th unit
  vector, then det(W Gamma)=product_(j=n..d)
  W_j*g_j/||P_(E_j)e_j||_2.
status: proved
tier: 0
depends_on: [L11178, L13280]
created: 2026-10-29T00:00:00Z
updated: 2026-12-04T02:10:50Z
---

# Exact local coordinate ideals in the quadratic kernel flag

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11186_quadratic_kernel_flag/_proof|_proof]]: Rightmost ternary pivots determine coordinate ideals; orthogonal quotient distances recover the whole covolume.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
[[theory/models_computation/L13280_quadratic_source_full_spark/_index|L13280's binary leftmost pivot and its integral Cramer basis]]
and [[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178's matrix, weights and saturated kernel]].

The i-th successive minimum has the displayed lower bound with
j=n+i-1. At d=ceil(5n/3), J=floor(12n/5), the last minimum's
leading lower bound exceeds L11179's first-minimum coefficient, but
remains below L11182's affordable threshold. Neither a contradiction
nor a useful upper bound follows.

**Metric limitation.** The projection factors cannot be discarded.
For the saturated kernel {(-1001x-y,x,y):x,y in Z}, with
W=(1,1,1/q), the two coordinate-ideal generators are both 1,
but every vector of weighted norm at most 10 has x=0. Thus small
flag generators and trivial scalar residues do not supply a short
odd-x vector. The exact replacement is the
[[theory/models_computation/L11185_weighted_odd_dual_distance/_index|full weighted dual distance]].
This example is not the actual source kernel.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part profiles
```

The finite grid checks all square minors and the coordinate ideals
for n=1,...,5 on four tapes and the corresponding profile controls.

## Roadmap

The local coordinate ideals and covolume identity are proved. A bound
for the metric lift, the full dual distance, or the other-prime
parts of these ideals remains open.

- [ ] The proof's ternary pivot argument needs the 3-adic valuation of each
  entry, v3(A_(t,j))=-8tj-30(J+t+j)-E_(J+t+j)-15. No statement carries that
  formula. It is a step of L11178's proof, and L13280 states only the 2-adic
  valuations. A derivation of the formula on this claim's proof page, or a
  clause for it in a statement, would close this.
