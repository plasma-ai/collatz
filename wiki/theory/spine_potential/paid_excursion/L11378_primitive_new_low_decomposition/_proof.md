---
name: theory/spine_potential/paid_excursion/L11378_primitive_new_low_decomposition/_proof
title: "Argument for L11378"
desc: "A primitive word splits at new coefficient lows, with exact run, carry and endpoint costs."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Argument for L11378

***

Use natural logarithms and count maximal odd runs, including a partial
terminal run. Put x_t=T^t(y), lambda_t=3^o_t/2^t. Distinct times
have distinct coefficients: equality would give 3^h=2^ell for ell>0.
A primitive word starts odd and has c<=3/2, with equality only for V=1.

Starting at t_1=1, successively take the first later t at which lambda_t
is below the current boundary coefficient. Primitivity makes the final
boundary t_(n+1)=L. Each segment between consecutive boundaries is
exactly a first coefficient-stopping excursion. This proves existence
and uniqueness and the length identity. A complete excursion ends at
an even input. Thus runs do not merge across its right boundary; the
leading odd letter merges into the first excursion precisely when w_1
is odd. This proves the run formula, including V=1.

For an excursion of length s, its final even step gives
c_i=mu_(s-1)/2 in [1/2,1). Equality 1/2 requires s=1.
The shifted coordinate Gamma_t=(x_t+1)/lambda_t is constant at an
odd input and increases by 1/lambda_t at an even input. It follows that

    g_i=(w_(i+1)+1)/c_i-w_i-1
       =sum_(even input j<s) 1/mu_j.

All these mu_j are at least one, and the last is 2c_i<2. Hence
1/2<g_i<=#even(E_i). Multiplying coefficients gives the stated
contraction budget. No admission or terminal even letter is discarded.

At a new-low boundary c<=lambda_t<=3/2. Monotonicity of Gamma gives

    w_i+1=lambda_t Gamma_t >= c(y+1),
    w_i+1<= (3/2) Gamma_L=(3/2)(z+1)/c.

At every even input of V, its pre-step coefficient is strictly greater
than c. Therefore

    z+1-c(y+1)=sum_(even input j<L) c/lambda_j

is nonnegative and is strictly smaller than #even(V) when that number
is positive. If V=1 both sides vanish. In particular an unconditional
strict endpoint bound is false: 3->5 gives equality 6=6.

For the last assertion it is useful to retain the precise embedding
test. If E(w) has coefficient d<1 and an actual prefix P:y->w has
c(P)>1/d while every proper nonempty suffix of P has coefficient
less than 1/d, then P E(w) is primitive. Indeed any proper prefix P'
with complementary suffix Q satisfies c(P')=c(P)/c(Q)>c(P)d;
the remaining prefixes are checked by the first-dip property of E.
Positive carry gives y<w, and sigma(y)>|P|+sigma(w).
Every new-low prefix above has all its proper suffix coefficients at
most one and satisfies this test. Thus its excursion start cannot
exceed all smaller sources' stopping times. Infinity is allowed in
that comparison. In particular w=2 mod 3 with finite sigma(w) and
c(E(w))>2/3 embeds via y=(2w-1)/3 and P=1.

Positivity and ordinary integrality are used in the shifted-coordinate
monotonicity and the actual embedding, not merely a word realization.
No state after the first odd image is divisible by three. For the
native minus map the appropriate shift is x-1 and the carry has the
opposite sign; its 5,7,10 cycle does not satisfy these windows.
For native five the primitive ceiling is 5/2. No assertion transports
by reflection or a change of multiplier.
