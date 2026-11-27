---
name: theory/g0_cycles/L2444_raw_strip_entropy/_proof
desc: "Exact phase counts, finite coding multiplicity and uniform rotation discrepancy prove the abstract entropy formula."
tags: []
sources: []
created: 2026-10-27T15:17:26Z
updated: 2026-10-27T15:17:26Z
---

# theory/g0_cycles/L2444_raw_strip_entropy/_proof

***

Use the notation of the [claim](_index.md): theta=log_2(3),
alpha=theta-1, D=1+d and 0<d<1. Write p_D(l) for its abstract
positive-word count. The formula to prove is

    lim_(l->infinity) log_2(p_D(l))/l
      =d+max(d-alpha,0)log_2(3/4).                   (1)

## Exact fixed-phase count

After translating a strip lift into [0,D), write it as

    phi_j+b_j,    phi_j={t+j theta},    b_j in {0,1}.

The bit one is eligible precisely when phi_j<d. If
c_j=floor(t+(j+1)theta)-floor(t+j theta), then the exponent is
c_j+b_j-b_(j+1), with c_j in {1,2}. Positivity forbids exactly
c_j=1, b_j=0, b_(j+1)=1. If the right bit is eligible on such an
edge, the left bit is too, and the edge occurs precisely when

    phi_j<max(d-alpha,0).

These edges are disjoint: alpha>1/2 prevents two consecutive c_j=1.
If B positions are eligible and C of these edges occur, the exact
number of admissible assignments is

    2^(B-2C)3^C.                                   (2)

A fixed exponent word has at most two assignments at a fixed phase:
two bit vectors with the same differences can differ only by a
constant. As t varies, eligibility and floor increments change at
only O(l) endpoints, including their coincident or exact boundary cases.
Thus taking the union over phases changes the count by at most a
linear factor, and passing from assignments to words by at most two.
The strict range convention causes no loss: a finite path of range
less than D has a translate avoiding both strip endpoints.

Uniform irrational-rotation discrepancy for a fixed interval is o(l),
uniformly in the initial phase. One direct proof bounds every nonzero
Fourier average by 2/(l|1-exp(2 pi i k theta)|), uniformly in t,
and approximates an interval indicator from above and below by
trigonometric polynomials with arbitrarily small integral difference.
Therefore B=(l+1)d+o(l) and C=l max(d-alpha,0)+o(l), uniformly.
Equation (2), the two-to-one bound, and the linear number of phase
patterns prove (1).

## Scope

The proof counts all positive exponent words with the stated real
strip condition. It assumes neither an integer orbit nor rational
closure. Ordinary positive sources, rational controls and comparison
maps may realize only subsets. No cycle exclusion follows from an
abstract lower language count alone.
