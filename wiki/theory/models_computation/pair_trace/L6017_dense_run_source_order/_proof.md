---
name: theory/models_computation/pair_trace/L6017_dense_run_source_order/_proof
desc: "A nonpositive block charge leaves one larger odd candidate, whose only possible improving head cannot meet the original trajectory."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# theory/models_computation/pair_trace/L6017_dense_run_source_order/_proof

***

Let \(x_t=T^t(n)\), \(A_t=3^{O_t}/2^t\), and
\(K_t=(x_t+5)/A_t\). One block \(1^d0\), starting at clock
\(A\), changes this potential by

\[
 \Delta K=\frac{9(2/3)^d-4}{A}\leq0\qquad(d\geq2).       \tag{1}
\]

Indeed each odd step changes \(K\) by \(-4/(3A_{\rm current})\).
Summing the \(d\) odd steps and the final even contribution
\(5(2/3)^d/A\) gives (1). Each odd step decreases \(K\);
the final even step returns to at most its block entrance value.
Also each block has clock \(3^d/2^{d+1}\geq9/8>1\), and
the preceding odd steps increase its clock. Hence at all prefixes

\[
 A_t\geq1,\qquad K_t\leq n+5,\qquad
 J_t=\frac{x_t+1}{A_t}=K_t-\frac4{A_t}<n+5.              \tag{2}
\]

These conclusions also hold within an unfinished next odd run.

If the original head attains \(\kappa(x_t)\), take source \(n\).
Otherwise take an attaining head with clock \(k>A_t\).
L6008 supplies one; L6012 makes every prefix noncontracting.
Such a head is nonempty, and its source \(y\) is odd, since a
first even edge would have clock \(1/2\). L6016 gives

\[
 y+1<J_t<n+5.
\]

Since the original word starts with two odd steps,
\(n\equiv3\pmod4\). The only possible larger odd source is
\(y=n+2\). This source is \(1\pmod4\); it has clock \(3/2\)
after one step and \(3/4\) after two. Consequently its only
possible nonempty attaining head has length one and endpoint

\[
 T(n+2)=\frac32(n+5)-4.                                 \tag{3}
\]

It could improve only if \(A_t<3/2\). But (2) then gives
\[
 x_t\leq A_t(n+5)-5
       <\frac32(n+5)-5<T(n+2),
\]
which excludes that meeting. Thus no larger source can attain
a strict improvement, and some attainer is at most \(n\).

The times zero and one also satisfy source order without using
\(n\equiv3\pmod4\): at zero use \(ky\leq n\), and after a
first odd step use \(J_1=n+1\) in L6016. Thus interpreting the
statement for an initial partial odd run introduces no boundary
exception.

## Periodic specialization and its physical meaning

For a fixed \(d\geq2\), the block has negative rational fixed
point \(-\rho\), where
\[
 \rho=\frac{3^d-2^d}{3^d-2^{d+1}}>1.
\]
At phase \(r=0,\ldots,d\), write
\(\rho_r=1+(3/2)^r(\rho-1)\). Every positive realizer of
\((1^d0)^k\) then satisfies
\[
 x_t=A_t(n+\rho)-\rho_r,\qquad
 J_t=n+\rho-\frac{\rho_r-1}{A_t}<n+\rho.
\]
For \(d\geq3\), \(\rho<2\) immediately excludes larger odd
sources. For \(d=2\), \(\rho=5\) and all positive realizers
have the form \(n=8^kq-5\), \(q\geq1\). These are finite
integer realizers, not a positive integer with an infinite
periodic word. The theorem supplies no gain on these words.

## Failed extension and controls

For \(d=1\), the charge in (1) is \(2/A>0\). Thus the same
nonpositive-charge argument does not extend to arbitrary
noncontracting words. A compensation rule for these charges is
an additional missing input, not a consequence of (1).

For the \(5x+1\) map, the potential \((x+1)/A\) instead has
block charge
\[
 \frac{(5/3)(2/5)^d-2/3}{A}\leq0\qquad(d\geq1).
\]
It yields analogous finite source exclusions. This shows
explicitly why the comparison alone cannot be a convergence
supplier specific to \(3x+1\). The \(3x-1\) cycle has unbounded
incoming clocks, so the attained-maximum premise fails there.
