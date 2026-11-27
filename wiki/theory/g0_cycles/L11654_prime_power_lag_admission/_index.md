---
name: theory/g0_cycles/L11654_prime_power_lag_admission
desc: "A full source residue and a guarded resonance condition decide each lag prime power."
tags: []
sources: []
id: L11654
statement: |
  Let a positive odd integer cycle satisfying 3X_j+d=2^e_j X_(j+1) at positive odd forcing d have word w=(e_j), counts K,A, D=2^A-3^K, extended prefixes S, and an L11649 two-level lag t with levels b,b+g and modulus N. For p^k exactly dividing N, if p does not divide D the target is p-integral automatically. If p divides D, set rho=3^(-t)2^b modulo p^k, delta_j=3^(-j-1)2^S_j and y_j=3^(-j)2^S_j X_j. Then Phi_j=y_j-rho y_(j-t) is constant, and p-integrality is exactly Phi_0=0. It follows automatically if rho=1 modulo p^k, p^k divides D and p does not divide K/gcd(t,K). If rho is not 1 modulo p, it is equivalent to X_0=-rho*d*sum_(j=-t)^(-1)delta_j/(1-rho) modulo p^k.
status: proved
tier: 0
depends_on: [L11649]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:58:56Z
---

# theory/g0_cycles/L11654_prime_power_lag_admission

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11654_prime_power_lag_admission/_proof|_proof]]: Exact argument and scope of L11654.

***

**Statement.** Let a positive odd integer cycle satisfying 3X_j+d=2^e_j X_(j+1) at positive odd forcing d have word w=(e_j), counts K,A, D=2^A-3^K, extended prefixes S, and an L11649 two-level lag t with levels b,b+g and modulus N. For p^k exactly dividing N, if p does not divide D the target is p-integral automatically. If p divides D, set rho=3^(-t)2^b modulo p^k, delta_j=3^(-j-1)2^S_j and y_j=3^(-j)2^S_j X_j. Then Phi_j=y_j-rho y_(j-t) is constant, and p-integrality is exactly Phi_0=0. It follows automatically if rho=1 modulo p^k, p^k divides D and p does not divide K/gcd(t,K). If rho is not 1 modulo p, it is equivalent to X_0=-rho*d*sum_(j=-t)^(-1)delta_j/(1-rho) modulo p^k.

**Standing.** Author-recorded proof, tier 0. The
[[theory/g0_cycles/L11654_prime_power_lag_admission/_proof|exact argument]] retains its hypotheses. No independent
verification or Lean warrant is claimed.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|replay contract]] states which exact inputs are replayed and which
claims have general written arguments.

The proof uses the [[theory/g0_cycles/L11649_two_clock_lag_interpolation/_index|literal lag interpolation and its full admission criterion]].

The proof uses the [[theory/g0_cycles/L11649_two_clock_lag_interpolation/_index|literal lag interpolation and its full admission criterion]].

## Roadmap

The [[research/g0_cycles/nonaffine_words/resonance_block_descent/_index|whole-source sketch]] keeps ordinary admission, target
selection, closure, nontriviality and the original primitive rank separate.
This statement supplies no uniform ordinary source coverage.
