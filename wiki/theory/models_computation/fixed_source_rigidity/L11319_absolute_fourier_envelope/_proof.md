---
name: theory/models_computation/fixed_source_rigidity/L11319_absolute_fourier_envelope/_proof
title: "Proof of L11319"
desc: "Complete author argument for an exponential floor for the absolute fourier envelope."
tags: []
sources: []
created: "2026-10-30T00:45:26Z"
updated: "2026-10-30T00:45:26Z"
---

# Proof of L11319

***

**Standing.** Author-recorded, without independent review.

Let p>q>=2 be coprime, q even and c=p-q. The 2^n binary source
residues modulo M=q^n have uniform measure mu_n and coefficients

    a_i=-c p^(-i-1)q^i modulo M,
    f_n(h)=|mu_hat_n(h)|=product_(i<n)|cos(pi h a_i/M)|,
    L_n=M^(-1)sum_(h=0)^(M-1) f_n(h).

Set m_q=cot(pi/(2q))/q and M_q=csc(pi/(2q))/q. Split
h=u+j q^(n-1). All factors except i=0 are independent of j and
form f_(n-1)(p^(-1)u), using the smaller modulus. The remaining
unit coefficient permutes j modulo q. Its average is

    S_q(x)=q^(-1)sum_(j=0)^(q-1)|cos(pi(x+j/q))|.

For even q, on 0<=x<=1/q the cosine signs are constant between
the endpoints, and summing the two geometric trigonometric sums yields

    S_q(x)=cos(pi(x-1/(2q)))/(q sin(pi/(2q))).

Its minimum is m_q and its maximum M_q. Summation over u, for which
p^(-1) is a permutation, gives m_q L_(n-1)<=L_n<=M_q L_(n-1).
Starting at L_0=1 proves m_q^n<=L_n<=M_q^n.

Independently, character orthogonality makes the second moment 2^(-n).
For q>2 the fourth moment is (3/8)^n. To see the latter, a relation
between two binary digit sums has each digit difference in [-2,2].
At its first differing position, reduction modulo q forces that difference
to be zero, since its coefficient is a unit and 2<q. Repeat after division
by q. Thus equality of the sums modulo q^n is coordinatewise equality
of their digit sums. Each coordinate has six permitted binary quadruples
out of sixteen. For the second moment use the same argument on [-1,1].

## The absolute-envelope lower floor

For an integer 1<=X<M define the displayed Fourier triangle envelope

    E(X,n)=2^n sum_(h=1)^(M-1)
              min(X/M,1/(2 min(h,M-h))) f_n(h).

Each weight is at least 1/M, because X>=1 and min(h,M-h)<=M/2.
Consequently

    E(X,n)>=2^n(L_n-1/M)>=(2m_q)^n-(2/q)^n.

For q>=4, put x=pi/(2q)<=pi/8. The function x cot(x) decreases
on (0,pi/2), since sin(x)cos(x)<x. Hence
m_q=(2/pi)x cot(x)>=cot(pi/8)/4=(1+sqrt(2))/4>1/2.
The floor is exponentially growing in n. At n at least a fixed positive
multiple of log X it has a positive-power lower bound and cannot furnish
an upper count below a single positive orbit's logarithmic footprint.
This rules out this envelope as an extinction estimate, not signed Fourier
cancellation or the use of actual indicator-coefficient zeros.

For q=2, all source residues occur, f_n(h)=0 for h!=0, m_2=1/2,
and the displayed lower bound is zero. The genuine infinite ceiling-map
control is respected. The small-level cosine checks are floating-point
calibration only; the proof of the bound and moment identities is exact.
