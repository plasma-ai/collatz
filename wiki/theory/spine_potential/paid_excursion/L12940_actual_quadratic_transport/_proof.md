---
name: theory/spine_potential/paid_excursion/L12940_actual_quadratic_transport/_proof
title: "L12940: Proof"
desc: "Actual-orbit quadratic transport with complete source cost."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L12940: Proof

***

For shortcut T(x)=x/2 at even x and (3x+1)/2 at odd x, fix one
positive integer m. Put X_n=T^(4n)(m), O_n equal to the number of odd steps
before time 4n, p_n=3^(O_(n+1)-O_n), and

    16X_(n+1)=p_n X_n+b_n,  Y_n=X_n/3^O_n,  g_n=b_n/3^O_(n+1).

The full linear carry matrix at height h and width K has raw entries

    Araw_(i,j)=b_(i+j)3^(O_(i+K+1)+O_j-O_(i+j+1)), i<h, j<=K.

Dividing each row by its full nonzero integer gcd gives A(h,K); a zero row
remains zero. These equations are equivalent to sum_j c_j3^O_j g_(i+j)=0.
The original linear value is phi(c)=sum_j c_jX_j, with endpoint X_(h+K).

The coefficient stopping time sigma(m) is the first u>=1 with 3^o_u<2^u.
A positive coefficient survivor means sigma(m)=infinity. Every local word,
state and endpoint below belongs to this same original.

Use the monomials j<=k,with original source vector V_(j,k)=X_j X_k. A coefficient
vector c defines

    Q_i(c)=sum_(j<=k) c_(j,k) 3^(O_j+O_k-O_(i+j)-O_(i+k)) X_(i+j)X_(i+k).

The exact recurrence is

    256 Q_(i+1)-Q_i = sum_(j<=k) c_(j,k)
      3^(O_j+O_k-O_(i+j+1)-O_(i+k+1))
      [p_(i+j)X_(i+j)b_(i+k)+p_(i+k)X_(i+k)b_(i+j)+b_(i+j)b_(i+k)].

Multiply row i by 3^(2 O_(i+K+1)) and divide by its full gcd. This is an
integer matrix B(h,K) with h rows and (K+1)(K+2)/2 columns. All exponents
are nonnegative. It retains the actual states, all cross terms, and endpoint
X_(h+K). If Bc=0, then

    256^h Q_h=Q_0, Q_h in Z[1/3],
    16^(2h) | Q_0=sum c_(j,k)X_jX_k in Z.             (QT)

For M=||c||_infinity, the positive-source bound is

    |Q_0| <= sum |c_(j,k)|X_jX_k
           < ((K+1)(K+2)/2) M (m+1)^2 (81/16)^(2K). (QC)

Thus a nonzero Q_0 and an upper bound below16^(2h) would contradict QT.
This proves the finite consumer, including its entire source and endpoint.
The operator cancels only at the actual orbit; it is strictly larger than
the formal polynomial-identity class in the formal invariant class.
For the state envelope, each shortcut step satisfies
T(x)+1 <= (3/2)(x+1) for x>0. Hence X_j<(m+1)(81/16)^j, giving QC.
The finite tests exhibit a nonzero quadratic when the corresponding linear
kernel is zero, so actual-value cancellation can exceed formal translation
invariance. Neither dimension nor this finite construction proves an upper
height estimate on an infinite survivor.
