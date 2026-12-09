---
name: theory/g2_divergence/L4316_two_failure_fork_precision
title: Two original-source failures of a canonical balanced fork
desc: |
  Before internal separation all nonzero rows have one primitive direction; the next row has exactly one less bit of precision and an explicit original-prefix correction.
tags: []
sources: []
id: L4316
statement: |
  For a canonical bank and the notation of L4315, set L=M+s and
  U=2^M(H_(a+d)-H_(b+d)), V=2^M(H_(b+d+1)-H_(c+d+1)).
  Then F_0=alpha U-beta V=3^d lambda(1,-z_0), F_1=3alpha U-beta V.
  For 1<=j<=r, let b_j be the branch bit at b+d+j and
  o_j the number of ones at b+d through b+d+j-1.
  Then F_j=3^(o_j-1)F_1 if b_j=0, and F_j=3^o_j F_0 otherwise.
  Put t=a+d+r, epsilon=bit_t-bit_(b+d+r), q=bit_(b+d+r+1),
  o=sum_(i=0)^r bit_(b+d+i), and W_t=2^(M+r)(2P_t,2R_t-1).
  The same original coefficient vector satisfies
  F_(r+1)=3^(o-1)F_1+epsilon alpha W_t for q=0,
  and F_(r+1)=3^o F_0+epsilon alpha W_t for q=1.
  This second row is nonzero, its primitive precision is L-1,
  and v2(det(F_1,F_(r+1)))=L-1. The two-adic closure of their
  integer span is {(A,B):Az_0+B in 2^(L-1)Z_2}.
  Primitive normalizations of unrestricted integer combinations of
  the two independent rows include every primitive integer direction.
  No useful primitive-height bound follows from these assertions.
status: proved
tier: 0
lean: Collatz.L4316.claim
depends_on: [L4314, L4315]
created: 2026-10-26T22:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Two original-source failures of a canonical balanced fork

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4316_two_failure_fork_precision/_proof|_proof]]: Neighboring words give a plateau; the first unequal branch adds a scaled pullback of 2z-1, proving exact precision and independence.

***

**Standing.** Author-recorded proof, tier 0; see [the proof](_proof.md).
The hypotheses and genuineness are those of
[[theory/g2_divergence/L4315_cofinal_genuine_pd_forks/_index|L4315]].
The finite identities also hold for any actual bank meeting its stated
contacts, without an infinite divergence assumption.
The declaration named in the `lean:` field, `Collatz.L4316.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded. The Lean
statement quantifies over every canonical bank, with no divergence
assumption, and its proof uses L4315.

The [balanced-fork analysis](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/_index.md)
retains examples where the second row, and bounded mixtures of both
raw rows, improve the normalized ratio. The [evidence](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/evidence/_index.md)
keeps the original weights before content removal.

## Roadmap

The stated two-failure fork precision drop and original-prefix correction are closed at author standing (tier 0), with `Collatz.L4316.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Obtain cofinal normalized height-ratio improvement from bounded mixtures of raw rows in the linked balanced-forks analysis.
