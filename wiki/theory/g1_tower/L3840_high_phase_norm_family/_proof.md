---
name: theory/g1_tower/L3840_high_phase_norm_family/_proof
desc: Proof and scope of L3840.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:30:00Z
---

# theory/g1_tower/L3840_high_phase_norm_family/_proof

***

All logarithms are base two. For a nonzero integer zero relation x,
let g be its full gcd, H=max_i |x_i/g|, W=product_i out_q(x_i/g), and
Phi=log(H/W), where out_q removes factors two and q. We write R=H/W.
Nondegenerate means that no nonempty proper subsum vanishes.

For even d=2^(b-2), the elementary valuation formulas give
v2(q^d-1)=b for q=3 and q=5. Therefore D is positive odd and
prime to q. The displayed identity follows from 2^b D=q^d-1.
The term A is a q power, while B is odd and prime to q. The full
gcd is one; nondegeneracy follows by the parity and q argument for
these three input groups. The raw maximum is A: |C|<A, |B|<q^r,
and T<=q^r/2. Its outside product is D(q^r-T).
Consequently

    H/W=2^b/[(1-q^(-d))(1-T/q^r)].                  (1)

Each denominator factor is below one and positive. The first exceeds
1/2 since d>=2, and the second is at least 1/2. This proves the strict
bounds 2^b<H/W<2^(b+2), as well as the exact height formula.

For the lift, use the original columns of
[[theory/g1_tower/L3839_coupled_phase_transport/_index|L3839]].
Let G=out_q(z), nu=vq(z). Multiply (A,B,C) by Gq^nu.
An original first toll with outside part one and dyadic valuation zero
is a signed pure q power. Choose r+d so nu+r+d is at least its
phase; the source phase is already at least that phase. The difference
Gq^nu A-t0 is then divisible by this first toll. The last toll is a
signed 2^b q^nu, which divides Gq^nu C. Exact division gives both
integer transfer coefficients and the entire middle residual.
The outside coefficient D is allowed to vary here; it is not being
silently set to the least forced coefficient of L3839.

For explicit fixed sources use the even cycle states x=2 for 3x+1,
x=10 for 3x-1, and x=8 for 5x+1, with charts x+1, x-1 and 3x+1.
Take complete periods: respectively lengths 2j,3j,5j. Their first
even toll is a pure signed q power and the final even toll is a pure
signed dyadic term times the endpoint's q phase; b grows linearly.
Every actual parity step and both lifts are checked on eleven retained
prefixes, while the period identities establish the infinite families.
For x=2 and N=20, b=18, d=65536 and r=14 give Phi about 18.357.
These bounded cycles do not meet H1, so they do not refute L527.

The congruence q^d=1 modulo 2^b forces d to be a multiple of
2^(b-2). Thus exponential relative phase is necessary for this
unit-difference choice. Allowing a general remainder q^d W-2^b D
is covered instead by the intrinsic-height bound of L3838; with
log T+log Hc=O(N), that class cannot retain a linear full norm.
