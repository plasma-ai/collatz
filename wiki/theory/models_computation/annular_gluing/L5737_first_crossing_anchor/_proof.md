---
name: theory/models_computation/annular_gluing/L5737_first_crossing_anchor/_proof
title: "A common first-crossing anchor with gain at most twelve \u2014 proof"
desc: "Every P16 failure has a first gain-four crossing with gain 4 through 12, a common actual profile for all earlier failed comparisons, and exact finite source and depth caps."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# A common first-crossing anchor with gain at most twelve — proof

Use the definitions of L5724, including the unchanged positive integer
source, \(n_t=S^t(m)\), \(A_t\), \(w_t=19t-10A_t\),
\(H(x)=\lfloor\log_2(x^{16})\rfloor\), \(K_t=A_t+H(n_t)\),
\(j_t=\max\{u:A_u\le K_t\}\), \(\mu_t=\max_{t\le u\le j_t}w_u\),
\(T=j_1\), and \(F_z(q)=\max_{A_r(z)\le q}(19r-10A_r(z))\).

The finite core gives \(m\ge3080831\) and \(n_i\ge33\) through \(T\).
The first-comparison formula gives \(\mu_1-\mu_0\ge4\), so the first
crossing exists. Before it all weights are at most \(\mu_0+3\).
A positive increment requires valuation 1 and has size 9. Thus
\(4\le g\le12\), the crossing is a strict record, and its endpoint is
2 modulo 3. Since it is beyond the original window and no later than
\(T\), the first-window extension gives \(1\le h\le11\).
For every reverse suffix,
\[
c_j=w_s-w_{s-j}\ge g-3>0.
\]
If \(B_j\ge h\), then \(A_{s-j}\le H(m)\), so
\(w_{s-j}\le\mu_0\) and \(c_j\ge g\).

Write \(b_s=2^{A_s}z\). The literal core gives
\(b_s/m\le(100/33)^s\), with \(100^5<2^8 33^5\).
Using \(\mu_0=19s-10A_s-g\) and \(2^{A_s}>m^{16}\),
\[
R(m)^8=m^{80}2^{152s-80A_s-8g}
 >m^{-15}2^{15A_s-8g}z^{95}
 >m^{225}z^{95}2^{-8g}.
\]
Failure at \(s\) gives \(R(z)\ge R(m)\), hence
\(m^{225}z^{15}<2^{8(\lambda(z)+g)}\). Also
\[
1\le R(z)/R(m)<2^{\lambda(z)+g-3s},
\]
so \(3s<\lambda(z)+g\). These arguments use a strict record at
\(s\le T\), not maximality over all of \([1,T]\).

For \(1\le t\le s\), the same product bound and rank nondrop imply
\(\mu_t-\mu_0>3t\ge3\). If \(K_t<A_s\), the whole shifted window
would precede the first crossing and have weights at most \(\mu_0+3\).
This contradiction proves \(K_t\ge A_s\). All weights before \(s\)
are strictly below \(w_s\); the portion after it is exactly the actual
profile of \(z\). Therefore
\[
\mu_t-\mu_0=g+F_z(K_t-A_s).
\]
The equality itself holds whenever the horizon includes the anchor, even
on an actual source with an earlier rank drop.

For an enumerated short suffix \(\rho=((B_i,c_i))\), the common ceiling
in L5730 can consequently be sharpened to
\[
G_{\rho,h}=\min\bigl(12,G,\min_i(c_i+3),\min_{B_i\ge h}c_i\bigr).
\]
Discard options below four; use the same piecewise envelope otherwise.
For \(d<h\) its values are at most 3 and cannot support a failed
positive-time comparison. The original maximizing anchor may still have
gain above 12; this theorem chooses a different anchor.

**Scope and controls.** The rational failures in L5732 satisfy these
necessary real/profile conditions at integer anchors 28825743550745 and
102328708446629, yet their original binary cells are empty. This demonstrates
where source integrality remains necessary. Native \(3n-1\) cycles through
5 and 17 also have gain-four crossings but fail the literal finite-core
premise. The \(5n+1\) cycle controls lack the required crossing and literal
positive drift. No sign-blind exclusion is inferred.
