---
name: theory/g0_cycles/L2698_balanced_ordered_reset_growth/_proof
desc: "Exact composition of single-reference resets and the balanced two-macro linear-growth argument."
tags: []
sources: []
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T21:55:03Z
---

# theory/g0_cycles/L2698_balanced_ordered_reset_growth/_proof

***

Words are read from left to right in time. If V is followed by W, then

```text
rho(VW)=3^|W|rho(V)+2^sum(V)rho(W),
lambda(VW)=lambda(W)lambda(V),
beta(VW)=lambda(W)beta(V)+beta(W).
```

Substitution in the definition of R gives its integral concatenation law
and the exact identities

```text
q*W(y)+r = (3^|W|*(q*y+r)+R_k(W))/2^sum(W),
R_k(W)/(q*2^sum(W))=beta(W)-k*(lambda(W)-1).
```

Thus the reference denominator q stays fixed under arbitrary ordering.
This assertion places no bound on the numerator R_k(W).

The displayed B has length 14, total 22 and rho(B)=5106041;
3^14-2^22=588665>0. Its center in the convention above is
k_B=5106041/588665, with R_(k_B)(B)=0. For C the slope is 9/16 and
intercept is 5/16. Consequently C B^m has normalized reset

```text
lambda(B)^m * (5/16-k_B*(9/16-1)),
```

which already grows without bound with one fixed denominator.

The stronger bounded-slope construction has

```text
|F|=58, sum(F)=92, f=3^58/2^92<1,
|E|=72, sum(E)=114, e=3^72/2^114>1.
```

If f<=Lambda<=1, then f<=e*Lambda<=e. If 1<Lambda<=e, then
f<=f*Lambda<=e. Starting with Lambda_0=1 proves the slope interval
for every prefix. For the j-th appended macro T_j, affine composition gives

```text
beta(W_n)=sum_(j=1)^n beta(T_j)*Lambda_n/Lambda_j.
```

Every ratio lies between f/e and e/f. Both macro intercepts are positive,
which proves the two stated linear bounds. The quantity
k*(Lambda_n-1) is uniformly bounded for fixed k; subtracting it proves
linear divergence of the normalized reset.

Both letters occur infinitely often: an eventual run consisting only of
E would make the slope unbounded above, and one consisting only of F would
make it tend to zero. Also

```text
29*sum(W_n)-46*|W_n|=-6*(number of E letters),
sum(W_n)/|W_n| -> log_2(3).
```

The first identity uses the exact macro totals, and the limit follows by
taking logarithms of the bounded slope. Hence neither a constant reset
bound nor a positive uniform exponent-surplus margin follows from balance.

These are affine statements. The compatible paired loops and finite
positive full-U completions are described in the linked research argument.
Their missing ordinary S condition is not removed by this proof. In
particular no assertion about globally least ordinary unit sources follows.
