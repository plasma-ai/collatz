---
name: theory/g2_divergence/L9437_cofinal_pd_bank_schemas/_proof
title: "Proof: Cofinal original-pd bank schemas"
desc: "A minimal limiting phase-and-mask system supplies cofinal finite interpolation schemas at fixed refinement, with uncontrolled span and complete source price."
tags: []
sources: []
created: 2026-10-28T03:48:09Z
updated: 2026-10-28T03:48:09Z
---

# Proof: Cofinal original-pd bank schemas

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

## Cofinal finite schemas

This is a qualitative availability theorem with its original-source price explicit.

**Claim (author argument).** Under DIV/H2 there is one fixed refinement h
and a phase interval suitable for L4394 such that, for each fixed order m,
its interpolation columns occur on cofinally many full actual-pd banks with
one fixed finite set of relative offsets. Their span B_m may depend on the
whole orbit and on m. The relative modified-clock profile and quotient-row
data may be kept fixed. No upper bound on B_m, onset, or its relationship to
order/refinement is asserted. All columns keep the original source pullback.

**Bounded-gap proof.** Let a_t indicate the full actual pd mask. In this
branch no sufficiently late pd gap exceeds G. Take the tail accumulation set
of

    X_t=(theta_t,(a_(t+r))_(r in Z))

in the compact space circle times {0,1}^Z. Pad undefined negative indices;
they disappear in tail limits. Since theta_(t+1)=theta_t-rho+o(1), the
accumulation set is invariant in both directions under
F(theta,a)=(theta-rho,shift a). Forward invariance follows by advancing the
approximating times; backward invariance follows by taking a subsequential
limit of their predecessors. Compactness gives a nonempty minimal compact
F-invariant subset Y: nested closed invariant subsets have nonempty intersection.

The phase projection of Y is the whole circle, being nonempty, closed and
invariant under irrational rotation. Let E_Y be the projection of
Y intersect {a0=1}. It is closed. The inherited gap bound makes finitely
many translates E_Y+jrho, j=0,...,G, cover the circle. The elementary
finite closed-cover argument from L4394 gives an interval inside E_Y.

Choose h once large enough for L4394's interpolation on a compact subinterval.
At fixed m it requires finitely many open phase cells J_i inside that interval,
away from their floor/clock boundaries. Each
U_i=Y intersect {a0=1,theta in J_i} is a nonempty open subset of Y.
Every forward orbit in a minimal compact system is dense. Fix y in Y whose
phase avoids the countable clock-boundary orbit; such a phase exists because
the projection is the circle. Choose finite distinct times d_i>=0 with
F^(d_i)y in U_i, and B_m covering these offsets and their window endpoints.

Because y is an original tail limit, arbitrarily late original times b
approximate its mask block through B_m exactly. On that fixed horizon all
cumulative phase perturbations tend to zero and R_t tends to R. Interior
margins in the chosen cells make the floors and window clocks precisely the
required ones. Divergence eventually makes every residue level available.
The generic initial phase also stabilizes the finite k_(b+d)-k_b profile.
Thus the actual banks at b+d_i have the same finite schema at cofinally many
b. This is stronger than choosing separate arbitrarily late visits with no
uniform span along any cofinal sequence.

**Long-consecutive-pd proof.** Arbitrarily late consecutive pd blocks of
arbitrary length give tail limits with all-one mask. Irrational-rotation
finite nets within those blocks give the same finite-offset conclusion. All
large depths remain in the full mask; no shallow-depth cutoff is imposed.

## Full original-source price

For a fixed schema with onset b and last offset D, its complete source has

    A_b=3^(h+k_b) A_rel,
    A_rel=sum_i gamma_i 2^(D-d_i)3^(k_(b+d_i)-k_b),
    B_b=2^(b+D)N0-z0 A_b.

A_rel and N0 are fixed for that schema. Content still comes from BOTH
coordinates. In the unit construction N0=3*2^m and an odd source gives entire
gcd only three, not 3^(h+k_b). Local recurrence therefore does not erase the
original source. When c_t tends to infinity, a fixed schema even has
A_b/2^(b+D) tending to zero; changing the selector to compensate incurs a new
coefficient price.

The exact remaining price question is to couple B_m to the interpolation
cell width, refinement and this source factor, or obtain a different paid
selection from the fixed schemas. Minimality alone has no quantitative return
function. The phase-hole obstruction rules out a bound at every onset, but
not a useful estimate on cofinal good schemas. An estimate must keep the same
positive integer and nonzero target on the same indices. This is not an unbounded-surplus supplier.
