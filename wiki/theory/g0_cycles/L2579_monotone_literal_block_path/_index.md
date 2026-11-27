---
name: theory/g0_cycles/L2579_monotone_literal_block_path
desc: "A finite actual-block path lowers every changed literal maximum; full-determinant ordinary admission remains conditional."
tags: []
sources: []
id: L2579
statement: |
  For every binary shortcut word of length A and weight K>=1, with A>K
  and 2^A>3^K, the recursive two-block algorithm in the proof terminates
  in W^g, where g=gcd(K,A) and W has coprime counts (K/g,A/g).
  Each transport simultaneously interchanges the disjoint UV boundaries
  when both UU and VV occur; an isolated block type is instead absorbed
  into UV. Absorption and rotation do not change the expanded cyclic word.
  Every transport gives a positive rational literal unit-forcing return
  with the same original counts and strictly smaller maximum. The endpoint
  conductor is 2^(A/g)-3^(K/g). At every stage the target carry has the exact
  form C_target=alpha C_source+beta, with alpha a 2,3-unit and beta dyadic.
  Conditional on an ordinary source, that target is ordinary exactly when
  the entire D=2^A-3^K divides the numerator of beta. For a primitive
  nontrivial positive ordinary unit source, any changed admitted stage
  is a nontrivial target of smaller original primitive-period/maximum rank.
  Existence of such an admitted stage is not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T14:14:46Z
updated: 2026-10-28T14:14:46Z
---

# theory/g0_cycles/L2579_monotone_literal_block_path

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2579_monotone_literal_block_path/_proof|_proof]]: Two affine supersolutions, Euclidean block absorption and exact full-determinant admission.

***

**Standing.** Author-recorded, tier 0. The construction and conditional
admission law are proved here; ordinary interior admission remains open.

The [proof](_proof.md) gives the local affine comparison, finite recursion,
endpoint certificate and exact arithmetic interface. Its endpoint properties
are consistent with the already held
[[theory/g0_cycles/L2549_balanced_word_minimax/_index|balanced minimax theorem]]
and [[theory/g0_cycles/L2551_balanced_word_conductor/_index|balanced conductor formula]].
Those endpoint results are context; the proof derives its needed facts directly.
The additional construction is a monotone sequence of actual block operations
with an admission test at every stage.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/block_admission|admission experiments and auxiliary return]]
record the ordinary-source gap and exact native controls. The
[[research/g0_cycles/higher_support_literal_descent/source_transport/_index|whole-target sketch]] retains that gap.

**Verification.** From the repository root run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/evidence/main.py`.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/evidence/_index|evidence index]] states all finite bounds;
the computation supplies no universal source-admission theorem.

## Roadmap

The stated conditional theorem has no open clause. The least-source argument
still needs a changed admitted intermediate stage, or a different correlated
circuit that preserves its literal closure and rank guarantees.
