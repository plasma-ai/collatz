---
name: theory/g1_tower/pointwise_slack/L8870_equal_clock_approximants/_proof
desc: |
  A convergent positive tail and an exact ordinary-source equation control both errors at the actual reduced height.
tags: []
sources: []
created: 2026-10-28T19:44:41Z
updated: 2026-10-28T19:44:41Z
---

# theory/g1_tower/pointwise_slack/L8870_equal_clock_approximants/_proof

***

Let B_0=0. Positive affine expansion gives

```text
S_j=sum_(i<j) C_i 2^B_i/3^B_(i+1).
```

Each C_i<2^K_i, and r^K_i<=4/9. The geometric telescoping bound
sum_(i<j) r^B_(i+1)<=(4/5)(1-r^B_j) yields
0<S_j<(4/5)(1-r^B_j). Thus S_j increases to s<=4/5. The first
strict term leaves a positive fixed deficit in this bound, so s<4/5.
The same argument on each infinite suffix gives 0<R_j<4/5 and

```text
R_j=C_j/3^K_j+r^K_j R_(j+1)
   <=2^(-(a-.951)K_j)+(4/5)r^K_j -> 0.
```

Since theta_j=T_j/(3^B_j-2^B_j)=S_j/(1-r^B_j), subtracting s
proves the displayed error identity and 0<theta_j<4/5.

Positive equal-clock banks strictly increase. In the notation of
[[theory/g1_tower/pointwise_slack/L8868_joint_prefix_prices/_index|L8868's
source identity]], n_j is a positive ordinary integer, q'_j is
positive and odd, and

```text
H_j(M+theta_j)=2^B_j n_j,
|theta_j+M|_2=2^(-B_j-v2(n_j)).
```

As M+theta_j<A and n_j>=1, one gets H_j>=2^B_j/A.
Also 2^B_j 2^v2(n_j)<=2^B_j n_j<A H_j, proving the dyadic
lower bound. In particular the factor from v2(n_j) cannot be discarded.

Eventually R_j<=s/2, so the real error is at least (s/2)r^B_j.
Because 1-a<0 and 2^B_j<=A H_j,
r^B_j=(2^B_j)^(1-a)>=(A H_j)^(1-a). Multiplying by the
dyadic lower bound proves the claimed product inequality. Moreover
H_j tends to infinity, since B_j does. As a<2, these same
approximants cannot have a product bounded by a fixed multiple of
H_j^-2 along an unbounded subsequence.

**Controls and verification record.** Ordinary positivity enters
n_j>=1 and the lower height bound. A freely chosen rational or 2-adic
source need not give that integer. Positive tail bounds fail with a
signed-minus toll; changing three to five changes both a and the tail
parameters. This is not a general irrationality argument for s, and
has no independent verification tier. Finite rational-tail checks
verify the identities and conditional guard R_j<=S_t/2, not existence
of the infinite path assumed in the statement.
