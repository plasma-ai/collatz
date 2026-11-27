---
name: theory/models_computation/L9540_close_pairs_in_gap_domains
desc: "Every nonempty no-AA gap word admits two positive survivors at initial distance two or three; global domain separation cannot supply the hard floor."
tags: []
sources: []
id: L9540
statement: |
  For every nonempty word w over A,B containing no AA, there are positive
  integers x and x+e both surviving the guarded gap maps, where e=2 if
  w starts with B and e=3 if it starts with A. All intermediate differences
  are in {2,3}, and the final difference is 2. Every critical mechanical
  factor at alpha=log2(3)-1 has no AA, so its global domain spacing is at
  most three, independently of its length.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9540_close_pairs_in_gap_domains

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9540_close_pairs_in_gap_domains/_proof|_proof]]: Author-recorded proof of L9540, including its hypotheses, exact scope and limitations.

[[theory/models_computation/L9540_close_pairs_in_gap_domains/evidence/_index|evidence/]]: Constructive close pairs for every no-AA word through length ten and the exact retained sources at characteristic lengths 12,41,53,306,665.

***

Author-recorded proof, tier 0; no independent examination or formal verification.

The [[theory/models_computation/L9540_close_pairs_in_gap_domains/_proof|proof]] gives the
complete argument and its scope. The [local executable evidence](evidence/_index.md) reruns its finite checks. Finite checks support their stated
finite clauses; they are not an independent proof review or an asymptotic
survivor-floor certificate.

## Roadmap

Any recursive hard-floor invariant must retain absolute source location or the source/image graph. A lower bound for arbitrary pairwise domain spacing is false.

The complete conditional consumer is the
[[research/record_depth_duality/characteristic_hard_factors/_index|characteristic hard-factor sketch]]. Its arithmetic floor,
arbitrary-path charge and matching FAST estimate remain separate obligations.
