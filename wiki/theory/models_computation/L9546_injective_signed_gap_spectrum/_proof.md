---
name: theory/models_computation/L9546_injective_signed_gap_spectrum/_proof
desc: "First differing ternary valuation proves uniqueness of signed digits; translation shows why a Fourier magnitude estimate loses the original endpoint phase."
tags: []
sources: []
created: 2026-10-28T05:32:03Z
updated: 2026-10-28T05:32:03Z
---

# theory/models_computation/L9546_injective_signed_gap_spectrum/_proof

Author-recorded proof. L9541 identifies the survivor residues with
$-\sum_i a_i\delta_i\pmod{3^k}$, where the sum is over one-based $B$
positions and each digit is $-1,0,1$. Consider two different digit tuples
and the first position $i$ where they differ. Their digit difference is
one of $\pm1,\pm2$, hence is a unit modulo three. The corresponding
summand has exact ternary valuation $i-1$, while every later summand is
divisible by $3^i$. Their sum is not zero modulo $3^k$. This proves
injectivity, including all signs and the exceptional initial $B$ when
that letter is present in the word.

With Fourier convention
$\widehat{1_S}(t)=\sum_{d\in S}\exp(2\pi i td/Q)$, expanding the
independent digit choices and using injectivity gives

$$\widehat{1_{S_w}}(t)=
\prod_{i:w_i=B}\bigl(1+2\cos(2\pi ta_i/Q)\bigr).$$

The critical mechanical density of $B$ is $\alpha=\log_2(3)-1$.
The one-factor absolute mean is

$$\int_0^1|1+2\cos(2\pi u)|\,du
=\frac13+\frac{2\sqrt3}{\pi}.$$

Indeed the expression is negative exactly on $(1/3,2/3)$; integrate
there and subtract twice its signed integral from its total integral one.
Also
$1+2\cos(2\pi u)=\sin(3\pi u)/\sin(\pi u)$ away from its isolated
zeros and poles. Both logarithms have integrable singularities, and a
change of variables shows
$\int_0^1\log|1+2\cos(2\pi u)|\,du=0$.
Neither identity implies independence among the actual frequencies
$ta_i/Q$ or a central limit theorem for their product.

For the information obstruction, choose $a\in A$ and $s\in S$.
Then $a\in S+(a-s)$. Translation multiplies every Fourier coefficient
by a unit complex phase and rotates the cyclic gaps; their magnitudes
and spacing are unchanged. Thus no criterion using only those invariant
data can certify $A\cap(S+c)=\varnothing$ for every $c$. The original
native split has one specified phase. Losing that phase cannot establish
its empty intersection; retaining it remains a possible route.

The argument is finite exact arithmetic about ordinary integer cylinders.
It neither chooses a different lift for an actual orbit nor excludes the
cycles of either control map. The spectral identity alone supplies no
positive hard-floor exponent.
