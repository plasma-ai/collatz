---
name: g2_divergence/c1/L133_boundary_consumption_transitions/evidence/verify
desc: |
  Second-route check for L133, preserved from the fresh-context
  adversarial verification round: a forward-built census (odd v
  mapped to its successor u = (3v+1)/2^m rather than enumerated
  backward), the kappa identity on every node, T1/T5/T6 recounts
  with independent key code including the old sterile convention,
  and a joint sigma_1 collision check. Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-07-24T01:45:00Z
---

# g2_divergence/c1/L133_boundary_consumption_transitions/evidence/verify

[[g2_divergence/c1/L133_boundary_consumption_transitions/evidence/_index|..]]

[[g2_divergence/c1/L133_boundary_consumption_transitions/evidence/verify/main.py|main.py]]:
rebuilds the census FORWARD -- each odd v <= x mapped to its unique
odd successor u = (3v+1)/2^m, where the page enumerates children
backward from u, with scales via bit_length rather than the page's
shift loop -- and cross-checks the kappa identity on every node.
Recounts T1 (36/36), T5 (10/1251), and the T6 pinned signature
(257/288) with its own key code, reproduces 247/288 under the OLD
sterile convention to settle the T6 delta as a pure signature
effect, and checks sigma_1 for zero collisions keyed jointly across
ranges; `--quick` shrinks the census ranges from x ~ 10^6 / 2x10^6
to x ~ 10^4.

***

**Provenance.** `main.py` was written by the fresh-context verifier of the C1
band during L133's adversarial verification round and is committed verbatim,
including its author's own quick gate (`--quick` shrinks the census ranges from
x ~ 10^6 / 2x10^6 to x ~ 10^4 and replaces the exact full-domain counts with
structural checks; every leg keeps its logical structure). It is fully
independent of the primary
[[g2_divergence/c1/L133_boundary_consumption_transitions/evidence/_index|evidence]]
harness: no imports from the claim's evidence code.

**What it closes.** Leg 1 builds the census forward -- each odd
v <= x is mapped to its unique odd successor u = (3v+1)/2^m --
where the page enumerates children backward from u, and computes
scales via bit_length rather than the page's shift loop. Leg 2
cross-checks the kappa identity on every node: T counted forward
must equal the (K, eps) formula. Leg 3 recounts the census with its
own key code: T1 (36/36), T5 (10/1251 with the 10 recorded
straggler groups), and the T6 pinned signature (257/288). Leg 4
settles provenance: T6 under the OLD sterile convention ((drop,
marker) per sterile child plus a sterile count, no class) must
reproduce 247/288, pinning the fresh-vs-old T6 delta as a pure
signature effect. Leg 5 checks sigma_1 for zero collisions keyed
jointly across ranges, with its own implementation of the affine
bits.

**Running it.** `python3 main.py` (~6 s; `--quick` ~0.1 s shrinks
the census ranges and swaps exact counts for structural checks;
exit 0 = green).
