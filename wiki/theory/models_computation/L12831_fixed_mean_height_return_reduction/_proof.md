---
name: theory/models_computation/L12831_fixed_mean_height_return_reduction/_proof
desc: "Complete period-cofactor sources reduce to finitely many height-bounded native starts, with four exact all-period catalogues."
tags: []
sources: []
created: 2026-10-29T17:59:06Z
updated: 2026-10-29T17:59:06Z
---

# theory/models_computation/L12831_fixed_mean_height_return_reduction/_proof

***

A source of exponent mean a/k has K=d*k and A=d*a because k,a
are coprime. Its original D=2^A-3^K is divisible by q. Put F=D/q.
Both D and F are odd. If F divides rho_0, the recurrence
2^e_i*rho_(i+1)=3*rho_i+D propagates that divisibility around the
whole source. Thus y_i=rho_i/F are odd positive integers satisfying
2^e_i*y_(i+1)=3*y_i+q, and x_i=y_i/q. Exact oddness makes the e_i
the native accelerated exponents. Conversely such a complete native
cycle of mean a/k reconstructs the rational source and its full word.

Multiplying the complete recurrence and using y_i>=y_min gives

    2^A/3^K = product_i (1+q/(3*y_i))
            <= (1+q/(3*y_min))^K.

Take the positive d-th root and multiply through to obtain
(3*y_min+q)^k>=2^a*y_min^k. The ratio 3+q/y is strictly decreasing
for y>0, tending to 3<2^(a/k). Hence the integer solutions to this
inequality have a finite largest endpoint B. For an explicit search bound,

    q/2^a <= log(1+q/3^k)
             <= k*log(1+q/(3*y_min)) <= k*q/(3*y_min).

The first and last inequalities follow by integrating 1/(1+t).
They give B<=k*2^a/3. Integer powers and binary search determine B
without numerical logarithms. Minimum x>1 means odd y>q.

For each odd candidate in (q,B], iterate the actual 3y+q map. A drop
below that candidate excludes it as a cycle minimum. A repeat away from
the starting point excludes the start; a return identifies its primitive
word and exponent mean. Keep an undecided trajectory unresolved.
If all candidates are decided, any source of the required mean and
minimum above one appears among the matching returns, regardless of its
period multiple. This is the justified finite reduction.

The [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/evidence/_index|exact return replay]]
recomputes every candidate at the four stated base pairs. Exact B is
28,413,6785,19319; the longest trajectory tests take 8,37,43,58 steps,
respectively. No candidate remains unresolved. Reconstructing every
returned full word and checking its exact mean gives the multiplicities
in the statement. The complete words are retained in height_cycles.json;
the proof uses their replay, not cached success output.

For odd n and odd q, v2(q*(3n+1))=v2(3n+1), so
T_q(qn)=q*T_1(n). The ordinary component therefore remains the original
cycle problem under scaling. No uniform termination or exclusion follows
from the four finite catalogues.
