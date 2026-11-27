---
name: research/models_computation/source_arithmetic_tools/logarithms/bm_band
title: "Finite-tail bands and the price of a selected recurrence"
desc: "The exact terminal tail gives a sufficient band criterion; the specified BM height bound fails, while cofinal useful integer-row selection stays open."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Finite-tail bands and the price of a selected recurrence

***

Standing: author-recorded elementary derivation and exact finite evidence.
The fixed-source uniform separation target remains open. The purpose is to
locate the coefficient and nonvanishing requirements of a single recurrence
row without confusing the row returned by an algorithm with the smallest
available row.

## Exact finite endpoint identity

Use p=243, q=128, R=p-q, lambda=p/q and beta=q/p. One native path satisfies
q b_(i+1)=p b_i+R h_i, with h_i in {-1,1} and b_i=230t_i-17>1, through
endpoint N. Let W=sum_(i=0)^D w_i X^i be integral and annihilate the K
sign windows starting at0 through K-1, with K>=1 and D+K<=N. Write
F_j=sum_i w_i b_(j+i), B=norm1(W), and
H_lambda(W)=sum_i abs(w_i)lambda^i.

Backward iteration gives

    b_i=c_N lambda^i+g_i,  c_N=beta^N b_N,
    g_i=-(R/p)sum_(j=i)^(N-1) beta^(j-i)h_j,
    abs(g_i)<=1-beta^(N-i),
    b_0-1+beta^N<=c_N<=b_0+1-beta^N.

Filtering the native recurrence gives F_K=lambda^K F_0. Apply the endpoint
decomposition at K to obtain

    F_0=c_N W(lambda)+E,
    E=beta^K sum_i w_i g_(K+i),
    abs(E)<=beta^K sum_i abs(w_i)(1-beta^(N-K-i))<=B beta^K.

At N=D+K the finer error bound is beta^K(B-beta^D H_lambda(W)). The
terminal term g_N is zero, so its coefficient contributes no tail error.

The first sign equation makes sum_i w_i even. All b_i are odd, so all
F_j are even. Coprimality of p and q and integrality at endpoint K imply
2q^K divides F_0. Consequently the two strict inequalities

    B beta^K < (b_0-1)abs(W(lambda)),
    (b_0+1)abs(W(lambda))+B beta^K < 2q^K

would force F_0 nonzero and smaller than its integer divisor, excluding
that native path. The weaker upper threshold q^K also suffices. Complete
primitive-original normalization still follows
[[theory/models_computation/L11231_centered_native_filter_price/_index|L11231's denominator, content and joint inverse-lift price]].

The nonvanishing implication is already L11231's terminal-tail guard;
[[theory/models_computation/L11245_sparse_native_source_separation/_index|L11245 uses the same implication with a sparse evaluation bound]].
The finite formula above exposes the final-endpoint slack. It is not a
new supplier of useful rows and does not bypass either held price gap.

## The coefficient supplier

For a length-n sign prefix, the forward primitive rational BM polynomial
has degree L and contact K=n-L. The proposed uniform coefficient bound
norm1(W)<=(L+1)^((L+1)/2) for that chosen output is refuted by
[[theory/models_computation/L11248_primitive_bm_height_bound/_index|L11248]].
Its 119-sign native witness has minimum order 60 and primitive BM norm
3239347386781075149195592111205180510471763554875990940. The same integer
kernel has degree-60 rows of norms 509310636989818 and 909400966472774.
These facts refute the chosen algorithmic estimate, not the existence of
much smaller rows. The existential bound (L+1)L^(L/2) in
[[research/models_computation/source_arithmetic_tools/logarithms/zero_rows|the recurrence-order argument]]
remains valid with its own row construction.

The six finite words in L11248's evidence give 700 exact BM prefix checks.
Every row passes the lower band and fails even the weaker upper threshold
q^K; all source values are nonzero. Every full word has its own fixed
positive CRT source. The full originals are large, and shared prefixes
are not independent observations. These outcomes neither identify the
binding inequality on an infinite original nor supply a uniform estimate.

The complete-kernel repair is first-tested by the retained two-row
certificate. The remaining task is an affordable useful vector or a
source-conditioned quotient metric at cofinal cuts. The independent
[[theory/models_computation/L11242_lift_index_and_useful_quotient/_index|rank-two mixed quotient]]
retains all of its integer lifting costs. No equivalence between the two
finite kernels is asserted.

## Evaluation and horizon gaps

If W(lambda)!=0, rational evaluation gives abs(W(lambda))>=q^(-L).
Thus a sufficient lower-band condition is

    L log q+log B < K log lambda+log(b_0-1).

The degree-only comparison7L<K log2(lambda) omits log B. A separate
guard is also required to rule out W(lambda)=0. The low-degree source
program is not refuted; it must pay both qualifications. For the BM
construction, the standard update concerns C(z), whereas forward rows
use W(X)=X^L C(1/X). Degree changes alter the powers in the reversed
update. Nonzero discrepancies alone supply no proved growth inequality
for abs(W(lambda))/B.

Even a source-conditioned cofinal supplier, if proved, would give no
bound n<=C log b_0 without control of the first successful horizon and
its constants. Excluding all infinite native paths would permit simultaneous
simulation of all roots of each bit length until all have exited. Their
complete finite histories then give computable root credit. The same
conditional finite-simulation step appears in the
[[research/models_computation/source_arithmetic_tools/logarithms/integer_intersection|integer-intersection analysis]].
That effectivity is separate from a logarithmic length estimate. The other
source interfaces and L528 classes remain open.

## Controls and continuation

The 3x-1 cycles through 5 and 17 have zero homogeneous expanding coordinate
in their bounded native charts; they are not positive b>=213 paths in
this chart. The 5x+1 cycles through 13 and 17 have block ratio125/128<1,
so the expanding backward-tail bound has the wrong direction there.
The finite counterword's ceiling-3/2 generator is only a sign generator;
the native realization and its entire source cost are separately checked.
No infinite comparison source is excluded.

The failed estimate calls for a change in row selection: retain the whole
integer kernel and reduce it together with the original-source functional.
The explicit smaller pair is a successful finite first test. A cofinal
bound on its useful lift, with full primitive content and endpoints, is
still missing. The band identity by itself has not shortened that gap.
