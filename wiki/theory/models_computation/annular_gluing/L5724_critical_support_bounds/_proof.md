---
name: theory/models_computation/annular_gluing/L5724_critical_support_bounds/_proof
title: "Original-source and depth bounds at a critical support \u2014 proof"
desc: "Every literal P16 failure with first shifted-window support z has explicit finite source, depth and valuation bounds determined by the actual finite profile of z."
tags: []
sources: []
created: 2026-10-27T13:00:34Z
updated: 2026-10-27T13:00:34Z
---

# Original-source and depth bounds at a critical support — proof

## Definitions and failure hypothesis

Let \(S(n)=(3n+1)/2^{v_2(3n+1)}\) on positive odd integers. For one
unchanged source \(m\), put
\[
n_t=S^t(m),\quad a_t=v_2(3n_t+1),\quad
A_t=\sum_{i<t}a_i,\quad C_0=0,\quad C_{t+1}=3C_t+2^{A_t}.
\]
Then \(b_t=3^tm+C_t=2^{A_t}n_t\). Define
\[
H(n)=\lfloor\log_2(n^{16})\rfloor,\quad w_t=19t-10A_t,\quad
K_t=A_t+H(n_t),\quad j_t=\max\{u:A_u\le K_t\},
\]
\[
\mu_t=\max_{t\le u\le j_t}w_u,\quad T=j_1,\quad
R(n_t)=n_t^{10}2^{\mu_t-w_t}.
\]
Every window is finite because all \(a_i\ge1\). In particular the
rank is a positive integer without assuming convergence. This is the
rank of
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007]].

A P16 failure means \(R(n_t)\ge R(m)\) for all \(1\le t\le T\).
By
[[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_index|L5014's exact finite core]],
such a source has \(m\ge3080831\) and \(n_t\ge33\) for \(0\le t\le T\).
The argument below explicitly consumes that premise.

## The first shifted shell

Exactly,
\[
\frac{R(n_t)}{R(m)}
 =\left(\frac{b_t}{m}\right)^{10}2^{\mu_t-\mu_0-19t}.       \tag{1}
\]
For \(m\ge33\), write \(c=3+1/m\le100/33\).
If \(a_0\ge2\), then
\(K_1-K_0=H(3m+1)-H(m)-15a_0<0\):
\(c^{16}<2^{26}\), so the integer floor difference is at most 26.
Thus \(\mu_1\le\mu_0\) and (1) gives an immediate rank drop since
\(c^{10}<2^{16}<2^{19}\). A failing source therefore has \(a_0=1\).

Now \(n_1/m\) lies between \(3/2\) and \(50/33\).
The exact inequalities
\[
2^9<(3/2)^{16},\qquad (50/33)^{16}<2^{10}
\]
give \(K_1-K_0\in\{10,11\}\). Also
\(2^{15}<3^{10}<c^{10}<2^{16}\), so (1) says
\[
R(n_1)<R(m)\quad\Longleftrightarrow\quad \mu_1-\mu_0\le3.  \tag{2}
\]

Choose the first maximizing index \(s\) on \([1,T]\), and set
\(z=n_s,\ A=A_s,\ g=w_s-\mu_0\). By failure and (2), \(g\ge4\);
hence \(j_0<s\le T\) and \(H(m)<A\le K_1\).

For completeness the boundary jump costs no extra constant. Starting
at \(j_0\), the first letter crossing \(K_0\) uses at least
\(K_0-A_{j_0}+1\) valuation units. Thus at most \(A_s-K_0\) letters
occur between \(j_0\) and \(s\), and
\[
w_s-w_{j_0}
 \le19(A_s-K_0)-10(A_s-A_{j_0})
 \le9(A_s-K_0).
\]
Consequently \(g\le9(K_1-K_0)\le99\).

Every earlier \(w_u\), including \(w_0=0\), is strictly below \(w_s\).
The choice of the first maximizer matters here. For every \(1\le j\le s\),
\[
10(A_s-A_{s-j})<19j.                                    \tag{3}
\]
This is a constraint on every suffix of this same incoming integer word.

## Original height and time discount

The finite-core hypothesis gives
\[
\frac{b_s}{m}=\prod_{i<s}(3+1/n_i)\le(100/33)^s,\qquad
100^5<2^8\,33^5.
\]
Since \(s>0\), \(b_s^5<m^5\,2^{8s}\). Raising to the nineteenth
power and using \(b_s=2^Az\) and
\(\mu_0=19s-10A-g\) yields
\[
\begin{aligned}
R(m)^8
 &=m^{80}2^{152s-80A-8g}\\
 &>m^{-15}2^{15A-8g}z^{95}\\
 &>2^{-8g}m^{225}z^{95}.                                \tag{4}
\end{aligned}
\]
The last step uses \(A>H(m)\), which implies \(2^A>m^{16}\).

Let
\[
\lambda_z=\max\{19r-10A_r(z):A_r(z)\le H(z)\}.
\]
It is computed from the actual finite integer orbit of \(z\), and
\(R(z)=z^{10}2^{\lambda_z}\). Because \(s\le T\), failure implies
\(R(z)\ge R(m)\). Comparison with (4) gives
\[
m^{225}z^{15}<2^{8(\lambda_z+g)}.                        \tag{5}
\]
There is also the direct bound
\[
\frac{R(z)}{R(m)}
 =\left(\frac{b_s}{m}\right)^{10}2^{\lambda_z+g-19s}
 <2^{\lambda_z+g-3s}.
\]
It follows that
\[
3s<\lambda_z+g.                                        \tag{6}
\]
If the drift, original-horizon and support hypotheses hold, reversing
either (5) or (6) therefore gives a strict rank-drop certificate.
A bare numerical test without these premises is not valid.

## A finite inverse problem for each integer support

Define the integer quantities
\[
M(z)=\left\lfloor
 \left\lfloor\frac{2^{8(\lambda_z+99)}-1}{z^{15}}\right\rfloor^{1/225}
 \right\rfloor,\qquad
D(z)=\left\lfloor\frac{\lambda_z+98}{3}\right\rfloor .
\]
The outer operation in \(M\) is the exact nonnegative integer root.
Strictness and integrality in (5)–(6) give
\[
3080831\le m\le M(z),\quad 1\le s\le D(z),\quad
A_s\le H(M(z))+11.                                     \tag{7}
\]
If \(M(z)<3080831\), no failing source has this first support.
Otherwise (7) bounds both the number and total valuation of incoming
letters. One can enumerate a finite set of inverse words at this fixed
\(z\), retaining (3), literal divisibility, original intervals and every
original horizon/rank test. The theorem does not bound the possible \(z\)
uniformly or prove these finite problems all empty.

## Controls and scope

All profiles and carries belong to one unchanged positive integer.
For the native \(3n-1\) cycle minima 5 and 17, the corresponding supports
are 7 and 91, with \((g,\lambda_z)=(16,112),(23,207)\).
Neither numerical guard excludes them; their cycles also fail the
literal finite-core premise. For the native \(5n+1\) cycle minima 13
and 27, both the \(100/33\) drift and beyond-original-horizon hypotheses
fail. Their numerical inequalities must not be applied in isolation.
The replay checks these facts in the native arithmetic. A future uniform
exclusion still needs a property of the literal positive unit carry.

**Verification.** Author-recorded general argument with exact finite
calibrations. The finite-core computation is a stated dependency.
No independent or formal verification is claimed.
