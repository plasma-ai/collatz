---
name: theory/g2_divergence/L9435_source_preserving_digit_completion/_proof
title: "Proof: Source-preserving digit completion"
desc: "An odd digit minor corrects a prescribed original source with exact full content and critical height; free targets reconstruct the ordinary prefix lattice after the source charge."
tags: []
sources: []
created: 2026-10-28T03:48:09Z
updated: 2026-10-28T03:48:09Z
---

# Proof: Source-preserving digit completion

***

Use the positive shortcut map x -> (3x+1)/2 at odd x and x/2 at
even x, on one fixed positive integer x_0. Put z_t=x_t+1 and z_0=x_0+1.
Let O(t) count odd steps before t and define E_t by

    2^t z_t=3^O(t) z_0+E_t.

Write c_t=E_t/3^O(t), w_t=(3^O(t)+E_t)/2^t,
ell_t=floor(log_3 w_t), theta_t=log_3 w_t-ell_t,
k_t=O(t)-ell_t, rho=log_3 2 and K_s=ceil(s rho).
Under DIV (x_t tends to infinity), w_t tends to infinity,
R_t=z_t/w_t=(z_0+c_t)/(1+c_t) tends to R in [1,z_0], and

    theta_(t+1)=theta_t-rho+b_t mod 1, b_t>=0, b_t -> 0.

These are the deposit-free normalization conclusions of L4358.
A time t is pd when 3v_2(z_t)-2t dominates the same score at every u>=t.
H2 says some fixed V bounds the depths at cofinally many such times.
All other pd starts, including deep interior ones, remain eligible.

At legal refinement h>=0, a_t=ell_t-h lies in [0,O(t)],
u_t^h=floor(z_t/3^a_t), and the complete original pair is

    p_t^h=(3^(h+k_t), 2^t u_t^h-3^(h+k_t)z_0).

Both adjacent levels must exist before using
p_t^(h+1)-3p_t^h=(0,2^t d_t^h), d_t^h in {0,1,2}.
The aligned window of rows 0,...,M is

    W_s^h(t)=3^(K_s-k_(t+s)+k_t) u_(t+s)^h,
    D^h(t)=W^(h+1)(t)-3W^h(t).

A clean phase window has clocks and floors equal to the limiting formulas
at theta=theta_t. On a clock sector put

    a_s=ceil(s rho-theta), n_s=3^a_s 2^(M-s),
    y=3^h R 3^theta/2^M.

Then the unaligned quotient is floor(n_s y), and its aligned multiplier
is 3^(K_s-a_s), either one or three. Parity is unchanged. Increasing h
by one replaces y by 3y. Equivalently, the row-s digit parities are
those of floor(3^(h+j+1)R 3^phi)-3floor(3^(h+j)R 3^phi),
where phi is the fractional part of theta-s rho. Endpoint choices
have zero measure.

## Source-zero completion

An odd square minor of the full-rank digit matrix solves every prescribed
window over Z_(2). This is not a sourceful supplier. Every digit column
has complete source zero. For an odd-next target with N0=D*2^m and odd
denominator D, its complete pair is

    (0, D*2^(T+m)).

Its full gcd is its entire nonzero constant; primitive precision is zero.
It is not the seed-zero line, since its evaluation is nonzero. This is an
exact failure of converting the new rank theorem directly into surplus.

## Source-preserving correction

This repair uses source-null digits inside a specified affine source fiber,
which is outside the invalid source-null-as-supplier inference above.
Set M=m+1 and d=m+2. By L9434 choose d independent digit columns on the
late pd bank, making a d by d integer matrix C with entries at most six
and odd determinant. Let T be the shallow endpoint, use the original
column at T at refinement zero, and put S=3^k_T. Its aligned window is U.

Choose an odd integer r, and prescribe

    v_s=3^K_s 2^(m-s) for 0<=s<=m,  v_(m+1)=0.

