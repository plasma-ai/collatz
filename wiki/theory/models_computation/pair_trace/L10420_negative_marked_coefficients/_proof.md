---
name: theory/models_computation/pair_trace/L10420_negative_marked_coefficients/_proof
desc: "A binomial-tail calculation bounds every negative marked word coefficient."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:30:00Z
---

# theory/models_computation/pair_trace/L10420_negative_marked_coefficients/_proof

***

For a particular word w of length n with h odd bits, write

    sigma_(n,k)(w)=binom(h,k)/[binom(n,k)2^(n-k)],
    eta_(n,k)(w)=sigma_(n,k+1)(w)-sigma_(n,k)(w).

These are word weights before terminal collisions; collisions are later
added with their full multiplicity. Let tau_(n,k)(p)=Pr(Bin(n,p)>k),
0<p<1, and define

    W_(n,h)(p)=sum_(k<n) tau_(n,k)(p) [-eta_(n,k)(w)]_+,
    B(p)=p+sqrt(p^2+(1-p)^2).

The following bound holds for every n>=1 and every 0<=h<=n:

    W_(n,h)(p) <= [np/(1-p)] 2^(-n) B(p)^n.          (10.1)

This is a finite combinatorial theorem, with no dynamical premise. Its
proof retains the sign condition that an unrestricted absolute bound loses.

Differentiate the binomial tail and use the exact formula for eta:

    tau'_(n,k)(t)=n binom(n-1,k)t^k(1-t)^(n-1-k),
    eta_(n,k)(w)=binom(h,k)(2h-n-k) /
                       [(n-k)binom(n,k)2^(n-k)].

Their product cancels the factor (n-k) exactly. If

    s_t(w)=2^(-n)(1+t)^h(1-t)^(n-h),
    K_t ~ Bin(h,2t/(1+t)),

then, by finite summation and integration,

    W_(n,h)(p)=integral_0^p s_t(w)/(1-t)
                         E[(n+K_t-2h)_+] dt.        (10.2)

The binomial variable here only packages a finite polynomial; it is not
an assertion about the future parity of an ordinary integer.

For t>0 set z=B(t)/(1-t)>1. It satisfies

    1-t+2tz=(1-t)z^2.

Since (n+K-2h)_+ <= n 1_(K>2h-n), the elementary inequality
1_(K>2h-n)<=z^(K-2h+n) gives

    s_t(w) Pr(K_t>2h-n)
       <=2^(-n) z^(n-2h)(1-t)^(n-h)(1-t+2tz)^h
        =2^(-n) B(t)^n.

B(t) increases on [0,1), directly by differentiation. Integrating (10.2)
and using 1/(1-t)<=1/(1-p) proves (10.1). The endpoint t=0 follows by
continuity. Thus the exponential estimate is derived here, not imported
as an external probabilistic result.

For the ORIGINAL L7799 parameters

    p=1/7, rho=487/500, gamma=99/100,

sqrt(37)<61/10 gives

    rho B(1/7) < (487/500)(71/70) < 99/100.

Consequently

    rho^n W_(n,h)(1/7) <= [n/(6*2^n)] gamma^n.      (10.3)



## Verification

Author-recorded proof, without independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The evidence record]] distinguishes the exact finite checks from the analytic deductions.
