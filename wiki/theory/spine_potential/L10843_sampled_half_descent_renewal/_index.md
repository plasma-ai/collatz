---
name: theory/spine_potential/L10843_sampled_half_descent_renewal
desc: "Geometric sampled resets pay the complete incoming source mass and the first three head terms."
tags: []
sources: []
id: L10843
statement: |
  Use the positive shortcut T, lambda_t(m)=3^o_t(m)/2^t,
  sigma=7/20, w(m)=2^((7/5)v3(m+1))/(m+1)^(7/4),
  ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x), and sample times tau_g.
  Let gamma(z)=min{g>=1:R^g(z)<=z/2}, allowing infinity,
  A(z)=sum_(g<gamma(z))lambda_tau_g(z)^sigma, and L(z)=R^gamma(z)(z)
  when gamma is finite. Along the finite chain z_0=m,z_(i+1)=L(z_i),
  let Pi_i(m) be the cumulative ordinary lambda from m to z_i and put
  b_K(z)=sum_(m in B_K,z_i(m)=z)w(m)Pi_i(m)^sigma, b=sum_K b_K,
  where B_K=[2^K,2^(K+1)) intersect positive integers and V_K=sum_(B_K)w.
  Then D=sum_m w(m)sum_g lambda_tau_g(m)^sigma=sum_z b(z)A(z)
  as nonnegative extended sums, with every terminal head retained.
  Moreover b_K(B_H)=0 for H>K, b_K(B_K)=V_K,
  b_K(B_H)<=2^(sigma(H+1-K))V_K for H<K, and b(B_H)=O(2^(-3H/4)).
  Thus sum_z b(z)(z+1)^kappa is finite for every kappa<3/4,
  and sum_z b(z)sum_(0<=g<min(3,gamma(z)))lambda_tau_g(z)^sigma is finite.
status: proved
tier: 0
lean: Collatz.L10843.claim
depends_on: [L10835, L10836]
created: 2026-10-28T22:37:23Z
updated: 2026-11-23T20:33:20Z
---

# theory/spine_potential/L10843_sampled_half_descent_renewal

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10843_sampled_half_descent_renewal/_proof|_proof]]: Exact geometric resets pay their incoming source measure without assuming that any terminal head ends.

***

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L10843.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); its Lean proof uses the
diagonal definitions of L10835 and the source-band bound of L10836. No `Fidelity.lean` pins
and no independent whole-statement fidelity audit of that declaration are retained, and no
independent examination is claimed, so the tier stays as recorded.

**Dependency roles.** [[theory/spine_potential/L10835_complete_diagonal_green_consumer/_index|L10835 supplies the diagonal definitions and consumer]]; [[theory/spine_potential/L10836_diagonal_source_charge_identities/_index|L10836 supplies the original source-band bound]].

The [complete argument](_proof.md) records the scope and witnesses.

**Significance.** The [[research/spine_potential/late_source_green/sampled_heads/_index|sampled-head construction]] explains
the conditional route to L529 and the exact original-source correlation gap.

**How to verify.** Read the mathematical argument and the
[[research/spine_potential/late_source_green/sampled_heads/evidence/_index|evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/sampled_heads/evidence/main.py
```

Finite checks and floating diagnostics confer no independent tier or uniform estimate.

## Roadmap

The stated result is closed at author scope. The linked research sketch retains the complete late-head gap.