Solve C lambda=v-rU over Q. Its common reduced denominator D is odd
and divides |det C|. Take D r copies of the original source column and
the digit columns with integer coefficients D lambda. Expand every digit
column as its literal h+j+1 column minus three times its h+j column.
The resulting actual selector has exact complete pair

    A=D r S,
    N0=D*2^m,
    B=D(2^(T+m)-z0 r S).

The same expanded selector has zero innovations through m-1 and an odd
next innovation. Since r,S,D are odd, the entire gcd(A,B) is D. Its
primitive pair is

    (rS, 2^(T+m)-z0 rS),

with nonzero evaluation 2^(T+m) and primitive precision T+m. No power
of two was lost and no source or target was refreshed.

All coefficients are explicitly charged. For example Hadamard gives
|det C|<=(6 sqrt(d))^d. If L=max_s |v_s-rU_s|, Cramer's rule bounds
each integral coefficient before any reduction of D by
d^(d/2)6^(d-1)L. Expanding a digit contributes coefficient norm four.
Here L<=3*2^m+27 z0 |r| at the sufficiently late endpoint.
Indeed Q_t=log_3(1+c_t) has vanishing increments, so eventually
k_(T+s)-k_T>=K_s-2 for the fixed window, and
U_s<=9u_(T+s)<27z0. On a clean endpoint window the sharper
L<=3*2^m+9z0|r| applies. L9434 does not require the endpoint itself to
be clean, so the larger constant is the unconditional charge. For an explicit full original triangle bound, any expanded level j<=h+3
satisfies

    2^(T-t)(|A_t^j|+|B_t^j|) < (1+2z0)3^(h+4)2^T.

Indeed A_t^j<3^(j+1)2^t and u_t^j<3^(j+1)z0, and
B_t^j=2^t u_t^j-z0 A_t^j. Thus the sum of absolute original pair
contributions is at most

    (1+2z0)3^(h+4)2^T (D|r|+4 sum_j |D lambda_j|).

Together with the determinant and Cramer bounds, this pays every
refinement, coefficient and original onset. Exact cancellation in the
final pair does not erase its triangle weight.

The source grid gives critical height, rather than an improvement past it.
Let V0=2^(T+m). Choose the positive odd r nearest
V0/((z0+1)S), once this is at least one. Then

    V0/(z0+1) <= H_infinity <= V0/(z0+1)+z0 S,
    S/V0 < 3*2^(-m)/(1+c_T) <= 3*2^(-m).

Thus the primitive max-norm surplus tends to log_2(z0+1), uniformly
in the selected late endpoint, with an explicit O_(z0)(2^(-m)) error.
The inequality is a matching critical construction; it cannot yield
unbounded surplus at the fixed original integer.

## Free-target prefix comparison

The same correction makes the ordinary-prefix comparison exact. Suppose
(a,b) is any primitive integer pair with a z0+b=2^(T+m)R_eval for
an integer R_eval. Prescribe the window S R_eval v and use a copies of the original source column. Solving the
digit correction and clearing its odd denominator D gives raw pair

    D S (a,b),

and full gcd D S. Thus the primitive output is exactly (a,b). In
particular a free target pays the original factor S in its target before
that factor is removed as odd content. This is not a new source of
precision or a cheap membership inference. The finite checks reconstruct every aligned row, including primitive prefix and seed-zero targets; source-zero targets are checked separately with their additional content.

The construction therefore resolves a quantitative occurrence and lift
link while still returning the ordinary prefix lattice. It does not
retire all growing-support or growing-refinement S2 suppliers. A useful
new target must be selected from an additional restriction of the one
actual integer orbit, rather than from membership in this full image.

For a nonprimitive target (a,b), the raw pair is still DS(a,b), but
its entire content is DS gcd(a,b). Thus target (0,2^(T+m)) loses every
dyadic precision bit, whereas (1,-z0) has zero evaluation and is never
consumed as a nonzero certificate. The primitive-target hypothesis in
the prefix comparison is essential.

All original coefficients, dyadic transports, odd target multipliers
and content are paid. The inequality
2^nu<=|az0+b|<=(z0+1)max(|a|,|b|) is a consumer, not a theorem
retiring every possible H2-conditioned supplier.
