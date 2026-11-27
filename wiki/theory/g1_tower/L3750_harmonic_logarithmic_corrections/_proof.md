---
name: theory/g1_tower/L3750_harmonic_logarithmic_corrections/_proof
desc: Time outer factorization, convex harmonic updates, complete inherited-weight transport and two exact Haar improvement estimates.
tags: []
sources: []
created: 2026-10-28T17:43:02Z
updated: 2026-10-28T17:43:02Z
---

# theory/g1_tower/L3750_harmonic_logarithmic_corrections/_proof

***

## Complete normalized price

Write \(d\mu\) for normalized Haar measure on \(\mathbb T^2\).
For a strictly positive continuous density \(S\), let \(b(s,u)\) be its
time outer factor: \(|b|^2=S\) on the boundary, with positive time-zero
value

\[
b(0,u)=\exp\!\left(\frac12\int_{\mathbb T}\log S(s,u)\,ds\right).
\]

For example, the usual analytic Poisson integral of \(\tfrac12\log S\)
constructs this function for each fixed \(u\). Positivity and continuity
on the compact torus bound it above and below. Put

\[
h=\exp\!\left(-\frac12\int\log S\right)b.
\]

Then \(\int_u\log h(0,u)=0\) and exactly

\[
\|h\|_2^2+\|hF_N(s,u^2)\|_2^2
=\exp\!\left(-\int\log S\right)\int V_NS
=\exp B_N(S).
\tag{1}
\]

This is the normalized outer price of
[[theory/g1_tower/L3747_normalized_outer_prices/_index|L3747]], expressed
using the inverse density. Jensen gives

\[
B_N(S)-M_N
=\log\int V_NS-\int\log(V_NS)\ge0,
\qquad M_N=\int\log V_N.
\tag{2}
\]

All boundary rows of both norms are included. Approximation at a fixed cut
by positive trigonometric densities preserves (1) in the limit, but does
not prove spatial analyticity or a uniform bound as the cut grows.

## Harmonic mixture and certified finite improvement

Normalize each inverse channel by
\(J_j=\int V_N/D_j\), \(A_j=(J_jD_j)^{-1}\). Then
\(\int V_NA_j=1\), so \(\int V_NS_p=1\) and (1) gives
\(B(p)=-\int\log S_p\). This function is convex on the compact
probability simplex. Its gradient components are \(-r_j\), where
\(r_j=\int A_j/S_p>0\), and \(\sum p_jr_j=1\).

