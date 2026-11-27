---
name: theory/g0_cycles/L2556_native_conductor_projection
desc: "Native conductor projection enforces full arithmetic admission before literal decoding, without asserting a return."
tags: []
sources: []
id: L2556
statement: |
  Let m>=3 be odd, b a nonzero odd integer and q a positive odd integer.
  For positive integers k,a with a>=k, set D=2^a-m^k,
  Q=gcd(q,abs(D)), L=abs(b)*Q, and h=L/gcd(L,abs(D)). For every odd
  multiple s of h, y=s/Q and C=D*s/(b*Q) have C an odd integer.
  Start the normalized rational mx+1 odd map at C/D. If its first
  k odd steps have positive exponents summing to a and return to C/D,
  the resulting word v satisfies N_v=C. Its native mx+b literal cycle
  starts at y, has every prescribed fine edge and seam, and has
  common reduced denominator dividing Q and hence q. For q=1 it is
  ordinary. For any positive integer d with (K,A)=d(k,a), its
  repeated word v^d has those full
  counts; ordinarity implies 2^A-m^K divides b*N_(v^d).
  No decoder nonemptiness, positivity or rank decrease is asserted
  without the corresponding additional conditions.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:13:25Z
updated: 2026-10-28T01:13:25Z
---

# theory/g0_cycles/L2556_native_conductor_projection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2556_native_conductor_projection/_proof|_proof]]: Odd lattice divisibility supplies the native numerator, while the exact decoder supplies all return equations.

***

**Standing.** Author-recorded conditional proof, tier 0, in
[_proof.md](_proof.md). The formula supplies an arithmetic candidate.
The exact return test is still required.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_traces/evidence/main.py`.
The finite replay uses source-derived centers only, checks full conductor
admission and literal returns, and rejects targets whose original rank rises.

## Roadmap

The arithmetic implication is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/source_traces/_index|harmonic source-center construction]]
closes the retained rational period-fifteen example at period five.
Ordinary decoder nonemptiness and rank descent remain open.
