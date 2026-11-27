---
name: theory/spine_potential/L8967_fixed_source_residue_balance/_proof
desc: "Exact residue-balance and delayed-birth identities characterize the full fixed-source Green norm without proving contraction. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8967_fixed_source_residue_balance/_proof

***

Use positive shortcut T, lambda_t(m)=3^o_t(m)/2^t, s=1/4,
alpha=5/4, a(m)=2^v_3(m+1), v(m)=a(m)/(m+1)^alpha,
h(m)=floor(log_2 m), and B_K=[2^K,2^(K+1)) intersect positive integers.
Write phi_p=(2^(-p)+(3/2)^p)/2 and A=(3/2)^s. All extended identities
are nonnegative sums. The source-transfer notation is defined below.

The complete birth mass is finite by
[[theory/spine_potential/L8963_transported_seed_moment/_index|L8963]],
and the early segment is finite by
[[theory/spine_potential/L8964_transported_two_window_identity/_index|L8964]].

Let

    M_H = sum_m v(m) sum_(0<=t<H) lambda_t(m)^s,
    K_H(y) = sum_(m,t<H:T^t(m)=y) v(m) lambda_t(m)^s,
    C_k = M_k.

Every finite M_H is finite, since lambda_t^s<=A^t and v is summable.
For fixed k>=1 and H>=1, direct reindexing gives

    sum_y K_H(y) lambda_k(y)^s = M_(H+k)-C_k.              (RB)

Thus rho_(k,H)=(M_(H+k)-C_k)/M_H. If rho_(k,H)<=rho<1
for all sufficiently large H, iteration separately in each residue class
modulo k bounds M_H. Conversely, if M is finite, rho_(k,H) tends to
1-C_k/M<1 for EVERY fixed k>=1. Therefore the existence of a fixed k
with limsup rho_(k,H)<1 is equivalent to finite M, not a weaker supplier.

If M is infinite, monotonicity gives only

    rho_(k,H) >= 1-C_k/M_H, hence liminf_H rho_(k,H)>=1.

It does not prove convergence of rho to 1. The minus fixed point 1 has
rho=(3/2)^(ks)>1 at every horizon for its single-source Green measure.
Nor is rho<1 automatic at a finite truncation: a single positive source
27 at H=1,k=1 has rho=(3/2)^s>1. This refutes the claimed automatic
principle, not a specific inequality for the complete fixed v.

For the early/late split, put

    E = sum_m v(m) sum_(0<=t<h(m)) lambda_t(m)^s < infinity,
    L_H = sum_m v(m) sum_(h(m)<=t<H) lambda_t(m)^s,
    N_H^L(k) = sum_m v(m) sum_(h(m)<=t<H) lambda_(t+k)(m)^s.

The early-segment estimate of L8964 pays E. Its rho numerator is at most
A^k E, uniformly in H. No early equidistribution estimate is needed.
The slowly varying factor (m+1)^(-alpha) does not justify exact uniform cohort weights.
One can absorb the ENTIRE early part into a finite additive term.

There is a cleaner exact late identity. Define

    D_k(H) = sum_m v(m)
             sum_(h(m)<=t<min(h(m)+k,H+k)) lambda_t(m)^s,

with an empty inner sum if h(m)>=H+k. Then

    L_(H+k) = D_k(H) + N_H^L(k).                         (RBL)

For each original source this is the difference between the intervals
[h,H+k) and [h+k,H+k); it remains correct when h>=H. The source-dependent
birth delays must be kept. D_k(H) increases to the finite positive value

    D_k = sum_m v(m) sum_(h(m)<=t<h(m)+k) lambda_t(m)^s.

For example lambda_(h+j)^s<=A^j lambda_h^s, and the original band tail
already sums sum_m v(m)lambda_h^s. Thus N_H^L<=rho L_H+C,
with fixed rho<1 and C<infinity, implies finite L by (RBL). Conversely
finite L makes such an additive inequality immediate; indeed the normalized
ratio tends to 1-D_k/L<1. The RB-L proposal is therefore still exactly
as hard as finite M. Its value is an alternative test functional, not a
proved contraction.
