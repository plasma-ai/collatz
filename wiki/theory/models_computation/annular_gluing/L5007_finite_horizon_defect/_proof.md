---
name: theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_proof
title: "Finite horizons and exact defect accounting"
desc: "Author-recorded derivation of the defect identity, event bound, and pointwise equivalence with convergence."
tags: []
sources: []
created: 2026-10-26T10:35:53Z
updated: 2026-10-26T10:35:53Z
---

# Finite horizons and exact defect accounting

***

Use the definitions of [[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007]].
All quantities below follow one fixed original positive odd integer \(m\).
Write \(n_t=S^t m\), \(A_t=A_t(m)\), and

\[
W_t=\frac{19t}{10}-A_t,\quad K_t=A_t+H_c(n_t),\quad
J_t=\max\{s\ge t:A_s\le K_t\},\quad
M_t=\max_{t\le s\le J_t}W_s.
\]

The shift identity is \(\Lambda_c(n_t)=M_t-W_t\). In particular
\(X_c(n_t)=(M_{t+1}-M_t)^+\). This maximum retains every actual integer
address in the finite window; no exit distribution is used.

Put \(\alpha=\log_2 3\) and \(\epsilon(n)=\log_2(1+1/(3n))\).
The exact orbit equation gives

\[
V_c(n_t)-V_c(n_{t+1})=
7\left(\frac{19}{10}-\alpha-\epsilon(n_t)\right)
-7(M_{t+1}-M_t).
\]

For \(n_t\ge3\), the parenthesized term is at least

\[
\delta_0=\frac{19}{10}-\log_2(10/3)>\frac17.
\]

The last inequality is the exact integer comparison
\(10^{70}<3^{70}2^{123}\). Replacing an increment by its positive part
and summing proves the stated cumulative inequality. Also \(V_c\ge0\)
because the index zero is allowed in each local maximum.

## Size and location of positive defects

First take \(n=n_t>1\) and \(a=a(n)\ge2\). Since \(n\ge3\),

\[
\frac{Sn}{n}\le\frac{10}{3\,2^a},\qquad
K_{t+1}-K_t\le a+\left\lceil c\bigl(\log_2(10/3)-a\bigr)\right\rceil\le0.
\]

For the last inequality it suffices to check \(c=8,a=2\), where
\(8\log_2(10/3)-14<0\); equivalently \(10^8<3^8 2^{14}\).
Increasing either integer \(c\ge8\) or \(a\ge2\) makes the expression
before the ceiling smaller. The next window is a subset of the old one,
so \(M_{t+1}\le M_t\) and \(X_c(n)=0\).

If \(a=1\), then \(1<Sn/n<2\). Consequently
\(K_{t+1}-K_t\le c+1\). The old horizon includes the first step.
At most \(c+1\) new indices can be admitted, since \(A_s\) grows by at
least one at every step. Every walk increment is at most \(9/10\), so

\[
M_{t+1}-M_t\le\frac9{10}(c+1).
\]

Removing the old index \(t\) cannot increase the old maximum; any increase
must come from those newly admitted indices. At \(n=1\), both local
maxima are zero and \(a(1)=2\), so \(X_c(1)=0\). This proves all pointwise
cost claims.

## Summability and the target

If the orbit of \(m\) reaches 1, its cost series is a finite sum followed
by zeros. Conversely, if its cost series is finite and it never reaches
1, the cumulative inequality and \(V_c\ge0\) give

\[
T\le V_c(m)+7\sum_{t\ge0}X_c(n_t)
\]

for every \(T\), an impossibility. This includes periodic and unbounded
orbits without separately assuming returns to annuli.

If summability holds for all starts, the function

\[
V_c^*(n)=V_c(n)+7\sum_{t\ge0}X_c(S^t n)
\]

is finite, nonnegative, and satisfies \(V_c^*(n)-V_c^*(Sn)\ge1\) for
\(n>1\). Its construction states exactly what a cumulative supplier must
pay. No supplier is proved here.

For comparison, on a hypothetical orbit avoiding 1,

\[
W_T=\sum_{t<T}\left(\frac{19}{10}-\alpha-\epsilon(n_t)\right)
+\log_2(n_T/m)\ge\delta_0T+\log_2(3/m).
\]

Thus bounding the supremum of this walk is also convergence-equivalent.
Discarding the additive errors \(\epsilon(n_t)\) is unnecessary and
would not be justified for a hypothetical bounded orbit.