Set \(p'_j=p_jr_j\). At each phase the numbers
\(w_j=p_jA_j/S_p\) form a probability law. Concavity of logarithm gives

\[
\begin{aligned}
B(p)-B(p')
&=\int\log\left(\sum_jw_jr_j\right)\\
&\ge\sum_j\left(\int w_j\right)\log r_j
=\sum_jp'_j\log\frac{p'_j}{p_j}\ge0.
\end{aligned}
\tag{3}
\]

Terms with \(p_j=0\) are omitted; the update keeps them zero. The final
inequality follows from \(\sum p_jr_j=1\) and convexity of \(r\log r\).
For any other probability law \(q\), the supporting hyperplane gives

\[
B(q)\ge B(p)+1-\sum_jq_jr_j\ge B(p)-\Delta(p),
\qquad \Delta(p)=\max_jr_j-1.
\tag{4}
\]

Thus (4) bounds the exact Haar optimum. Evaluating it on a finite phase
sample bounds only the optimum for that sample.

For dilation channels, \(\int\log D_j=M_N\). The associated harmonic
weight \((\sum\pi_j/D_j)^{-1}\) has logarithmic mean at most \(M_N\)
by concavity. This reverses the first-term comparison for arithmetic
averages, but (2) still charges the complete ratio term.

## Literal old-weight transport

Suppose \(\int V_NS=1\). At the new complete cut \(M\), write
\(C=\int V_MS\). The literal old multiplier now has energy
\(e^{B_N(S)}C\). Include \(S/C\) as one channel in the new simplex.
If a new mixture improves its price by \(G\), then exactly

\[
B_M(\text{new})-B_N(S)=\log C-G.
\tag{5}
\]

The optimum has \(G\ge0\), since keeping the old channel is permitted.
Neither a reset reference nor a truncated product appears in (5).

For a general positive old \(S\), let
\(C=\int V_MS/\int V_NS\) and
\(d\nu=V_MS\,d\mu/\int V_MS\). Each actual selector polynomial
\(P_I=\sum_{t\in I}s^tu^{x_t}\) gives

\[
g_{I,j}=\log(1+|P_I(s,u^{a^{j+1}})|^2)
-\log(1+|P_I(s,u^{a^j})|^2),\qquad \int g_{I,j}=0.
\tag{6}
\]

The last equality uses invariance of Haar measure under integer spatial
dilation. Also \(|g_{I,j}|\le\log(1+|I|^2)\).
For a finite real vector \(\theta\), independent of the phases, set
\(S_\theta=S\exp(\sum\theta_jg_j)\). Its logarithmic mean is that of
\(S\), so its extra outer factor preserves the integrated initial
normalization. Direct substitution in (1) proves

\[
B_M(S_\theta)-B_N(S)=\log C+\Phi(\theta),
\qquad \Phi(\theta)=\log\int e^{\sum\theta_jg_j}\,d\nu.
\tag{7}
\]

Differentiation under the integral is justified by bounded features.
The gradient is their tilted mean and the Hessian their tilted covariance,
so \(\Phi\) is convex. In the one-feature case \(|g|\le L\), every
tilted variance is at most \(L^2\). With \(m=\int g\,d\nu\), Taylor's
formula yields \(\Phi(t)\le tm+t^2L^2/2\). For \(L>0\),

\[
\Phi(-m/L^2)\le-\frac{m^2}{2L^2}.
\tag{8}
\]

The zero feature needs no update. Formula (8) supplies a finite descent,
not a lower bound on its size along an orbit.

## Two exact Haar first tests

For the actual ternary source \(1\), the first two states are \(1,2\).
Put \(s=e^{i\theta}\), \(u=e^{i\phi}\). The phases
\(\alpha=\theta+\phi\), \(\beta=\theta+3\phi\) have independent
Haar law. The map has two lifts differing by
\((\theta,\phi)\mapsto(\theta-\pi,\phi+\pi)\), which reverses the
cosine in \(V=3+2\cos(\theta+2\phi)\). Thus its conditional mean
given \((\alpha,\beta)\) is \(3\).

Let \(D_0=3+2\cos\alpha\), \(D_1=3+2\cos\beta\), and
\(\kappa=(3+\sqrt5)/2\). Factoring
\(D(\alpha)=\kappa|1+e^{i\alpha}/\kappa|^2\) gives

\[
\int\log D=\log\kappa,
\qquad \int D^{-1}=\frac1{\sqrt5},
\qquad J_0=J_1=\frac3{\sqrt5}.
\tag{9}
\]

For the reciprocal integral, expand the two geometric series in the
factorization: its constant coefficient is
\(\kappa^{-1}/(1-\kappa^{-2})=1/\sqrt5\).
The equal harmonic mixture has price

\[
B_h=2\log\kappa-\int\log\frac{D_0+D_1}{2}
+\log\frac3{\sqrt5}.
\]

The single-channel price is \(B_0=\log\kappa+\log(3/\sqrt5)\).
On \([1,5]\), \(-(\log x)''\ge1/25\). Its midpoint gap is therefore
at least \((D_0-D_1)^2/200\). Each independent \(D_j\) has variance
\(2\), so

\[
B_0-B_h\ge\frac1{50}.
\tag{10}
\]

For the multiplicative test start at \(S=1/D_0\), choose
\(g=\log D_1-\log D_0\), and use \(\theta=-1/2\). Then
\(S_\theta=(D_0D_1)^{-1/2}\); the two densities have the same
logarithmic mean. Their exact price difference is

\[
B_0-B_{\rm geom}
=\log\frac{\mathbb E(D^{-1})}{(\mathbb E(D^{-1/2}))^2}.
\tag{11}
\]

On \([1,5]\), the absolute derivative of \(x^{-1/2}\) is at least
\(1/(2\cdot5^{3/2})\). The two-copy variance identity and
\(\operatorname{Var}(D)=2\) give
\(\operatorname{Var}(D^{-1/2})\ge1/250\). Using (9) in (11),

\[
B_0-B_{\rm geom}\ge-\log(1-\sqrt5/250)>\frac1{125}.
\tag{12}
\]

Both gains include the ratio integral. They occur on a finite prefix of
a cycle and give no H1 asymptotic estimate.

## Controls and remaining scope

For a pure period-\(p\) orbit, let \(L=\lceil N/p\rceil\) and
\(U_p=1+|\sum_{r<L}s^{pr}|^2\). Splitting \(F_N\) into its \(p\)
residue classes in time gives
\(|F_N|\le p(|\sum_{r<L}s^{pr}|+1)\). Hence
\(V_N/U_p\le1+2p^2\). Also

\[
\int|1-s^p|^2U_p=4,\qquad \int\log U_p\le\log4,
\]

where the second inequality follows by Jensen and
\(\int\log|1-s^p|^2=0\). This dictionary vertex has price at most
\(\log[4(1+2p^2)]\), uniformly in \(N\). The direct multiplier
\(1-s^p\) has the sharper full energy \(2+2p\) for \(N\ge p\).
Thus positive signed and quinary cycles remain admissible.

The construction uses integer graph exponents and one fixed source; the
convex identities themselves hold for all the controls. No ternary-specific
summable gain has yet been obtained. Equations (5) and (7) identify exactly
the cumulative upper estimate still needed.
