---
name: theory/g2_divergence/L780_primitive_seed_hankel_forms/_proof
title: Proof of primitive seed-Hankel forms
desc: |
  Two determinant-preserving difference operations leave only one
  seed-dependent entry. Integer clearing, scalar content removal,
  and the literal depth valuations give the complete conditional
  fixed-anchor consumer.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Proof of primitive seed-Hankel forms

***

Use the notation of the
[[theory/g2_divergence/L780_primitive_seed_hankel_forms/_index|claim]].
The prime subscript on b_s' distinguishes the scalar coefficient from
the original sequence b_j. All matrix indices start at zero.

## The exact bordered determinant

The literal macro identity gives

```text
g_0=128Z_0,
g_j=(729/512)g_(j-1)+217b_j             for j>=1.    (1)
```

This also follows from L777's formal identity
`G(X)=(217F(X)-(217-128Z_0))/(1-X/x)` with coefficients g_j.
The rational coefficient formula does not identify the real and
two-adic evaluations of F.

Begin with the Hankel matrix H=(g_(i+j)) of size s. In descending
column order j=s-1,...,1, replace column j by column j minus
(729/512) times column j-1. Equation (1) makes its entries
217b_(i+j). Descending order ensures that the subtracted column
is still the original one. Next, in descending row order
i=s-1,...,1, replace row i by row i minus (729/512) times
row i-1. The resulting matrix is

```text
T[0,0]=128Z_0,                    T[0,j]=217b_j,
T[i,0]=217b_i,
T[i,j]=217(b_(i+j)-(729/512)b_(i+j-1))  (i,j>=1).    (2)
```

Both operations preserve the determinant. Multiplying all s rows
by D_s, and the s-1 rows with i>=1 by 512, gives exactly M_s(Z_0).
The largest b-index in (2) is 2s-2, so every D_s b_j is an integer.
Therefore

```text
det M_s(Z_0)=512^(s-1)D_s^s det H.                  (3)
```

Replacing the upper-left entry by 128D_s z defines M_s(z).
It is the only seed-dependent entry, so the determinant is affine
in z, with integer coefficients alpha_s,beta_s computed by ordinary
integer determinants. For example,
`beta_s=det M_s(0)` and `alpha_s=det M_s(1)-det M_s(0)`.
The same calculation applies at s=1: M_1(z)=(128z).

## Literal valuation and common-content loss

At the beginning of macro j the actual first depth is 2+eta_j.
Thus `v_2(Z_j)=2+eta_j`, and

```text
v_2(g_j)=7+S_j+v_2(Z_j)=9+S_(j+1).                 (4)
```

Every term of the determinant H has valuation
`9s+sum_i S_(i+pi(i)+1)` for its permutation pi. Their sum
has valuation at least 9s+mu_s whenever it is nonzero. Since D_s
is odd, (3) gives

```text
v_2(det M_s(Z_0)) >= 9(s-1)+9s+mu_s
                         =18s-9+mu_s.              (5)
```

This lower bound allows cancellation among determinant terms; it does
not claim their least valuation is unique. It uses the actual depths,
not merely a freely specified binary source.

If alpha_s and beta_s are not both zero, their positive gcd c_s
divides the affine expression for every integer z. Hence L_s is an
integral primitive linear form. Dividing (5) by c_s loses exactly
v_2(c_s), giving the claimed bound nu_s for a nonzero L_s(Z_0).
No content is discarded from the valuation budget. Equations (3)--(5)
use only the first 2s-1 macros: the last bit supplies the last depth
in (4), while M_s itself uses counts only through 2s-2.

For a primitive nonzero pair (a_s,b_s'), a_s=0 implies b_s'=1 or -1.
If a_s!=0 and L_s(z)=0 for an integer z, then a_s divides b_s'.
Primitivity forces |a_s|=1. The remaining case has precisely the
integer zero -b_s'/a_s. This proves the stated arithmetic test.

## Unbounded nonvanishing and the exact height obligation

Under an infinite literal positive realization, L777 proves that eta
is aperiodic and F is not a rational formal series. Equation (1)'s
formal quotient G is likewise nonrational and has g_0=128Z_0!=0.
L777's elementary Hankel defect argument gives unbounded s with
`det(g_(i+j))!=0`. At those s, (3) proves both c_s>0 and
L_s(Z_0)!=0. Thus the primitive forms are nonzero at the actual
seed at unbounded levels; this is not inferred from the finite tests.

For any such index, integrality and (5) imply

```text
2^nu_s <= |L_s(Z_0)| <= max(1,Z_0) h_s.             (6)
```

If `nu_s-log_2(h_s)` tends to infinity through every index with
c_s>0, (6) fails at all sufficiently large nonzero Hankel indices,
since Z_0 is fixed. This proves the source-only sufficient condition.
The same argument works on any unbounded sequence on which the margin
tends to infinity and L_s(Z_0) is nonzero. Existence of unbounded
favorable heights on one sequence and unbounded nonvanishing on another
does not establish their conjunction.

No bound on h_s is proved here. The cofactors defining alpha_s and
beta_s can have logarithmic height quadratic in s before content
removal, and primitivity alone supplies no linear bound afterward.
The conditional height premise and the local exclusion it would imply
therefore retain their stated open status. ∎
