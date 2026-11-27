---
name: research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/counting_fourier
title: "Weighted source counts and Fourier limits"
desc: "A conditional short-range Fourier estimate gives a power saving, while the absolute envelope cannot reach a single-orbit footprint."
tags: []
sources: []
created: "2026-10-30T00:49:09Z"
updated: "2026-10-30T00:49:09Z"
---

# Weighted source counts and Fourier limits

***

Let N(X,n) count positive integers through X surviving n steps at one
fixed coprime ratio p/q, q>2. By [[theory/models_computation/fixed_source_rigidity/L11320_survivor_counts_and_footprint/_index|the exact weighted count]],
only when M=q^n>X does N(X,n)=2^n mu_n([1,X]) hold for the
uniform measure on its 2^n least residue classes. Before that scale,
classes contain multiple ordinary sources and need their exact weights.

## Conditional short-range input

Suppose 0<rho<1 and

    0<epsilon<min(1,log(1/rho)/log 2),
    sum_(h=1)^H |mu_hat_n(h)| <= C H rho^n
       whenever q^(epsilon n)<=H<=q^n/2,

uniformly for all sufficiently large n, with a fixed C. This is an open
input, not supplied by complete-period bounds. For X>=3 choose a depth
with q^n>X and q^n/X>=q^(epsilon n). The normalized interval Fourier
coefficient is at most min(X/M,1/(2 min(h,M-h))). The frequencies
through ceil(M/X) contribute O(rho^n); each dyadic block above it
contributes O(rho^n), and there are O(n) blocks. Thus

    N(X,n)<=2^n X/q^n+O(n)(2rho)^n.

Write d=log_q 2<1 and r=log_q(1/rho)>0, and choose
n=ceil(log_q X/(1-epsilon)). The two exponents of X are

    (d-epsilon)/(1-epsilon),       (d-r)/(1-epsilon).

Both are strictly less than d under the displayed hypothesis. Absorbing
the logarithmic factor gives a power saving over X^d for the number
of infinite survivors. This conditional consequence does not prove its
short-range input or exclude one survivor with a logarithmic footprint.

For even q>=4, [[theory/models_computation/fixed_source_rigidity/L11319_absolute_fourier_envelope/_index|the complete-period mass bound]] forces
rho>=m_q=cot(pi/(2q))/q>1/2 by applying the short-range assumption
at H=q^n/2 and using symmetry. More decisively, the displayed absolute
triangle envelope itself is at least (2m_q)^n-(2/q)^n. This prevents
extinction through that envelope, without ruling out signed cancellation
or a different arithmetic proliferation argument.

## Wrapped arithmetic frequency

At p/q=9/8 and h=9^(m-1) modulo 8^m, substitution into the exact
cosine product gives for every m>=1

    f_m(h)=|cos(pi/8)| product_(j=0)^(m-2)
                      |cos(pi 9^j/8^(j+2))|.

For the last digit the phase is 1/8; for an earlier digit set
j=m-i-2. Inverses cancel to p^j modulo the remaining denominator.
The absolute cosine is periodic modulo one, so the formula continues
after the first real wrap. Its finite values give no asymptotic pointwise
exponent. For a character of exact conductor q^m with q a power of two,
h must be odd; the weaker condition q not dividing h admits intermediate
dyadic conductors. The numerical evidence keeps that distinction.
