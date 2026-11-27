---
name: theory/g1_tower/L3280_automatic_tail_hankel_valuation/_proof
desc: |
  Binary block identities give an exact Hankel valuation, and the tail
  expansion transfers it to the compatible reset bank without an integer premise.
tags: []
sources: []
created: 2026-10-26T10:39:00Z
updated: 2026-10-26T10:39:00Z
---

# theory/g1_tower/L3280_automatic_tail_hankel_valuation/_proof

***

## Binary determinant identities

Put `epsilon_j=(-1)^t_j`. The binary recursion gives

    t_(2j)=t_j,       t_(2j+1)=1-t_j,
    epsilon_(2j)=epsilon_j,  epsilon_(2j+1)=-epsilon_j.

Let `u_j=t_j+t_(j+1)` in F_2 and `U_m=(u_(i+j))_(i,j<m)`.
Then `u_(2j)=1` and `u_(2j+1)=1+u_j`. Reordering both rows and
columns by parity gives

    U_(2m) = [ J    J+U_m ],
             [ J+U_m   J ]

where J is the all-ones m-by-m matrix. Add the first block row to the
second and then the first block column to the second. The result is
`[J,U_m;U_m,0]`, whose determinant is `det(U_m)^2` in F_2.
Since `det(U_1)=1`, every `U_(2^r)` is invertible over F_2.

Now let `F_m=(epsilon_(i+j))_(i,j<m)` over Z and let F'_m be the
same matrix with its sequence index shifted by one. Parity reordering
and one block row addition give the exact identity

    det F_(2m) = det F_m det(F'_m-F_m).

The entries of `(F'_m-F_m)/2`, reduced modulo 2, are u_(i+j).
Consequently, for m a power of two, the second factor has valuation m.
Induction from `det F_1=1` proves

    v2(det F_n)=n-1                  (n a power of two).       (1)

Let C_n be the sum of the cofactors of F_n, so that
`det(F_n+cJ)=det F_n+c C_n`. Subtract column zero from every other
column. Each of those n-1 columns is even. After dividing them by 2,
the determinants defining `det F_n/2^(n-1)` and `C_n/2^(n-1)`
differ only in their first column: respectively epsilon_i and 1.
These columns agree modulo 2. Equation (1) therefore also gives

    v2(C_n)=n-1.                                           (2)

For either sign sigma, the matrix with entries

    ((A+1)+sigma (A-1)epsilon_(i+j))/(2A)

is `beta J+sigma alpha F_n`, where
`alpha=(A-1)/(2A)` and `beta=(A+1)/(2A)`. Its determinant equals

    (sigma alpha)^(n-1) (sigma alpha det F_n + beta C_n).     (3)

If s=v2(A-1)=1, alpha is odd and beta is even, so the first summand
alone has valuation n-1. If s>=2, beta is odd and alpha has valuation
s-1; the second summand alone has valuation s(n-1), while the first
has valuation sn-1. Thus in both cases (3) has valuation s(n-1).
All these arguments include n=1.

## The same compatible bank

The series for rho converges because T_j increases to infinity. The
prefix recurrence gives the exact convergent tail expression

    M_j(rho)=-eta sum_(r>=j) 2^(T_r-T_j)/A^(S_(r+1)-S_j)
            =-eta A^(-d_j)+O(2^(1+d_(j+1))) in Z_2.          (4)

In particular each M_j(rho) is odd. This is evaluation at one rho,
not at separately selected finite integer realizers.

For a power of two a and 0<=h<a, binary expansion gives
`t_(a+h)=1-t_h`. Since a>=2n, this covers h=i+j for i,j<n.
Using `d_(a+h)=a+h+1+t_(a+h)`, factor odd powers of A and the
unit -eta from the rows and columns of the leading matrix in (4).
The remaining matrix has entries

    A^(-t_(a+i+j))=((A+1)-(A-1)epsilon_(i+j))/(2A).

Its determinant valuation is s(n-1) by (3). Each error entry in (4)
is divisible by `2^(a+3)`, since `d_(j+1)>=j+2`. The determinant
of the actual matrix differs from the determinant of its leading
matrix by a multiple of `2^(a+3)`: every term of the difference
contains at least one error entry, and all other entries are integral
at 2. The inequality a>=s(n-1) makes this error valuation strictly
larger than s(n-1). The exact valuation in the statement follows.

## Formal H1, with integrality kept separate

Take A=3 and eta=1. Set `x_0=2rho-1` in Z_2. The odd banks from (4)
obey

    2^(1+d_(j+1)) M_(j+1)=3^d_j M_j+1.

Thus the shortcut orbit has exactly d_j consecutive odd steps and one
even step at each reset. Write `c_0=0`, `c_(j+1)=c_j+d_j+1` for
run starts, and `e_j=c_j+d_j` for exits. At `t=c_j+r`, where
0<=r<=d_j, its depth `a_t=v2(x_t+1)` is d_j-r.

Define `B_t=3a_t-2t`. Within an odd run B decreases by 5 per step.
The difference between consecutive run-start values is

    B_(c_(j+1))-B_(c_j)
       =3(d_(j+1)-d_j)-2(d_j+1) <= 2-2j,

since `0<=d_(j+1)-d_j<=2` and d_j>=j+1. Hence all c_j with
j>=2 are present-dominated: their B values dominate every later
run start and all intermediate times. There are infinitely many.

Conversely, a present-dominated time in run j must in particular
dominate c_(j+1). If its depth is a_t, comparison gives

    5a_t-2e_j >= 3d_(j+1)-2e_j-2,
    a_t >= (3d_(j+1)-2)/5.                                (5)

An exit of depth zero cannot satisfy (5). As j tends to infinity,
the lower bound in (5) tends to infinity. This proves H1 for this
formal orbit in exactly the stated present-dominance sense.

There is no assertion that rho, or 2rho-1, is a positive integer.
In particular, formal H1 and finite prefix realizability have not been
substituted for the positive-integer premise of L527.

## Scope and controls

For A=3 and A=5, s is respectively 1 and 2, and a=2n meets the
required size condition. The proof carries both offset signs unchanged.
For an actual integer 5x+1 orbit, its separate chart congruence
`2^d M=1 mod3` must still be retained; none is inferred here from a
formal bank in Z_2. Constant-depth cyclic tapes lie outside this depth
pattern. No polynomial root, including the seed-seven fixture, is
removed from the integer interface.

The valuation is for the raw rational bank determinant. Clearing
denominators and dividing full content change its valuation and height;
this theorem gives neither of those costs. It also concerns the specified
windows, and does not exclude a useful adaptive sampling construction.
