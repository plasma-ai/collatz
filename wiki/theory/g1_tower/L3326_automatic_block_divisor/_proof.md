---
name: theory/g1_tower/L3326_automatic_block_divisor/_proof
desc: |
  A two-state block identity and weighted exterior products give an integral cyclotomic divisor.
tags: []
sources: []
created: 2026-10-28T18:20:00Z
updated: 2026-10-28T18:20:00Z
---

# theory/g1_tower/L3326_automatic_block_divisor/_proof

***

Write tau for binary digit-sum parity. For t in {0,1} define

    P_a^t=sum_(0<=r<a)(6+r+(tau(r) xor t)),
    H_a^t(Q,z)=Q^(P_a^t)z^a,
    K_a^t(Q,z)=-sum_(ell=1..a)2^ell Q^(P_a^t-P_ell^t)z^(a-ell).

For L a power of two, tau(Lb+r)=tau(b) xor tau(r) when 0<=r<L.
Unrolling the original recurrence therefore gives

    w_(Lb+a)=H_a^(tau(b))(Q,Q^(Lb)) w_(Lb)
              +2^(Lb) K_a^(tau(b))(Q,Q^(Lb)),  0<=a<L.    (1)

The boundary w_(Lb) is the full original polynomial in X. No
independent bank or restarted prefix is substituted for it.

Fix a primitive mth root zeta and put ell=m/gcd(m,L). First assume
n<=L. Work over the power-series ring with coefficient field
Q(zeta)(X) and parameter Q-zeta. The numbers zeta^(Lb)
have ell possible values. For each t in {0,1} and each such value
lambda, expand the vector polynomials H^t(Q,z), K^t(Q,z) in powers
of z-lambda. Their kth Taylor vectors are analytic in Q; the
corresponding column terms contain (Q^(Lb)-lambda)^k, of order
at least k. The factors w_(Lb) and 2^(Lb) are analytic scalars
and cannot lower this order.

There are at most 4ell vector families at each nonnegative cost k.
In a nonzero exterior product no identical family vector can occur
twice, even though its coordinates depend on Q. Consequently every
term in the determinant has order at least

    sum_(j=0..n-1) floor(j/(4ell))
      =sum_(k>=1) max(0,n-4ell*k).                       (2)

This is a Taylor/exterior-product argument over a local ring. A
corank bound by itself would not imply the higher orders in (2).

For arbitrary n write a=Lc+r, 0<=r<L. Apply (1) at block b+c
and extend each row-block Taylor vector by zero outside its own
rows. There are C=ceil(n/L) row blocks and at most 4C ell families
at every cost. The same exterior-product count proves order at least
E=sum_(k>=1)max(0,n-4C ell*k).

Since this holds over the rational-function field in X, each
X-coefficient has that vanishing order. Conjugacy gives Phi_m^E
as a factor in Q[Q,X], and monicity gives divisibility in Z[Q,X].
For n=L divisible by four and m|n, C=ell=1 and

    E=sum_(k>=1)(n-4k)_+=n(n-4)/8.

The distinct cyclotomic factors are coprime, and their product over
m|n is Q^n-1. This proves the stated specialization.

## The complete block toll

The same unrolling defines B_L^t=-K_L^t for a complete block.
For a power of two h>=2, balance gives P_h^0=P_h^1=C_h,
where C_h=h^2/2+6h. Split a block of length 2h at its midpoint.
The second half complements the Thue state, increases every depth
by h and multiplies the forcing terms by 2^h. Hence

    B_(2h)^t(Q,z)=Q^(h^2+C_h)z^h B_h^t(Q,z)
                    +2^h B_h^(1-t)(Q,Q^h z).            (3)

The sum B^+=B^0+B^1 takes the plus sign in the second term;
the difference B^-=B^0-B^1 takes the minus sign. This recurrence
does not assert that a factor of B^- divides the full determinant.
Exact counterexamples to that extra implication are retained with
the price tests.

## Controls and limits

The proof is entirely polynomial and uses no ordinary integrality.
Reversing the sign of the inhomogeneous source transports the bank
by X -> -X, up to a global determinant sign. Specialization to a
different odd multiplier does not supply a price conclusion. No root
or its multiplicity is discarded.

At n=L=8, the checked modular root orders at m=1,2,3,4,8 are
9,5,2,4,4. These are upper bounds on true coefficient-content
multiplicity. The theorem gives the matching lower bound four at
m=4,8, so those two multiplicities are exact. At m=2 the established
interval is [4,5]. Positive modular orders alone prove no divisor.
