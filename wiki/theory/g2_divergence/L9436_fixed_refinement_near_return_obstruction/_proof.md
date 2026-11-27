---
name: theory/g2_divergence/L9436_fixed_refinement_near_return_obstruction/_proof
title: "Proof: Fixed-refinement near-return obstruction"
desc: "At fixed refinement and limiting ratio, two-row rotation near-returns make the simultaneous three-digit annihilator mass tend to one."
tags: []
sources: []
created: 2026-10-28T03:48:09Z
updated: 2026-10-31T22:10:48Z
---

# Proof: Fixed-refinement near-return obstruction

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

These are the deposit-free normalization conclusions of L13250.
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

## Near-return obstruction

For any fixed h and R the three digit functions have finitely many
phase boundaries. The two-row character lambda=e_0+e_q annihilates
all three digits whenever their values agree at theta and theta-q rho.
If there are J0 boundaries in total, the common-zero measure is at least

    1-J0 ||q rho||,

where the circular displacement is chosen with least absolute value.
Along rotation convergents ||q rho|| tends to zero. Hence no fixed
refinement can give a uniform <2/5 bound for all orders and characters.
This is a word/phase obstruction, not an integer H2 counterexample or
a refutation of L4394's orbit-dependent fixed-refinement availability.

Exact rational-cell checks at R=1,h=0 and row pairs {0,84},{0,485}
certify common-zero mass above 2/5. Increasing h to 4,5,6 in the
specified paired controls gives certified mass below 2/5.

This gives the necessary scale warning: any proposed uniform bound must
pay for near-returns of the base rotation. A refinement responsive to
min_(1<=q<=M)||q rho|| is a concrete alternative to asserting a universal
linear period bound. No quantitative irrationality theorem is imported here.
