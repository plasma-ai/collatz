---
name: theory/models_computation/annular_gluing/L9326_native_comparison_sign_certificates/_proof
title: "Real sign certificates for native comparisons"
desc: "Exact argument, dependency roles, controls and limits of the stated result."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Real sign certificates for native comparisons

***

## Localization

The polynomial BF_N-A has no term below degree N. Each remaining
coefficient has absolute value at most H. Its finite geometric tail gives

```text
|(BF_N-A)(u)| < H u^N/(1-u).
```

Multiply by R/P=1-u and divide by |B(u)|. This proves the asserted
localization. Since F_N(u)>=0, robustness |B(u)|>H u^N implies rho<1.
It is sufficient for nonvanishing, not necessary.

## Nonnegative completion

Keep the given coefficients f_i=e_i for i<N. For n>=N define
b_0 f_n=sum_(j>=1)c_j f_(n-j), with f_i=0 for i<0. This extension is
nonnegative. Choose u<tau<1 sufficiently close to u that
sum c_j tau^j<b_0. A constant M bounds the finitely many initial
f_i tau^i; induction then gives f_n<=M tau^(-n). The series converges
at u, and multiplying it by B leaves exactly A, since all coefficients
above d vanish. Hence A(u)=B(u)sum f_i u^i>=0.

In particular a comparison with B=1-X^s has this sign protection for
every 0<u<1. Its numerator may have degree N-1, so the lemma does not
supply a useful degree or price for an arbitrary word.

## Integer payment and scope

Set U=P^d B(u), V=P^d A(u), T=P sum |b_j|Q^jP^(d-j).
The calculation of
[[theory/models_computation/annular_gluing/L9322_weighted_comparison_price/_index|L9322, whose stated parameters are 243/128]],
extends to the present parameters as follows. Iteration gives
Q^N y_N=P^N y_0+R sum_(i<N)e_i Q^i P^(N-1-i). In integers
localized at P, y_0+(R/P)F_N(u) is therefore zero modulo Q^N.
Multiply by P^(d+1)B(u), replace BF_N by A modulo X^N, and use
coprimality of P,Q. The resulting integer D=Py_0 U+RV is divisible
by Q^N. Also, since A is the degree-d truncation of BF_N,

```text
|A(u)| <= sum_j |b_j|u^j sum_(i=0)^(d-j) u^i
       < sum_j |b_j|u^j/(1-u).
```

The strict finite-tail bound and R=P(1-u) give |D|<(y_0+1)T.
Either real sign guard makes D nonzero, so Q^N<=|D| proves the
last assertion. Without a sign guard the same price conclusion
still holds whenever D is nonzero.

The auxiliary completion proves a real sign only. It is not asserted to
be the actual future of the integer orbit and creates no new original or
bank deposit. Neither guard is necessary for payment. On negative-sign
control coordinates y=0 or -1 positivity fails; on the native-five
125/128 lap, u>1 and the decaying-tail hypothesis fails. No assertion
here excludes those cycles.
