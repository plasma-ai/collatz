---
name: theory/spine_potential/L8958_source_grouped_green_finiteness/_proof
desc: "Positive carry and distinct integer states prove the source-grouped finiteness equivalence without classifying cycles."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8958_source_grouped_green_finiteness/_proof

***

Write y_i=T^i(n). Multiplying the actual edge ratios gives

```text
y_t=n lambda_t(n) E_t,
E_t=product_(i<t,y_i odd)(1+1/(3y_i)).                 (HC)
```

If a positive orbit returns after p steps, its cycle has an odd state:
an all-even positive cycle would strictly decrease. Therefore E_p>1
and lambda_p<1. Its full Green tail is geometric. Every eventually
periodic orbit consequently has finite F.

A non-eventually-periodic orbit has no repeated state. Every finite set
of positive integers is then visited finitely often, so the orbit tends
to infinity. Thus L529 implies that all orbits are eventually periodic,
and hence all F and all L are finite. Since L(n)<=F(n), finiteness of
all F also implies finiteness of all L.

For the reverse implication, take a divergent source m. Its completed
half descents halve positive integers, so the chain ends at some n with
sigma(n)=infinity. This n is at least 2, since the orbit of 1 is the
known 1,2 cycle. Put a=floor(n/2)>=1. Its states are distinct and
greater than a. Consequently

```text
log E_t <= (H_(a+t)-H_a)/3 <= log(1+t/a)/3.
```

For N>h=h(n), uniformly over h<=t<N, positive carry now gives

```text
sum_(h<=t<N)lambda_t(n)^s
 >= n^(-s)(1+N/a)^(-s/3) sum_(h<=t<N)y_t^s
 >= n^(-s)(1+N/a)^(-s/3) sum_(j=1)^(N-h)j^s.
```

The last inequality uses N-h distinct positive integer states. Its
right side grows as N^(1+2s/3)=N^(7/6), so L(n) is infinite. No
half-descent completion was presumed in this argument.

Finally L8953 gives 0<v(n)<=b(n)<infinity. Thus b(n)L(n) is finite
exactly when L(n) is finite, establishing the last equivalence.

Removing finitely many early times from each F changes none of these
finiteness statements. In particular the source-grouped tails of L7773
have the same equivalence. It is not an assertion about its individual
finite-time summands, and it does not give convergence after summing
over sources.

The argument requires positive integer states and positive affine
carry. For native minus the 5,7,10 cycle has coefficient 9/8 and its
Green future diverges although that orbit is periodic. The positive-cycle
direction does not transport to that control.
