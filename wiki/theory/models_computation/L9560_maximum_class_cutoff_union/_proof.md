---
name: theory/models_computation/L9560_maximum_class_cutoff_union/_proof
desc: "Bad first-exit cutoffs admit exact capped-maximum and finite-tail interval unions, with disjoint native prefix witnesses and a sufficient cofinal mass bound."
tags: []
sources: []
created: 2026-10-28T13:15:00Z
updated: 2026-10-28T13:15:00Z
---

# theory/models_computation/L9560_maximum_class_cutoff_union/_proof

***

All interval unions are restricted to integer cutoffs. A supremum
above the cap, including an infinite supremum, is assigned label $N$.
The label can be computed without any boundedness assumption: follow the
orbit until it reaches $N$ or repeats below $N$. Finiteness of $[1,N)$
ensures one event occurs. Label $N$ says only that the orbit reaches the cap.
It asserts neither a finite global maximum nor merging above the cap.

A source $x$ exits $Y\le N$ after time $m$ precisely when

$$A_{m,N}(x)<Y\le P_N(x).$$

The inequalities also ensure $x<Y$. Within a fixed class $P$ the intervals
have a common right endpoint. Their union is exactly $(b_{m,N}(P),P]$,
since the finite minimum is attained. This proves the first union identity.

For the finite-tail identity, an exit at time $t>m$ has actual tail start
$u=T^{t-m-1}(x)<Y$. Its next $m$ values also lie below $Y$, while
$T^{m+1}(u)\ge Y$. Conversely any cutoff in a displayed tail interval
has first exit time $m+1$ from $u$. This proves both inclusions. For the
plus-three map a nonempty tail interval ends with an odd step, and its
right endpoint is at most $(3L+1)/2$, where $L$ is its left endpoint.

Choose a minimizing source for each active class, with $b_{m,N}(P)<P$.
Its first $m+1$ values lie below $P$ and at most $b_{m,N}(P)$. None
can repeat: repetition would preclude its future attainment of $P$, or
crossing of $N$ in the cap case. Every prefix vertex has the same future
label $P$, since the labeled maximum has not been reached earlier. Two
different classes cannot share a vertex, by determinism. The prefixes thus
pack into the $N-1$ positive integers below $N$, proving the count bound.

At a dyadic cap, the interval $(b,P]$ has exactly
$(P-\max(b,N/2))_+$ integer members in $(N/2,N]$. The union bound
therefore shows that $\Xi_m(N)<N/2$ leaves a good cutoff. If this holds
at $m=\lfloor Cq\rfloor$ for unbounded $q$, choose a missing cutoff
$Y_q>2^{q-1}$. For any fixed $C'>C$ and all sufficiently large such $q$,

$$H(Y_q)\le Cq\le C'(q-1)<C'\log_2Y_q.$$

This proves the conditional cofinal supplier. It does not bound $\Xi$.

In particular, a good cutoff in $(N/2,N]$ requires
$b_{m,N}(N)>N/2$ whenever the cap class exists. Otherwise its one
interval covers the whole block. The prefix count does not establish this
necessary condition. Every divergent prescribed orbit enters the cap class
for each sufficiently large cap, so excluding that class cannot be assumed.

All witnesses are actual positive integers under the native map. The two
control maps satisfy the same identities, with their cycles retained. The
identities alone exclude no divergent orbit.
