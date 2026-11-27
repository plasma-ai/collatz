---
name: theory/models_computation/weak_proper_interpretations/L5316_spectral_tail_necessary_condition/_proof
desc: "An actual all-ones suffix family converges to the dominant odd spectral projector."
tags: []
sources: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:20:00Z
---

# theory/models_computation/weak_proper_interpretations/L5316_spectral_tail_necessary_condition/_proof

***

Let m>=1 and k>=1. The actual positive integer

    n=(m+1)2^k-1

has binary word b(m)t^k. It is odd and at least 3, and

    C(n)=(3m+3)2^(k-1)-1

has word b(3m+2)t^(k-1). Thus the assumed literal weak inequality is

    R(T^k z(m)) >= R(T^(k-1) z(3m+2)).

Let v be a right eigenvector for mu. Simplicity gives ell v!=0 and
the dominant projector P=v ell/(ell v). The elementary Jordan form
estimate gives T^k/mu^k -> P: the polynomial factors from any smaller
Jordan blocks are dominated by their strictly smaller exponential moduli.

Evenness and positive homogeneity imply R(cz)=|c|^q R(z) for real c.
Divide the displayed inequality by |mu|^(qk). Continuity then gives

    R(P z(m)) >= |mu|^(-q) R(P z(3m+2)).

For every u,

    R(Pu)=|ell u|^q R(v)/|ell v|^q.

The common factor is strictly positive. Cancel it and take positive
q-th roots to obtain ST. The formula remains valid when a projection
vanishes, since continuity and positive-degree homogeneity imply R(0)=0.

No uniform limit in m is exchanged: m is fixed while k tends to infinity,
and the result follows separately for each m. All approximating words
are finite canonical numerals of positive integers.
