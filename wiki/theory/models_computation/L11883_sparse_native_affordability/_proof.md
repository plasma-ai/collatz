---
name: theory/models_computation/L11883_sparse_native_affordability/_proof
desc: "Every positive binary native window with at most one minority digit and n greater than m has affordability threshold at most one."
tags: []
sources: []
created: 2026-10-29T20:02:55Z
updated: 2026-10-29T20:02:55Z
---

# theory/models_computation/L11883_sparse_native_affordability/_proof

***

Put r=9/8, beta=log_8(r), lambda=1+beta and h=log_8(g_0+1). If B>1, r^n-1>=r^n/9 gives h<m-beta*n+lambda.

A constant-zero run of length z starting at t forces8^z|g_t. A
constant-one run forces8^z|(g_t+1). The exact bounds

    0<g_t<r^t(g_0+1),   g_t+1<=r^t(g_0+1)

give z<=h+beta t for either run. They use one ORIGINAL positive
integer; a rational or changing lift has no such divisibility floor.

Choose either symbol as the majority, and let s count the other symbol
among the first N digits. Split the word into s+1 majority runs with
the s minority digits between them, permitting empty runs. If t_i is
the start of run i, then

    t_0=0,  t_(i+1)<=lambda t_i+h+1,
    N<=lambda t_s+h.

Summing the geometric recurrence proves

    N+1 <= (h+1) (lambda^(s+1)-1)/beta.           (SPARSE)

In particular an eternal positive integer tape must have, for each
digit separately,

    count_digit(N) >= log_lambda(1+beta(N+1)/(h+1))-1.

This is only logarithmic growth of both digit counts. It does not force
rank deficiency, positive density, a finite lifetime, or completion.

## One-minority affordability exclusion

For s<=1, SPARSE gives N<=C h+lambda, where C=1+lambda=2+beta.
If also B>1 and n>m, combining this with LOC and N=m+n gives

    (1+C beta)n < (C-1)m+C lambda+lambda.

Since 1+C beta=lambda^2, C-1=lambda, and n>=m+1, this implies

    beta lambda m < 2 lambda,  hence m<2/beta.

The integer power comparisons9^18>8^19 and9^16<8^17 certify
1/18<beta<1/16. Thus m<=35. Also h>=log_8(2)=1/3, so LOC implies

    n<(m+lambda-1/3)/beta
      <18(35+17/16-1/3)=643.125.

Hence n<=643 and N<=678. There is a much smaller exact test: if B>1
at any n>m, then B>1 at n=m+1, since its denominator increases with n.
The shorter prefix of length2m+1 still has at most one minority digit.
It therefore suffices to check m=1,...,35 and N=2m+1<=71. This is a
finite reduction, not an inference from an observed trend.

For a single-one word with its one at t, its exact source residue is

    c_t=-8^t 9^(-t-1) mod8^N.

Complementing all digits gives residue -1-c_t mod8^N. The all-zero
and all-one words are included separately; a zero residue has least
positive lift8^N and is never discarded. For each N, compute the least
positive source over this complete sparse family. Since B decreases
with g, checking this minimum tests every source and every positive lift.

The shared evidence entry point checks those35 minimal-width prefixes. Each
minimum's entire word is also replayed independently through the
native guard. The largest
tested budget is512/1225 at word011, g_0=56, m1,n2. The analytic
reduction covers every larger scale. Therefore:

**Author-proved with a finite exact check:** a positive native integer
window with n>m and at most one zero or at most one one cannot have B>1.

It follows that the proposed affordable-window structure theorem has
no nontrivial instances in this corner. This closes that first test,
not the general structure theorem.

## Evidence and controls

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/_index|The research owner states the exact finite scope, complete evidence command and native controls]]. All displayed arguments are author-recorded, with no independent tier claimed.
