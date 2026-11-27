---
name: theory/g1_tower/L3294_phase_kink_pade/_proof
desc: |
  A supporting line at the strict phase kink isolates the determinant
  diagonal; an augmented minor bounds every later remainder coefficient.
tags: []
sources: []
created: 2026-10-27T02:30:00Z
updated: 2026-10-27T02:30:00Z
---

# theory/g1_tower/L3294_phase_kink_pade/_proof

[[theory/g1_tower/L3294_phase_kink_pade/_index|..]]

***

Put a_j=q^(-phi(j)) for j>=0. The successive differences of phi are
ceil(j/h). At a positive multiple K of h, the left slope is K/h and
the right slope is K/h+1. A supporting line of any strictly intermediate
slope touches the graph only at K. All matrix arguments below are
nonnegative because K>=n.

For a permutation term of B the arguments K+j-i have sum nK.
Convexity gives sum phi(K+j-i)>=n phi(K). Equality requires every
argument to equal K, hence requires the diagonal permutation. Since
v2(a_j)=phi(j), the diagonal is the unique least-order term. Therefore

    det B != 0,                 v2(det B)=n phi(K).

Writing Q=w^n+sum_(i<n)Q_i w^i, the cancellation equations at degrees
K,...,K+n-1 have precisely B as coefficient matrix. They have a unique
solution over Q. Taking P to be the part of QH below K gives the
claimed order at least K+n.

Adjoin column i=n and row j=n to B. Its determinant divided by det B
is the Schur complement

    a_K+sum_(i<n)Q_i a_(K+n-i)=[w^(K+n)](QH-P).

The same supporting-line argument gives the augmented determinant
order (n+1)phi(K). The displayed coefficient is therefore nonzero
and has order phi(K).

For the coefficient of degree K+n+t replace just the last row by
(a_(K+n+t-i))_(0<=i<=n). Before replacement all its arguments are
at least K. Increasing any such argument by t increases phi by at
least (K/h+1)t. Every permutation term of this new determinant has
order at least (n+1)phi(K)+(K/h+1)t. Cancellation can only increase
the order. Dividing by det B proves the stated coefficient bound.

For a nonzero w of valuation v>-(K/h+1), its first remainder term
has order phi(K)+(K+n)v. Every later term exceeds that order by
at least t(K/h+1+v)>0. Quadratic growth of phi ensures convergence
of H at every w in Q_2; the polynomial product has the same property.
The first term is uniquely least, proving the exact evaluated order.

Finally phi(j+h)=phi(j)+j+h gives

    H(w)=R(w)+(w/q)^h H(w/q).

The monic polynomial q^n Q_K(w/q), together with

    q^n R(w)Q_K(w/q)+q^n(w/q)^h P_K(w/q),

has a remainder of order K+n+h. The second expression has degree
at most K+h-1, because K>=n. Uniqueness of the monic cancellation
problem at K+h identifies these expressions with Q_(K+h),P_(K+h),
and proves the covariance. This identity asserts no reduction of
the primitive height after a pullback to an original bank.
