---
name: research/models_computation/moving_scale_hubs/definitions
title: "The original hitting count and the finite replacement"
desc: "Integer hitting counts, source qualifications, and an exact finite first-dip recurrence."
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# The original hitting count and the finite replacement

***

Use \(T(n)=n/2\) for even \(n\) and \((3n+1)/2\) for odd \(n\).
The original observable is
\(P_b(x)=\#\{1\le n\le x:n\to b\}\), \(E(a)=P_a(a)\).
First-hit and first-exit counts always count each initial integer once.

On an unbounded orbit fix a post-odd point \(b\equiv2\pmod3\). Its
first crossing of integer \(A>b\) is \(a_A\in[A,3A/2)\), and
\(\operatorname{Pred}(b)\subset\operatorname{Pred}(a_A)\).
The charter-map predecessor set of \(b\) equals the shortcut-map set:
the omitted charter intermediates are \(1\pmod3\).
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149's unrestricted floor]]
therefore gives \(E(a_A)\ge c(A/b)^{41/64}\). A uniform upper exponent
below \(41/64\) on unbounded scales would contradict this.

The published result recorded in
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Krasikov--Lagarias Theorem 6.1]]
instead supplies exponent \(0.84\) for a fixed fertile root after an
unspecified root-dependent threshold. The library interface has its
statement checked, source proof not verified; the inspected artifact is
arXiv:math/0205002v1, with journal publication recorded but not compared.
Its threshold is sufficient for the fixed-root unrestricted consumer,
not a uniform input for moving low roots, and not a box-restricted floor.
No unrefereed linear predecessor floor is used.

If a small \(m\le A^\epsilon\) reaches \(a\in[A,3A/2)\), its first
post-odd point is fertile, at most \(3m/2+1/2\), and reaches \(a\)
whenever \(A\) is larger than this value. Then L149 gives a lower bound
on the **whole** \(E(a)\), at least
\(c[A/(3A^\epsilon/2+1)]^{41/64}\). It does not give the same lower
bound on the fibre of \(m\). A no-hub upper bound would itself exclude
low starters for suitable \(\epsilon\); this logical implication is
not a barrier to proving that upper bound by counting.

The exact dip identities in L5401 retain unrestricted future selection.
If \(m\) reaches \(a\) using \(s\) odd steps, then
\(a+1\le(3/2)^s(m+1)\). For \(m<a^\epsilon\), the asymptotic lower
bound for \(s\) exceeds \(\log_3 a\) when \(\epsilon<\log_3 2\).
The additive shifts must be retained for a finite inequality. A truncated
count still leaves a genuine eventual-hit remainder.

## Finite first-exit replacement

First-exit counts \(\Phi_A\) resolve every start using the graph on
\(\{1,\ldots,A-1\}\). Each either exits within \(A-1\) steps or
repeats an internal vertex and is trapped. This replaces the observable;
it does not compute all eventual hits of a fixed target.

For \(2\le D<A\), let \(U(a)\) count starts in \([D,A)\) whose first
boundary is \(a\ge A\), and let
\(Q(m)=1+\#\{n\in[D,A):\text{first boundary is }m<D\}\).
Let \(\ell_A(m)\) be the complete exit label of \(m\), or its internal
cycle label. Then exactly

\[
\Phi_A(a)=U(a)+\sum_{m<D}Q(m)\mathbf1_{\ell_A(m)=a}.
\]

The one in \(Q\) counts the low initial integer itself. The high path
has one of three outcomes: upper exit, first dip, or internal cycle.
After a dip, \(\ell_A\) includes every return and merger. This closes
the bookkeeping, but the indicator still depends on the graph up to
\(A\), so it is not a smaller-height scalar induction. The boxed floor
in L5400 supplies the valid consumer for this finite replacement.
