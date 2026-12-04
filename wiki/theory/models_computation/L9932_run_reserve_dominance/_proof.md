---
name: theory/models_computation/L9932_run_reserve_dominance/_proof
title: "Native dominance obstructions for positive run reserves: proof"
desc: "Complete mixed-radix run moments and a specified ordered repair have natural floors and exact native nonpayment witnesses."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Native dominance obstructions for positive run reserves: proof

***

For a binary integer z let B_d(z) sum binom(ell+d-1,d) over its
maximal one-runs. In the rows z_j=floor(n/3^j)>0 define

```text
A_(d,p)(n)=sum_j (h(n)-j)^p B_d(z_j), d>=1,p>=0.
```

Since 3^j<=n<2^h, j<h. All weights are positive integers and
the sum is finite. If r=v2(z+1), deleting the final binary digit gives

```text
B_d(z)-B_d(floor(z/2))=binom(r+d-2,d-1) if r>0, and 0 if r=0.
```

A final one shortens its last run by one; a final zero changes no
one-run. Floors commute with halving, and the row weights decrease,
so A is nonincreasing under halving. Adding h pays halving strictly.
The cubic column on 2^H-1 already grows at least binom(H+2,3),
outside a merely linear additive bound; this alone says nothing
about creation payment.

The literal unit path 38->19->29->44 has cost3. Its endpoint rows are
38,12,4,1 and 44,14,4,1. The first rows have the same run multiset
{1,2}; only row j=1 changes, from a run of length2 to one of length3.
The binomial difference is binom(d+1,2), yielding the stated formula
for every d,p. Heights agree. No nonnegative finite combination plus
a nondecreasing height floor can pay. Since 44 has two factors of
two, this first witness alone is not a normalized-core obstruction.

## Ordered repair and its exact scope

Count ordered subsequences within each row for patterns
01,10,001,010,011,100,101,110, with weights (h-j)^p, p=0,1.
These counts are natural and nonincreasing under halving. The
unweighted 01 feature drops by2 from 38 to44, repairing that
particular loss of binary order.

On the literal path 206->103->155->233->350, cost4, the twelve
run-column drops in d=1..4,p=0..2 order are

```text
(-3,-37,-385,-6,-75,-781,-12,-144,-1476,-22,-253,-2551).
```

The sixteen ordered drops, in the displayed pattern order and p=0,1,
are

```text
(-3,-36,-10,-89,0,-5,-2,-32,-11,-104,-2,-23,-3,-40,-19,-169).
```

They are all nonpositive, while h increases from8 to9. Thus the
specified positive cone fails with any nondecreasing height floor.
Both endpoints have v2=1. Defining a normalized core readout by
F(m)=R(2m), their rank difference is exactly F(103)-F(175),
and that complete core has weight4. Constant shifts do not change it.
This does not exclude F(m)=R(m): some ordered columns have positive
drop on 103->175 when evaluated directly there. The distinction is
explicitly checked by the evidence.

The obstruction excludes no signed coefficients, arbitrary guards,
unlisted ordered statistics, or full adjacent/Q2 construction. The
[[research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/run_reserves|research account]]
keeps those alternatives and the four literal control cycles visible.
