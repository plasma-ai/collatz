---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/backward_cones/finite_content
desc: "Full-vector modular Bezout witnesses give six-free content one at five critical start-one orders."
tags: []
sources: []
created: 2026-10-29T12:19:17Z
updated: 2026-10-29T12:19:17Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/backward_cones/finite_content

***

The complete critical polynomial is

    D_N(X)=det(lambda^binom(1+i+j,2)(27X+alpha_(1+i+j))),
    lambda=3^32/2^40,
    alpha_k=(c_(t_k)+2^(t_k))/3^(16k^2+37k),
    t_k=20k^2+57k+4.

Its prefix is 1110 followed by the first 2k blocks
1^(7+5i+epsilon_i)0(11010)^(5+i), where epsilon_i is popcount parity.
Every carry is complete, including 1110. Clear denominators and remove
all coefficient content, retaining the binary and ternary faces separately.

[[theory/g1_tower/L3987_gaussian_derivative_divisors/_index|L3987 supplies the Newton divisor and the leading coefficient's six-free part]].
Every prime of the six-free content C6 divides

    F_N=product_(j=1)^(N-1) delta_j^(N-j),
    delta_j=3^(32j)-2^(40j).

Gaussian row and column factors are units modulo each delta_j. The whole
coefficient polynomial can therefore be tested using

    R_j(X)=det(lambda^(ik)(27X+alpha_(1+i+k))) mod delta_j.

For N=4,6,10,18,34, exact complete-head evaluations at a subset of
X=0,1,2,3 give integers u,w_x with

    u delta_j+sum_x w_x (R_j(x) mod delta_j)=1

for every j<N. Equivalently, W_k=sum_x w_x x^k modulo delta_j is a
dual row on all N+1 coefficients with sum_k W_k [X^k]R_j=1 modulo
delta_j. No prime of delta_j can divide every coefficient. Since this
eliminates every possible content prime, C6=1, with no prime cutoff or
unexamined prime powers. This is a finite result at exactly these five
orders. It does not prove cofinal content one. Constant evaluation alone
suffices at N=4 and 34; some other orders need another evaluation.

At N=34, det W_(0,32)=-7962 has ternary valuation one, below ten.
It is not a ternary-unit order. W_(1,34) is odd.
[[theory/g1_tower/L3981_two_prime_complete_price/_index|The qualified critical faces]]
give H=1125706 and k3=-44032. With
S=sum_(i=0)^33 binom(1+2i,2)=25619, V_N<N/100 and log2(3)>19/12,
the leading coefficient and C6=1 imply

    H-log2||P||_1
      < H-(32S+3N-k3)(19/12)+N/100
      = -18165137/75 < -242201.

Thus this one critical polynomial loses after full primitive normalization.
No small-derivative or different-start exclusion is inferred.

The evidence reconstructs all heads, all 67 modular determinant witnesses,
the explicit Bezout coefficients and dual rows, and the qualified face.
Literal-letter and rational-determinant checks at N=4,6 test the row/column
unit stripping independently of the modular implementation. The argument
and computation are author-recorded, without independent standing.
