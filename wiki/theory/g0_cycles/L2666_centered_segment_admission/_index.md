---
name: theory/g0_cycles/L2666_centered_segment_admission
desc: "Centered segment substitutions transfer integer admission with exact center denominators; scalar transport alone does not preserve source support."
tags: []
sources: []
id: L2666
statement: |
  Let m>1 and b be odd integers, and let e=P_1...P_r be the word of
  one odd integer mx+b cycle, with positive letters, K=len(e), A=sum(e)
  and D=2^A-m^K nonzero. Write E=abs(D)/gcd(abs(D),abs(b)). For a word P
  of length l and sum s, with S_i the sum of its letters before i,
  define rho_m(P)=sum_i m^(l-1-i)*2^S_i and
  sigma_c(P)=rho_m(P)-c*(2^s-m^l). Suppose Q_j has the same length and
  sum as P_j and sigma_c(Q_j)=(p/q)*sigma_c(P_j) for all j, with p/q
  reduced and q>0. The rational target v=Q_1...Q_r satisfies
  y-c*b=(p/q)*(x-c*b) at every corresponding boundary. If c is an
  integer, target integrality is equivalent to q dividing x-c*b at one
  boundary, and gcd(q,E)=1 is sufficient. If c=a/t is reduced with t>0,
  integrality is equivalent to qt dividing pt*x+(q-p)*a*b at one
  boundary, and gcd(qt,E)=1 is sufficient. Once integral, every target
  state is odd. If b>0 and D>0 the target is positive. At fixed length
  and sum, rho_m determines the positive word uniquely.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:29:46Z
---

# theory/g0_cycles/L2666_centered_segment_admission

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2666_centered_segment_admission/_proof|_proof]]: Centered segment substitutions transfer integer admission with exact center denominators; scalar transport alone does not preserve source support.

***

**Standing.** Author-recorded proof, tier 0. No independent
verification or Lean warrant is claimed. The argument is in
[_proof.md](_proof.md).

This is a scalar admission theorem for one actual integer source. It does not assert that a useful replacement exists, or that it lies in every source mode.

The [[research/g0_cycles/trace_integrality/segment_filters/_index|source-conditioned filter sketch]] states the remaining
ordinary-source supplier and distinguishes changed-forcing controls from
ordinary integer cycles. The [[research/g0_cycles/trace_integrality/segment_filters/evidence/_index|evidence contract]]
states the exact finite domains. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/segment_filters/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The general ordinary
supplier and source-shape coverage remain open in the linked research.
