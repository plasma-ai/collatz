---
name: theory/models_computation/moving_height_blocks/L12337_moment_high_reduction/_proof
desc: |
  Exact author argument with its native scope and remaining limitations.
tags: []
sources: []
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:15:00Z
---

# theory/models_computation/moving_height_blocks/L12337_moment_high_reduction/_proof

***

Use the exact native core, payoff and conditional reference on the
[[research/moving_height_block_potential/source_carry_phase/source_norms|source-norm page]].
This is the same core as
[[theory/models_computation/moving_height_blocks/L11479_native_reveal_reduction/_index|L11479]],
including k=t and k=t-1. Let W_0=2^(h-1),rho=29/30 and
D_h=(6/5)W_0 rho^(2h).

## A uniform conditional moment reduction

Set

    p=33/32, s=33/64, q=3^s, v=2^s,
    lambda_p=(1+q)/(2v), a_p=q/(2v-1),
    b_p=2q^2/[v(1+q)], delta_p=(q-1)/(q+1),
    c_p=1/[2(1-2^(-1-s))], eta=4999/5000.

For each h>=4200 the following implication holds:

    MG_p(h): sum_(x in A_h) F(x)^p <= (13/5)W_0 lambda_p^(2h)
      => Qhat<D_h => HIGH(h).                         (MP)

MG_p itself is not proved. The range 71<=h<4200 is unpaid by this
implication.

To prove it, put p0=1/log2(3). The exact first-h count on all odd
originals is K=1+Bin(h-1,1/2). Admission to A_h requires

    K-1>p0*h+p0-2-p0*log2(1+epsilon)>p0*h+2p0-3,

where the last inequality is equivalent to 1+epsilon<3/2.
Thus the binomial-tail proof of
[[theory/models_computation/moving_height_blocks/L12161_native_survivor_prefactor/_index|L12161]]
applies to N_h=|A_h|, even though A_h is not identified with the actual
first-survivor set. It gives

    N_h<(12/sqrt(h))W_0 2^(-Ih), I=1-H_b(p0)>49/1000.

The last strict inequality follows from p0>63/100, certified by
3^63<2^100, monotonicity of binary entropy above 1/2, and
100^1000<2^951*63^630*37^370. Holder and MG_p now give

    Qhat<=N_h^(1/33) [sum F^p]^(32/33)
      <[12*(13/5)^32]^(1/33) W_0
         [2^(-49/1000)*lambda_p^64]^(h/33).

We dropped the factor h^(-1/66)<=1. Exact root enclosures and integer
comparisons establish

    lambda_p<96601/100000,
    12*(13/5)^32<(11/4)^33,
    [2^(-49/1000)*lambda_p^64]^(1/33)<rho^2 eta,
    (11/4)eta^4200<6/5.

For the decay comparison the check is the rational inequality
(96601/100000)^64000<2^49*(rho^2 eta)^33000.
This proves (MP), since Lhat>=0. With a quadratic moment the analogous
factor is lambda_2=1, and this source-count upper-bound method has
insufficient exponential decay. That observation is not a refutation
of the actual quadratic cell cost.

## The exact native signed input

Start after the forced first odd bit of the second proper word. Let w_r
be the count in the next r actual shortcut bits, 0<=r<=H. Define

    M_(p,r)(x)=a_p lambda_p^(H-r)
                  [3^(t+w_r)/2^(A+r)]^s,

and freeze it for r>H. Its next-bit multipliers are 2/(1+q) and
2q/(1+q). These are an algebraic identity on actual paths; they are
not a fresh-bit probability law for an already fixed original.
The raw auxiliary second word has u=1+w_H and D>=H+1, so

    M_(p,H)=c_p [3^(t+u)/2^(A+H+1)]^s,
    F(x)^p<=c_p^-1 M_(p,H).                          (T)

Write I_p=sum_(A_h)M_(p,0), sum the actual increments over all A_h at
each depth r to obtain U_(p,r), and only then set
P_p=sum_r max(0,U_(p,r)). Finite telescoping and (T) give

    sum F^p<=c_p^-1(I_p+P_p).

The first-word mass is exact:

    S'_h=sum_first (3^k/2^h)^s
         =[2q/(1+q)]W_0 lambda_p^h.

Since H>=h, lambda_p<1, t<=k+1 and A>=h+1,
M_(p,0)<=a_p(q/v)lambda_p^h (3^k/2^h)^s.
Restricting a positive sum to A_h gives

    I_p<=a_p b_p W_0 lambda_p^(2h).

The sufficient hypothesis

    OH_p(h): P_p<=(1/2)W_0 lambda_p^(2h)             [OPEN]

therefore implies MG_p, because
c_p^-1(a_p b_p+1/2)<13/5. This new allowance and exponent differ from
the original OH. No implication between the two hypotheses is asserted.
At complete height 20 the exact finite test has P_p divided by its
allowance below 0.002971. Positive increments occur at depths
1,5,13,14,16,29, so this does not establish a nonpositive-drift rule.


**Verification record.** Complete author conditional argument with exact
rational constant checks and finite native tests; no independent review.
The native signed hypothesis and moment bound are not proved here.
