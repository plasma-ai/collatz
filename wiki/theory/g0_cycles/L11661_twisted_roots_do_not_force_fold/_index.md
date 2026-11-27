---
name: theory/g0_cycles/L11661_twisted_roots_do_not_force_fold
desc: "Twisted source characters and divisible counts need not provide an admitted proportional fold."
tags: []
sources: []
id: L11661
statement: |
  Let a primitive positive odd integer cycle satisfying 3X_j+d=2^e_j X_(j+1) at positive odd forcing d have word w=(e_j), counts K,A, prefixes S_j=sum_(i<j)e_i and D=2^A-3^K. Let m>1 divide both K and A, and let p>K be a prime divisor of D whose entire power in D divides C(w). If sum_(j=r mod m) 2^S_j 3^(-j)=0 modulo p for every r modulo m, then some positive exponent word with counts (K/m,A/m) is admitted at the same forcing d.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:58:56Z
---

# theory/g0_cycles/L11661_twisted_roots_do_not_force_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11661_twisted_roots_do_not_force_fold/_proof|_proof]]: Exact argument and scope of L11661.

***

**Statement.** Let a primitive positive odd integer cycle satisfying 3X_j+d=2^e_j X_(j+1) at positive odd forcing d have word w=(e_j), counts K,A, prefixes S_j=sum_(i<j)e_i and D=2^A-3^K. Let m>1 divide both K and A, and let p>K be a prime divisor of D whose entire power in D divides C(w). If sum_(j=r mod m) 2^S_j 3^(-j)=0 modulo p for every r modulo m, then some positive exponent word with counts (K/m,A/m) is admitted at the same forcing d.

**Standing.** Refuted by an author-recorded counterexample, tier 0. The
[[theory/g0_cycles/L11661_twisted_roots_do_not_force_fold/_proof|exact argument]] retains its hypotheses. No independent
verification or Lean warrant is claimed.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|replay contract]] states which exact inputs are replayed and which
claims have general written arguments.

## Roadmap

The [[research/g0_cycles/nonaffine_words/resonance_block_descent/_index|whole-source sketch]] keeps ordinary admission, target
selection, closure, nontriviality and the original primitive rank separate.
This statement supplies no uniform ordinary source coverage.
