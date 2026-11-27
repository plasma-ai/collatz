---
name: theory/models_computation/L5115_valuation_corrected_flow_obstruction
title: "L5115: valuation corrections fail across burst resets"
desc: "Actual expanding returns exclude finite polynomial valuation profiles and defeat the entire specified family of two-burst centers."
tags: []
sources: []
id: L5115
statement: >-
  For the positive burst quotient Q(j,v)=pi(oddpart(3^j v-1)),
  with pi(n)=(k+s,v) from n+1=2^k 3^s v, remove (1,1) to
  obtain X. Suppose w:X->(0,infinity) satisfies w(y)<=C*w(Qy)
  on every surviving Q edge for some finite C>0. Fix p>0.
  (a) For any finite collection of
  nonzero polynomials P_i in Z[v] and any function F from their
  finite binary and ternary valuation tuples to (0,infinity),
  w(2,v)=v^(-p)(F((v_2(P_i(v)),v_3(P_i(v)))_i)+o(1)) cannot
  hold as positive units v tend to infinity, omitting the finitely
  many polynomial zeros. (b) Put P_h(v)=(3^(h+2)-2^(h+4))v
  +3^h+2^(h+1), h>=3, and V(v)=(v_2(P_h(v)),v_3(P_h(v)))_{h>=3}.
  No function F from the attained infinite tuples V(v) to
  (0,infinity) can satisfy w(2,v)=v^(-p)(F(V(v))+o(1)) on
  all positive units. Each o(1) is required along all such units.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T09:44:12Z
updated: 2026-10-26T10:00:14Z
---

# L5115: valuation corrections fail across burst resets

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5115_valuation_corrected_flow_obstruction/_proof|_proof]]: Two-burst centers defeat every finite polynomial list; a four-burst center fixes the entire specified infinite pair-center record.

***

The [proof](_proof.md) constructs positive integer return paths whose
real unit coordinate grows while the specified valuation data remain
exactly unchanged. The correction F may be arbitrary and need not be
continuous or bounded. Its strict positivity on the relevant tuples is
essential. No claim is made about profiles that vanish on those tuples,
depend on real height in another way, or retain more arithmetic data.
The conclusion allows any fixed finite loss C per edge; positive
forward monotonicity is the special case C=1. In particular such a
weight cannot satisfy an incoming transport bound Lw<=Cw.

Part (a) tests a repair outside the purely binary hypothesis of
[[theory/models_computation/L5113_no_continuous_binary_burst_flow/_index|L5113]]:
it allows simultaneous binary and ternary valuations of any finite
polynomial list. Part (b) also tests the repair that records every
two-burst center in the specified infinite family.

The result is author-recorded, tier 0. It refutes these suppliers of a
forward-monotone occupation bound, not the
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/_index|global sourced-flow construction]]
or the Collatz conjecture. The successful
[[theory/models_computation/L5114_transient_burst_block_occupation/_index|transient-block estimate]]
does not pay for these intervening reset edges.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/evidence/main.py

The
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/evidence/_index|shared evidence]]
checks positive CRT realizations, the exact valuation tuples, the
four-burst composition and its uniform tail-dominance identities, and
native control cycles. Infinite conclusions rest on the proof.

## Roadmap

Both obstructions are proved at author standing. A replacement must
retain information beyond the stated valuation profiles, or abandon
their positive power-tail asymptotic form.
