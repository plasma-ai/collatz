---
name: research/g0_cycles/c1_kernel_l375/doors/kernel_port
desc: |
  Door (dormant): the executed port path. The composed statement
  lives in the Lean corpus under the claim surface named by the
  claim's lean: field, within the standard axiom trio and with zero
  informal imports -- the floor-defined Christoffel words, the
  coprimality law at every rotation, the loophole cells, and the
  cycle word classification. The corpus audit is green; no independent
  fidelity audit is retained, so the claim is tier 0. This door records
  the path that was walked.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/c1_kernel_l375/doors/kernel_port

[[research/g0_cycles/c1_kernel_l375/doors/_index|..]]

***

**Status: dormant** -- the port landed: the declaration named by the
claim's `lean:` field exists under
lean/Collatz/G0Cycles/L375_C1Kernel/ and passes the corpus audit,
and the claim stands at tier 0, since no independent fidelity audit is
retained. This door records the path that was walked.

**The approach.** Formalize the claim in the Lean corpus under the
declaration named by the claim's `lean:` field, kernel-checked within
the standard axiom trio (propext, Classical.choice, Quot.sound), with
no informal imports: the floor definition of mech(p, q) proved
equivalent to the Stern-Brocot tree form (the Borel-Laubie standard
factorization, in-kernel), rho and D with the bilinear laws, the
Wronskian rigidity induction, C1 at every rotation via the transport
identity, the accumulation identity for exact chains, the power
factorization, the elementary loophole classification, and the
composed word classification, with the three classical cycles as
kernel witnesses that the boundary is sharp.

**Why this is transcription, not research.** Every lemma in
[_proof.md](../../../../../theory/g0_cycles/L375_c1_kernel/_proof.md) is elementary: inductions over words and
over the Stern-Brocot tree, floor arithmetic with explicit remainder
bookkeeping, and mod-8 case analysis. The one historically thorny
step -- identifying the floor words with the tree words -- has a
complete proof here (_proof.md Lemmas 5-6) whose floor manipulations
are exactly the kind a kernel checks well. The statement is known to
admit such a formalization end to end within the trio; nothing in it
waits on new mathematics.

**Port shape to respect.** One statement of record per declaration
name: the claim surface should expose the composed classification
(the claim's `lean:` name), with the coprimality law and the loophole
cells as named lemmas beneath it rather than parallel claim surfaces.
The exact-chain relation used here is definitionally self-contained;
welding it to the corpus's shared map definitions (the `tools`-side
syracuse conventions and any Lean-side counterparts) is part of the
port, not of the mathematics. The corpus audit (axiom hygiene, no
sorry, no native_decide) is the gate; it supplies the kernel half of tier
2, and neither the audit's exit nor this page asserts a tier.
