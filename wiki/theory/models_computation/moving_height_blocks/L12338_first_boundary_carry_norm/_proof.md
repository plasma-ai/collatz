---
name: theory/models_computation/moving_height_blocks/L12338_first_boundary_carry_norm/_proof
desc: |
  Exact author argument with its native scope and remaining limitations.
tags: []
sources: []
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:15:00Z
---

# theory/models_computation/moving_height_blocks/L12338_first_boundary_carry_norm/_proof

***

Use the exact original core and moment constants from
[[theory/models_computation/moving_height_blocks/L12337_moment_high_reduction/_index|L12337]],
with q=3^(33/64),v=2^(33/64),lambda_p=(1+q)/(2v),
a_p=q/(2v-1),b_p=2q^2/[v(1+q)]. W_0=2^(h-1).
All A_h guards and raw clocks are those on the
[[research/moving_height_block_potential/source_carry_phase/source_norms|source-norm page]].

## Full original-source carry potential

At any full shortcut prefix keep

    2^A n=3^T x+C, R=C/3^T, Z=2^A/3^T,
    alpha=1/32, V(R,Z)=R^alpha+6000 Z^alpha.

The unchanged original satisfies n=(x+R)/Z. In particular its endpoint
ratio and carry remain jointly recoverable; no boundary resets x.
The exact transfers at a zero and a one bit are respectively

    (R,Z)->(R,2Z),       (R,Z)->(R+Z/3,2Z/3).       (V)

Under the weight (3^k/2^h)^s, the complete first-h-word population tilts
each unforced bit to theta=q/(1+q). This is exact, since every parity
word with initial bit 1 has exactly one original in the height interval.
Subadditivity of the alpha power gives

    E_theta V(next)
      <=R^alpha+[theta*3^(-alpha)+6000 r_alpha] Z^alpha
      <=V(R,Z),
    r_alpha=2^alpha[1-theta+theta*3^(-alpha)].        (B)

Rational outward root enclosures certify
r_alpha<0.9998955758618574 and
theta*3^(-alpha)+6000(r_alpha-1)<-0.01012625.
The forced first odd bit maps (0,1) to (1/3,2/3), whose V is below
6000. Iterating (B) over the exact tilted first-word population proves,
for every h>=1,

    sum_first (3^k/2^h)^s V(R_h,Z_h)<=6000 S'_h,
    sum_first (3^k/2^h)^s R_h^alpha<=6000 S'_h.      (CI)

This is an unbounded source/carry estimate with a proved initial norm.
Restricting positive terms to the original guards is permitted. Using
theta as a new branch law after x is fixed is not permitted.

## Paying the first boundary without resetting x

Let e=t-k in {0,1}. After the actual first block and the forced initial
odd bit of the second proper word, the full counts are t+1,A+1 and

    R_*=R_h+e*2^h/3^(k+1)+2^A/3^(t+1),
    Z_*=2^(A+1)/3^(t+1).

The two power guards in A_h imply

    R_*<R_h+(5/6)(1+epsilon)<R_h+1,
    Z_*<=(2/3)(1+epsilon)<1.

Consequently V(R_*,Z_*)<R_h^alpha+6001. Apply the pointwise first-word
bound on M_(p,0), then (CI), to obtain

    J_0=sum_(x in A_h) M_(p,0)(x)V(R_*,Z_*)
      <12001 a_p b_p W_0 lambda_p^(2h)
      <18002 W_0 lambda_p^(2h).                    (CN)

The last comparison follows from a_p b_p<3/2. Both first-word families
are included. The proof concerns the native initial carried norm at
every height; it makes no statement about later native increments.


**Verification record.** Complete author argument with exact rational
root checks of the Bellman coefficient, forced initial value and constants.
Native original/control replays test the affine interface. No finite test
is used to infer the uniform proof, and no independent tier is asserted.
