---
name: theory/spine_potential/L8933_exact_size_renewal_kernel
desc: "Exact renewal partition, guarded odd-jump kernel, even conjugation, and positive carry bound."
tags: []
sources: []
id: L8933
statement: |
  For the shortcut map T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x on the positive integers, let o_t(x) be the number of odd inputs among the first t steps from x and lambda_t(x)=3^o_t(x)/2^t. Put s=1/4, alpha=5/4, a(x)=2^v_3(x+1), v(x)=a(x)/(x+1)^alpha, tau(x)=max(1,floor(log_2 x)), R(x)=T^tau(x)(x) and Lambda(x)=lambda_tau(x)(x)^s. For m>=1 put x_n=R^n(m), T_0=0, T_(n+1)=T_n+tau(x_n) and L_n(m)=lambda_(T_n)(m)^s. For h>=0 put (Ph)(y)=sum_(x:R(x)=y)Lambda(x)h(x), and let D be the restriction of P to the exterior E={3,4,...}. (i) The ordinary-time Green sum has the exact truncated renewal partition: for every m>=1 and J>=0, sum_(t=0)^J lambda_t(m)^s=sum_(n:T_n<=J)L_n(m)sum_(0<=j<min(tau(x_n),J-T_n+1))lambda_j(x_n)^s, and the infinite identity holds as an equality of extended nonnegative sums. (ii) For every n>=0 and h>=0, P^n h(y)=sum_(m:R^n(m)=y)h(m)L_n(m) as extended nonnegative sums. (iii) Let y>=3 and o=floor(log_3 y). For positive integers e_1,...,e_o set u_0=y, u_i=(2^e_i u_(i-1)-1)/3, E_i=e_1+...+e_i, k=E_o and z=u_o, and call the choice admissible when every u_i is a positive integer, u_i is not divisible by 3 for i<o, z>=3 is odd and floor(log_2 z)=k. The R-preimages of y are exactly the integers 2^j z with j>=0 and z from an admissible choice, and each arises from exactly one admissible choice and one j. For each admissible choice the R-step from z has exactly o odd inputs among its k=tau(z) steps, so Lambda(z)=3^(so)2^(-sk); moreover z/2^k=[y-sum_(i=1)^o 3^(i-1)2^(-E_i)]/3^o, and R(2^j z)=y and Lambda(2^j z)=2^(-sj)Lambda(z) for every j>=0. (iv) For y in E, (Dh)(y)=sum_admissible 3^(so)2^(-sk)sum_(j>=0)2^(-sj)h(2^j z); if h(x)=(x+1)^(-5/4)g(x), each tower term is 2^(-sj)h(2^j z)=(z+1)^(-5/4)2^(-3j/2)[2^j(z+1)/(2^j z+1)]^(5/4)g(2^j z). (v) For x>=2, the renewal coefficient satisfies lambda_tau(x)(x)>=(6/7)R(x)/x.
status: proved
tier: 0
lean: Collatz.L8933.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/spine_potential/L8933_exact_size_renewal_kernel

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8933_exact_size_renewal_kernel/_proof|_proof]]: Proof of L8933: Exact renewal partition, guarded odd-jump kernel, even conjugation, and positive carry bound.

***

For the shortcut map T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x on the positive integers, let o_t(x) be the number of odd inputs among the first t steps from x and lambda_t(x)=3^o_t(x)/2^t. Put s=1/4, alpha=5/4, a(x)=2^v_3(x+1), v(x)=a(x)/(x+1)^alpha, tau(x)=max(1,floor(log_2 x)), R(x)=T^tau(x)(x) and Lambda(x)=lambda_tau(x)(x)^s. For m>=1 put x_n=R^n(m), T_0=0, T_(n+1)=T_n+tau(x_n) and L_n(m)=lambda_(T_n)(m)^s. For h>=0 put (Ph)(y)=sum_(x:R(x)=y)Lambda(x)h(x), and let D be the restriction of P to the exterior E={3,4,...}. (i) The ordinary-time Green sum has the exact truncated renewal partition: for every m>=1 and J>=0, sum_(t=0)^J lambda_t(m)^s=sum_(n:T_n<=J)L_n(m)sum_(0<=j<min(tau(x_n),J-T_n+1))lambda_j(x_n)^s, and the infinite identity holds as an equality of extended nonnegative sums. (ii) For every n>=0 and h>=0, P^n h(y)=sum_(m:R^n(m)=y)h(m)L_n(m) as extended nonnegative sums. (iii) Let y>=3 and o=floor(log_3 y). For positive integers e_1,...,e_o set u_0=y, u_i=(2^e_i u_(i-1)-1)/3, E_i=e_1+...+e_i, k=E_o and z=u_o, and call the choice admissible when every u_i is a positive integer, u_i is not divisible by 3 for i<o, z>=3 is odd and floor(log_2 z)=k. The R-preimages of y are exactly the integers 2^j z with j>=0 and z from an admissible choice, and each arises from exactly one admissible choice and one j. For each admissible choice the R-step from z has exactly o odd inputs among its k=tau(z) steps, so Lambda(z)=3^(so)2^(-sk); moreover z/2^k=[y-sum_(i=1)^o 3^(i-1)2^(-E_i)]/3^o, and R(2^j z)=y and Lambda(2^j z)=2^(-sj)Lambda(z) for every j>=0. (iv) For y in E, (Dh)(y)=sum_admissible 3^(so)2^(-sk)sum_(j>=0)2^(-sj)h(2^j z); if h(x)=(x+1)^(-5/4)g(x), each tower term is 2^(-sj)h(2^j z)=(z+1)^(-5/4)2^(-3j/2)[2^j(z+1)/(2^j z+1)]^(5/4)g(2^j z). (v) For x>=2, the renewal coefficient satisfies lambda_tau(x)(x)>=(6/7)R(x)/x.

The [complete argument](_proof.md) is author-recorded, tier 0. The
declaration named in the `lean:` field, `Collatz.L8933.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no other
independent verification record is retained, so the tier stays as recorded
(tier 0).

## Verification

Read the complete argument and the
[[research/spine_potential/late_source_green/evidence/_index|evidence contract, which distinguishes exact certificates from finite probes]].
From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/evidence/main.py
```

The finite tests support the specified calculations; the analytic argument
carries every universal quantifier.

## Roadmap

No mathematical obligation remains for the stated scoped result. Its role and
limits in the unresolved no-divergence argument are recorded in the
[[research/spine_potential/late_source_green/_index|source-paid Green sketch]].
