---
name: theory/g0_cycles/L11657_five_block_conductor_descent
desc: "An explicit five-block rewrite preserves the entire conductor in both directions and lowers the original maximum."
tags: []
sources: []
id: L11657
statement: |
  Let u be any positive exponent word of length h>=1 and total B, and let u[s] add s to its final exponent. Put a=3^h, b=2^B, c=C(u) and D=16b^5-a^5>0. The words S=u[0]^4 u[4] and T=u[0]^2 u[2] u[1]^2 have identical native conductor D/gcd(D,5c). At every positive odd forcing admitting either word, both literal cycles have primitive period 5h and min(S)<min(T)<=max(T)<max(S). Their aligned phase vectors satisfy 15Y=MX and 36X=NY with the explicit matrices in the proof. Thus this bidirectional transformation preserves the entire forcing and strictly lowers the original lexicographic rank (primitive period, maximum).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:58:56Z
---

# theory/g0_cycles/L11657_five_block_conductor_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11657_five_block_conductor_descent/_proof|_proof]]: Exact argument and scope of L11657.

***

**Statement.** Let u be any positive exponent word of length h>=1 and total B, and let u[s] add s to its final exponent. Put a=3^h, b=2^B, c=C(u) and D=16b^5-a^5>0. The words S=u[0]^4 u[4] and T=u[0]^2 u[2] u[1]^2 have identical native conductor D/gcd(D,5c). At every positive odd forcing admitting either word, both literal cycles have primitive period 5h and min(S)<min(T)<=max(T)<max(S). Their aligned phase vectors satisfy 15Y=MX and 36X=NY with the explicit matrices in the proof. Thus this bidirectional transformation preserves the entire forcing and strictly lowers the original lexicographic rank (primitive period, maximum).

**Standing.** Author-recorded proof, tier 0. The
[[theory/g0_cycles/L11657_five_block_conductor_descent/_proof|exact argument]] retains its hypotheses. No independent
verification or Lean warrant is claimed.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|replay contract]] states which exact inputs are replayed and which
claims have general written arguments.

## Roadmap

The [[research/g0_cycles/nonaffine_words/resonance_block_descent/_index|whole-source sketch]] keeps ordinary admission, target
selection, closure, nontriviality and the original primitive rank separate.
This statement supplies no uniform ordinary source coverage.
