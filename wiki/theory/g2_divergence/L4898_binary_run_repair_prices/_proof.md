---
name: theory/g2_divergence/L4898_binary_run_repair_prices/_proof
title: "Exact prices for a first-switch source repair: proof"
desc: "The complete run and the original coset determine exact repair prices; finite witnesses defeat both a uniform first-switch contraction and its immediate continuation."
tags: []
sources: []
created: 2026-10-28T19:15:00Z
updated: 2026-10-28T19:15:00Z
---

# Exact prices for a first-switch source repair: proof

***

Use qz'=pz+R e and z=106 modR. The recurrence along a constant
run is z_t+e=(p/q)^t(z+e). The last congruence in the statement
means its next symbol is 1-e, since z_r=p^r a-e must be
-(1-e) modulo q. In particular a is odd. The positive contraction
H=2z-z' has correction R(2e_k-e_(k+1)); it keeps the first r-1
symbols and first fails at the switch, with digit -R or 2R.

The same r-1 symbols impose one residue modulo q^(r-1), and the
ordinary coordinate imposes the independent coset modulo R. Hence
every allowed change is Rq^(r-1)j with integral j, including negative
j when the resulting source remains positive. At the next block,
substitution and invertibility of p modulo q give the two classes
j=a and j=2a modulo q. Adding the full period Rq^r and selecting
the least positive representative in each class yields

~~~text
Y_same=q^r a-e=z,
Y_other=q^(r-1)(pa mod(Rq))-e.
~~~

The residue pa mod(Rq) is nonzero for 0<a<R. Since Rq=14720,
1<=a<=60 gives pa<Rq and Y_other>z. For 61<=a<=114 it equals
pa-Rq, which is positive and less than qa. This describes the
first repair only; it does not transfer the infinite suffix.

For a=37,e=0,r=297 both required congruences hold. The orders of
q modulo R and p modulo q are 44 and 32, so their least common
multiple 352 preserves them. Thus every r=297+352m gives an
ordinary source x=(36z-251)/115 with actual prefix M1^r M0.
The repair classes have least nonnegative j=37,74; subtracting q
from either makes Y negative. Their least positive outputs are
z and 243*37*q^(r-1)>z. Literal parity replay is retained for
r=297,649,1001. The formula proves the entire family.

For a=111,e=0,r=156 the smaller output is 12253*q^155.
For a=97,e=1,r=328 it is 8851*q^327-1. Both originals satisfy
the two run congruences and have r+1 legal blocks. Direct exact
evaluation of each repaired r-block path gives terminal residue
21 or 118 modulo128, respectively. Neither is 0 or 127, the
legal residues in z coordinates. Retaining the repaired r-block
prefix and the ordinary coset costs Rq^r per additional unit.
Each original and each smaller source lies strictly between 0
and Rq^r. A negative unit makes the repaired source negative;
a positive unit exceeds the original. The exact modular computations
and literal parity paths are retained in the shared evidence.

These are finite ordinary witnesses against a universal repair rule,
not infinite GE_bin counterexamples. At a cut t blocks after a fixed
original n, the change Delta z=Rq^K j corresponds to Delta x=36q^K j
and, using q^t x_t=p^t n+B, to

~~~text
Delta n=36q^(t+K)j/p^t.
~~~

It must be an integer to preserve that original prefix. A new source
at a cut is not a free alteration of the earlier original. Alternatively,
a least-positive-interior-source descent must separately prove that
the repaired interior source has an infinite legal continuation.
