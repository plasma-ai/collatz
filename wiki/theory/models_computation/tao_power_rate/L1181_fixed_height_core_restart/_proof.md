---
name: theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/_proof
title: "Proof of the fixed-height core restart"
desc: "Uniform cut sets give the exact character decomposition; factorial moments give its hypergeometric tail."
tags: []
sources: []
created: "2026-10-25T02:00:00Z"
updated: 2026-10-25T02:14:24Z
---

# Proof of the fixed-height core restart

***

Use the negative-character convention:

    c_r(h;v)=E[e(-v X_r/3^r); A_r=h],
    p_r(h)=binom(h-1,r-1) 2^(-h),
    f^-_(r,h)(v)=c_r(h;v)/p_r(h).

Thus f^-_(r,h)(v)=f_(r,h)(-v) in L1178's positive-character convention;
their absolute values at v agree. Let H>k>=0 and h=H-k. A uniform positive
L-composition of H is a uniform (L-1)-subset of cut positions in
{1,...,H-1}. Let B count its cuts in {1,...,k}, and put r=L-B. Conditional
on B, its early cut set S={s_1<...<s_B} and its remaining positive
r-composition of h are independent and uniform. The first letter of the
remaining composition is the amount by which the next cut exceeds k.
This is a bijection even when a cut is exactly k.

Define

    C_S=u sum_(j=1)^B 3^(j-1)2^(k-s_j),
    P_B=binom(k,B)^(-1) sum_(|S|=B) e(-C_S/3^L).

Terms with impossible B are omitted. The exact residue decomposition is

    2^k u X_L = C_S + 3^B u X'_r mod 3^L.

Consequently

    f^-_(L,H)(2^k u)
      = sum_B [binom(k,B)binom(h-1,r-1)/binom(H-1,L-1)]
                    P_B f^-_(r,h)(u),       r=L-B.                (P6)

The weight in brackets is the hypergeometric probability. There is no
cold term: H>k has already forced a crossing. In particular, with

    B ~ Hypergeom(population H-1, marked k, draws L-1),
    r_bar = L-k(L-1)/(H-1),

we have

    |f^-_(L,H)(2^k u)| <= E |f^-_(L-B,h)(u)|.                    (P7)

This preserves the endpoint directly, without an all-twist bound followed
by Fourier inversion. It is useful specifically because only one remaining
height h is required. It still controls only the complex expectation on
the actual overlap event, not the positive marked-white majorant, the
complementary event, or the whole density problem.

For completeness, the exponential tail needs no independence assumption.
View B as the number of successes in k draws without replacement from a
population having success proportion p=(L-1)/(H-1). For t>=0, expand its
factorial moments to get

    E exp(tB)
      = sum_j binom(k,j) [(L-1)_j/(H-1)_j] (exp(t)-1)^j
      <= (1-p+p exp(t))^k.

Here (a)_j is a falling factorial and each ratio is at most p^j. Apply
the same argument to k-B for the lower tail. The centered Bernoulli
log-mgf has second derivative at most 1/4, so Chernoff gives

    P(|B-kp|>s) <= 2 exp(-2s^2/k).                              (P8)

When k=0 the cut count is deterministic; P8 is needed only for k>0.
For H=2L+O(1), k=aL+O(1), the center satisfies
r_bar=(1-a/2)L+O(1). On the stated band use the assumed exponential
coefficient bound; outside it use modulus at most one and P8. This gives
every exponent strictly below min(gamma(1-a/2-delta),2delta^2/a), after
absorbing finitely many small parameters into the constant. The proof uses
no statement about the frequency beyond its being an integer.
