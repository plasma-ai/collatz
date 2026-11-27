---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/occupation_suppliers
title: "Scope of proposed positive occupation suppliers"
desc: "Finite-base requirements, inverse-tree and minimality tests, two-place series radii and the exact hypotheses missing from their proposed closures."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# Scope of proposed positive occupation suppliers

***

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/phase_transport|fixed-progression source transfer]]
reduces convergence to positive occupation on one progression $P$.
The following tests concern specific suppliers for that estimate. Their
failure does not refute all methods using the same objects. All original
positive atoms must survive the argument until actually discharged.

## Power descent needs a terminating finite base

Suppose every sufficiently large $n\in P$ reaches $z\le n^\theta$,
$\theta<1$, at some finite time. Normalize to a three-unit
$\eta\le2z$, then apply L5193's ancestor lift to get a co-orbit source
$y\in P$ with $y+1\le2C_Pn^\theta<n$ beyond an explicit threshold.
Proper induction proves convergence on $P$ if all sources below that
threshold are separately proved terminating. No time bound on descent is
needed for this consumer. The joint supplier and finite base would settle
the target; neither is supplied here.

Omitting the base is an invalid generic inference. The integer map fixing
1, retaining $5\to7\to10\to5$, and sending every other $n$ to
$\max(1,\lfloor n/2\rfloor)$ has eventual square-root descent on all
sufficiently large starts while keeping the cycle. This countermodel
does not refute a statement about literal $3x+1$. Eventual power descent
on $P$ alone is not proved C-equivalent here. A logarithmic time supplier
is optional and its converse from convergence is unknown, not proved
strictly stronger.

During a literal unpaid window, let $q_t$ count odd letters and set
$y_t=T^t(n)+1\ge n+1$. An odd letter multiplies $y_t$ by $3/2$; an
even letter sends it to $(y_t+1)/2$. Telescoping logarithms and bounding
each even correction by $\log_2(e)/(n+1)$ gives

$$ t\left(1-\frac{\log_2(e)}{n+1}\right)\le q_t\log_2 3. $$

This implies the conditional first-drop estimate $\sigma\le1.59q+2$
for $n\ge1000$. It does not prove the odd-count supplier. In particular,
a finite ratio $q/\log_2R$ cannot refute
$q\le\lambda\log_2R+C$ for arbitrary $C$. The retained 4186-bit
source with $q=10252$ forces $C\ge5647.4$ at $\lambda=1.1$, but does
not exclude such a constant. L5195's separate unbounded-excess family
does refute a coefficient-one constant-error bound.

## Inverse-tree amplification does not amplify a minimum-height failure

Let $m$ be any hypothesized nonterminating source. Every ancestor $n$ of
$m$ reaches $m$, so for every $\theta>0$ and every such
$n>m^{1/\theta}$ it satisfies $\min_t T^t(n)\le m<n^\theta$.
Thus even a large counting lower bound for the ancestor tree cannot put
these starts into the exceptional set for subpower minimum height. A
separate upper bound for starts that never reach 1 would be needed.
The positive source-mass version also retains the final atom at $m$;
its co-orbit class is not a collection of independent escape events.

## The odd-index series has no strict product-of-radii margin

Write $x_t=T^t(n)$, and let $i_m$ be the increasing odd-letter times,
indexed from $m=1$. Exact telescoping gives

$$ \frac{2^tx_t}{3^{q_t}}=n+\sum_{i_m<t}\frac{2^{i_m}}{3^m}. $$

The left side tends to zero 2-adically. At the real place the right
side increases. Its finite limit $\beta$ exists exactly when
$\sum_{t\text{ odd letter}}1/x_t<\infty$: the multiplicative increase
at an odd letter is $1+1/(3x_t)$. In that case the infinite sum has
real value $\beta-n>0$ and binary value $-n$. This is compatible with
exponential escape and supplies no contradiction by itself.

For $F(z)=\sum_mz^{i_m}/3^m$, put
$d_-=\liminf m/i_m$ and $d_+=\limsup m/i_m$. The coefficient formula
for the real and 3-adic radii gives

$$ R_\infty=3^{d_-},\qquad R_3=3^{-d_+},\qquad
R_\infty R_3=3^{d_--d_+}\le1. $$

Hence a proposed strict product-of-radii premise is absent. A further
analytic continuation or sign-sensitive rationality theorem is unproved
here. The real-divergent branch also contains positive cycles and
terminating positive orbits, so excluding finite $\beta$ alone would
not settle the target. These failures concern the stated closures, not
every possible two-place argument.

## All inverse depths leave a finite forward-closure gap

If $m$ is the least nonterminating positive integer, every $n<m$
terminates. Consequently

$$ K_m=\bigcup_{1\le n<m}\{T^j(n):j\ge0\} $$

is finite. An integer $x$ has an ancestor below $m$ exactly when
$x\in K_m$. Every $x>\max K_m$ therefore passes the no-smaller-ancestor
constraints at all inverse depths. Deepening that test alone supplies
no contradiction. A separate arithmetic bound forcing a putative orbit
back into $K_m$ is needed. The exact test $m=28$ gives 93 forward-closure
values and maximum 4616. This finite closure is not a nontermination
witness.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals/_index|exact supplier and renewal checks]]
replay the integer-map countermodel, coefficient scope and finite closure.
The renewal construction instead gives an exact diagonal and controls
nonleast source lifts. Its remaining fixed source and guard complement
are described in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/renewal_transport|the full positive norm inequality]].
