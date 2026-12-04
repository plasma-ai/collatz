---
name: theory/models_computation/L9724_pumped_terminal_fibres
title: "L9724: Fixed-entry terminal fibres with arbitrarily long ordinary histories"
desc: "A fixed dyadic entry has smaller terminal targets after arbitrarily long finite source histories, while the entire P/Q future rejects these explicit rays."
tags: []
sources: []
id: L9724
statement: "Put P=12122,Q=1212122,A=PPQ,B=PQ,R=ABABA and x=(93312z+319)/13. For every k>=0 and every prescribed finite A/B past there are infinitely many positive ordinary finite source segments with z integral, z=10 mod13, an actual incoming Q, and target entry y=16z+27. The source begins with k copies of R followed by a fixed native prefix; its first P/Q failure is at odd step 75k+134, while the target first reaches 1 at step 75k+96. For suitable integer J the target even count is J+4 and the source even count at that matched step is 119k+152. Every target production is strictly below an actual source production. These are finite segments, not source cycles. For any ordinary source that remains in P/Q on the same target prefix, its decisive target exponent is at most 3 and the endpoint cannot be 1."
status: proved
tier: 0
depends_on: ["L9720"]
created: 2026-10-29T14:00:00Z
updated: 2026-12-04T04:12:38Z
---

# L9724: Fixed-entry terminal fibres with arbitrarily long ordinary histories

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9724_pumped_terminal_fibres/_proof|_proof]]: Literal native words, a modular exponent progression and an exact affine loop prove the finite-source family and its conditional future exclusion.

***

The [_proof.md](_proof.md) gives the exact construction, literal
words and all-parameter modular lift. The result has author standing,
tier 0; no independent or formal verification is asserted.

**Dependency role.**
[[theory/models_computation/L9720_finite_source_escape_bound/_index|L9720's native-prefix stability]]
turns the explicit finite forbidden prefix into the bound three for
sources that really remain in P/Q. The finite-source construction itself
uses explicit affine identities and integer endpoint recovery.

The source and target loop both have type (75,119), but the terminal
suffix has unbounded even-count debt. No closed ordinary source, closed
target coupling or ordinary countercycle is supplied.

## Roadmap

The finite-history counterexample and its restricted whole-future repair
are complete at author standing. The
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/terminal_fibres/_index|remaining closed-source problem]]
is terminal rejection at every reachable branch together with all-depth
height control, failed grouped profiles and the alphabet complement.
