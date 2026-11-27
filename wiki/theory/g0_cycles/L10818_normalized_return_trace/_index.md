---
name: theory/g0_cycles/L10818_normalized_return_trace
desc: "The first difference of the finite source-clock trace counts all admitted same-count words and loses the reference-word phases."
tags: []
sources: []
id: L10818
statement: |
  Let c be a positive odd integer and e a positive word of length K,
  total A and D=2^A-3^K>0. Let x be its positive rational cyclic
  3x+c solution. For H>=0 form the finite phase graph on integer U with
  x_i<=U<=2^H x_i and v2(U)<=H, using the actual successor
  (3U+c2^v2(U))/2^e_i when integral and retained. Let Tr_e,c(H) count
  one-lap closed paths rooted at phase zero. For each positive word f
  with K,A put d_i=B_f(i)-B_e(i), osc_e(f)=max d-min d, and
  rho(f)=sum_i3^(K-1-i)2^B_f(i). Then
  Tr_e,c(H)=sum_(f:D|c*rho(f)) max(0,H-osc_e(f)+1).
  With b=A-K, Tr_e,c(b)-Tr_e,c(b-1) is the number of indexed admitted
  positive words f with K,A, independently of e. The same identities
  hold after restricting both sides to binary target words.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:54:00Z
updated: 2026-10-29T04:09:58Z
---

# theory/g0_cycles/L10818_normalized_return_trace

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10818_normalized_return_trace/_proof|_proof]]: The first difference of the finite source-clock trace counts all admitted same-count words and loses the reference-word phases.

***

**Standing.** Author-recorded proof, tier 0.
No independent review or formal verification is asserted.

**Scope.** Reference phases may be rational. Targets counted by the trace are actual positive odd integer native cycles. The theorem supplies a count identity, not a new admitted target.

The [_proof.md](_proof.md) gives the complete argument.
The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/_index|integer-return sketch]] explains its role in
cycle exclusion and preserves the unresolved ordinary-source supplier.

**How to verify.** From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/main.py
```

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/_index|exact replay]] states its finite coverage,
retained inputs and limitations. The general deductions are in the written
argument, not inferred from a passing sample.

## Roadmap

The stated theorem is complete at author standing.
The ordinary strict-return supplier remains open; this result supplies
neither a nontrivial ordinary cycle nor its exclusion.
