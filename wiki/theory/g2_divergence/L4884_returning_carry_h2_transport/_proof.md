---
name: theory/g2_divergence/L4884_returning_carry_h2_transport/_proof
title: "Last departure before a quiet cut"
desc: "A complete-envelope selection proof retaining both carry signs, all intervening clocks and the original half-source."
tags: []
sources: []
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:35:00Z
---

# Last departure before a quiet cut

***

Use the notation of the [statement](_index.md). For either track define
\(d_X(t)=v_2(X_t+1)\) and
\(D_X(t)=\sup_{u\geq0}(3d_X(t+u)-2u)\), and similarly for \(Y\).
An odd run beginning at a clock has length exactly \(d\) there.
Discard a finite initial segment so that \(|a_t|\leq K\) throughout.
All constants below depend on this fixed \(K\) and the stated phase premise.

## The local estimate on the other track

Swap the tracks in the local part of L4878. Its lag and carry become
\(-a,-c\), and its integer scaled carry is

\[
V^X_t=-3^Kc_t/p_t.
\]

The L4878 proof applies to either sign and to an odd segment stopped
before its run ends. With \(\epsilon=1/10\), every such nonlocking
\(X\)-odd segment of length \(d\), starting at \(i\), satisfies

\[
d\leq\frac{11}{10}\log_2(|V^X_i|+1)+A_K. \tag{1}
\]

Indeed there are at most \(2K\) interruptions by even steps of the
other track, so the phase list within this segment remains fixed in size.
No bound on the number of separate odd runs is required. The same
native transition gives, with \(G_K=(3^{2K}+3^K)/2\),

\[
|V^X_{t+u}|+1\leq (3/2)^u(|V^X_t|+2G_K+1). \tag{2}
\]

The decisive discount is
\(\frac{33}{10}\log_2(3/2)-2<0\), equivalently \(3^{33}<2^{53}\).
These are local consequences of L4878, not an additional uniformity
claim about varying-length phase lists.

## Aligning the two cofinal sets

Choose an integer \(B\geq0\) with cofinally many \(|c_t|\leq B\),
and cofinal input quiet cuts \(q_j\) with \(D_X(q_j)\leq W\).
If \(|c_{q_j}|\leq B\), retain \(t_j=q_j\). Otherwise let \(b_j\)
be the last clock at or before \(q_j\) with \(|c_{b_j}|\leq B\),
and put \(t_j=b_j+1\). The exact native transition has multiplier at
most \(3/2\) and additive numerator of absolute value at most \(3^K\).
Thus

\[
|c_{t_j}|\leq B':=(3B+3^K)/2,\qquad
|c_s|>B\quad(t_j\leq s\leq q_j). \tag{3}
\]

The last bounded visits tend to infinity because bounded visits are
cofinal. Hence the selected \(t_j\) are cofinal too. Their delay
\(q_j-t_j\) may be arbitrarily large.

Fix a departure \(t=t_j<q=q_j\). An \(X\)-odd run starting at
\(i=t+u<q\) has nonzero carry until it ends or reaches \(q\).
If it ends first, apply (1) to its full length. If it crosses \(q\),
apply (1) to its prefix of length \(q-i\), and bound its remaining
length by \(d_X(q)\leq W/3\). In either case (1), (2) and
\(|V^X_t|\leq3^KB'\) give

\[
3d_X(i)-2(i-t)
\leq W+3A_K+\frac{33}{10}\log_2(3^KB'+2G_K+1), \tag{4}
\]

after dropping the nonpositive coefficient of \(u\). A start with
\(d_X(i)=0\) satisfies this bound directly. For every \(i\geq q\),
the score from \(t\) is at most \(D_X(q)-2(q-t)\leq W\).
Thus (4) bounds the **entire future** \(D_X(t)\). At directly retained
quiet cuts the original bound \(W\) applies.

The selected clocks therefore have bounded carry and bounded complete
input depth. L4878 transfers a fixed complete depth bound to \(Y\)
there. By L4506, \(h\) has H2. If \(n\) diverges, L4873's independent
bounded-lag argument proves divergence of \(h\). Since \(h<n\), this
contradicts least badness. Failure of cofinal visits to every fixed carry
band is exactly \(|c_t|\to\infty\).

## Scope and controls

The proof compares only the two actual orbits of one ordinary \(n\).
Ordinary integrality supplies the scaled carry lattice used by the phase
bound and the finite-cycle reduction in divergence transfer. It does not
rewrite either parity word. Initial \(c_0=0\) is one visit, not recurrence.

The discount is ternary: replacing \(3/2\) by \(5/2\) makes its
coefficient positive. Consequently this argument supplies no quinary
convergence theorem. The \(3x-1\) positive cycle \(5,7,10\) also
satisfies the generic recurrence controls without meeting the divergent
least-bad hypotheses. Neither a local carry identity nor projection
rigidity alone excludes that cycle.
