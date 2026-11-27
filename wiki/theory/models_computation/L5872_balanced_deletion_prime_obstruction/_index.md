---
name: theory/models_computation/L5872_balanced_deletion_prime_obstruction
title: "L5872 \u2014 a prime obstruction to balanced rational cycle deletion"
desc: "An explicit period-1819 rational cycle defeats every balanced odd-deletion denominator transfer and every batch of a seven-deletion gadget."
tags: []
sources: []
id: L5872
statement: |
  For the shortcut 3x+1 map, put A=(110)^8 100, u=1101101000,
  W=A^67 u, D=2^1819-3^1144, B=B(W), and q=D/gcd(D,B), where
  B(v)=sum_j 3^(k-j)2^(p_j) for zero-based one positions p_j.
  The positive rational cycle of W has least period 1819 and minimum
  strictly between 18 and 19; 2^1819*3^1144<10^1144. Its reduced
  denominator q is coprime to 71 and to 4^675-3^675.
  No deletion of 469 odd letters of W has output denominator dividing q.
  For 1<=j<=67, no word consisting of 67-j copies of A and 1+2j copies
  of u, in any order, has output denominator dividing q.
  Moreover, no nonempty cyclic concatenation of A and u is a positive
  integer cycle. These assertions concern the stated rational words and
  language, not all operations defined only on integer cycles.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:17:11Z
---

# L5872 — a prime obstruction to balanced rational cycle deletion

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5872_balanced_deletion_prime_obstruction/_proof|_proof]]: An explicit period-1819 rational cycle defeats every balanced odd-deletion denominator transfer and every batch of a seven-deletion gadget.

***

The finite deletion A to u squared survives the first test. Its two-template extension fails because the source can cancel a prime that every nonempty compression batch reintroduces.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or formal verification is asserted. The
[[theory/models_computation/L5872_balanced_deletion_prime_obstruction/_proof|proof gives the complete argument and its scope]].

**Evidence.** The shared
[[research/models_computation/integer_geometry_transfers/cycle_compression/evidence/_index|exact checks reconstruct the witnesses and test the stated finite obligations]].
Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/integer_geometry_transfers/cycle_compression/evidence/main.py
~~~

## Roadmap

The stated result is complete at author standing. It supplies no universal
integer-cycle selector. The
[[research/models_computation/integer_geometry_transfers/cycle_compression/_index|compression sketch identifies the remaining selection obligation]].
