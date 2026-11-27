---
name: theory/models_computation/pair_trace/L7813_finite_exit_trace/_proof
desc: "Proof of L7813 at author standing, with the stated hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7813_finite_exit_trace/_proof

***

For \(y<X\), follow the actual orbit until exit from \([1,X)\) or
repetition there. An exit gives an exact rational squared-clock contribution;
a repeat certifies no exit. This needs at most \(X-1\) distinct states.
Sources \(y\ge X\) contribute \(\sum_{y\ge X}y^{-2}\), so \(K(X)\)
is a finite rational correction to \(\zeta(2)\).

Positive carry makes \(L_m(y)\) nondecreasing and at least \(y\).
Raising the boundary delays or removes an exit. Thus \(K\) is
nonincreasing, with source tail at most \(1/Y\).
If \(T^M(y)\ge X\), its first exit is by time \(M\), and its later
weight is at most its exit weight. Summing gives
\(\mu_M([X,\infty))\le K(X)\).

A bounded source contributes zero once \(X\) exceeds its maximum.
Every unbounded integer orbit tends to infinity: infinitely many visits to
a finite set would force a repeat and boundedness. Its exit times tend to
infinity, and its exit weights tend to \(L(y)^{-2}>0\) by L6000.
Dominated convergence under \(1/y^2\) proves the stated limit.
It vanishes exactly when no positive source diverges, equivalent to
tightness of the unchanged trace by L7552.

When the boundary rises from \(N\) to \(N+1\), only sources whose first
exit landed at \(N\) change. They are precisely the finite family
in \(P_N(1,1)\), with normalized mass \(B_N\).
Their common next-record segment multiplies every weight by \(\eta_N\);
cemetery gives no next exit. This proves the threshold recurrence.
The checker compares 64 successive updates with independent finite-graph
calculations. The ordinary cycle at 2 removes \(B_2=13/16\).

For the unaged kernel
\(f_{3/2}(x)=\sum_{y\ {\rm hits}\ x}(h_x(y)/x)^{3/2}\), finite Holder
and the source tail give, for \(x\ge X\),
\[
f_{3/2}(x)\le Y^{1/4}K(X)^{3/4}+2/\sqrt Y.
\]
For \(y\le Y\), first-hit squared weights sum to at most \(K(X)\);
for \(y>Y\), use \((h_x(y)/x)^{3/2}\le y^{-3/2}\).
This transfers a vanishing exit bound to unaged coercivity but supplies
no unconditional vanishing bound.

For \(U(n)=2n+1\), \(U^m(y)=2^m(y+1)-1\) and \(L_m(y)\to y+1\).
Every source exits every finite boundary. The limiting exit trace is
\(\sum_{y\ge1}(y+1)^{-2}=\zeta(2)-1>0\).
Finite decidability, threshold order and strict loss alone do not prove
the missing limit.
