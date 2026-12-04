---
name: theory/models_computation/pair_trace/L9192_centered_cofactor_balance/_proof
desc: "Complete argument and scope for L9192."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9192_centered_cofactor_balance/_proof

***

Use the actual fixed-source weights and nonzero centered numerators of
[[theory/models_computation/pair_trace/L9189_recharge_occupation_comparison/_index|L9189, which proves that the recharge is nonnegative]].
The branch center rho_a obeys

    x_(i+1)-rho_(a_i)=(3/2^a_i)*(x_i-rho_(a_i)).

Taking real logarithms of absolute values and subtracting successive
F_i gives exactly

    R_i=log2(3)+E_i-E_(i+1)+delta_i.

Every center is in [-1,1]. A nonabsorbing endpoint x>=3 consequently has

    |delta_i|<=log2((x+1)/(x-1))<=3/(x*ln2).

Also E_i=log2(|M_i|/2^F_i)-log2|3-2^a_i|. The first term is
nonnegative and log2|3-2^a_i|<=a_i<=log2(4x_i). The upper bound
E_i<=log2(x_i+1) follows from its definition. Hence
|E_i|<=log2(4x_i).

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the number of distinct ordinary states at most 2^k by 4*2^(39k/40)]].
The shell [2^j,2^(j+1)) therefore contributes at most 8(j+3)s^j to
sum log2(4x)/x. Summing gives C_log. Its reciprocal conclusion gives K.
The odd states used here are a subset of the same nonrepeating ordinary
segment; no repeat-cycle application is made.

Positive carry gives w_i<=y^(-2) and

    w_i-w_(i+1)<=2*w_i/(3x_i).

Multiply the recharge identity by w_(i+1), and use summation by parts:

    B_y(N)=log2(3)*sum_(i<N)w_(i+1)-w_N E_N+D_y(N),
    D_y(N)=w_0E_0-sum_(i<N)(w_i-w_(i+1))*E_i
                    +sum_(i<N)w_(i+1)*delta_i.

The three absolute bounds are respectively y^(-2)log2(4y),
(2/3)y^(-2)C_log and 3y^(-2)K/ln2, proving the statement.

On a hypothetical divergent three-map source, L6000 makes w_i tend to a
positive limit. The displayed creation term then grows linearly. A
uniform bank bound would require a new lower estimate for the terminal
cofactor term or another source-coupled cancellation. Subtracting
N*log2(3) from E_N removes the creation algebraically without providing
the lower bound a coercive potential needs. No such payment is proved.

The integer count and original positive-source weights are essential.
The minus cycle is excluded by the nonrepeat hypothesis and lacks positive
carry domination. No five-map analogue of L6000 is assumed. The growing
affine ray still refutes any inference based only on strict loss.
