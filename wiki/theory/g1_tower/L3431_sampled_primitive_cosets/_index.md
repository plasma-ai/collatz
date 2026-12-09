---
name: theory/g1_tower/L3431_sampled_primitive_cosets
desc: |
  Convex sampling at one original bank gives a sparse jet module whose
  primitive residue obstructions are exactly rational banks.
tags: []
sources: []
id: L3431
statement: |
  Let L_j in Z[X] have odd slope and let one rho in Z_2 satisfy
  v2(L_j(rho))=T_j, where T_j are nonnegative strictly increasing integers.
  Choose indices s_j with tau_j=T_(s_j) strictly convex, and put H_j=L_(s_j).
  For n>=3 let D_n be the span of product_i H_(i+pi(i)), using the n
  permutations reversing the first l indices and fixing the rest,
  1<=l<=n, together with the n-cycle. Set w_k=(n-k)tau_(n-k-1) for k<n,
  w_n=0, and V_n=w_0. Then D_n tensor Z_2 is the direct sum of
  2^w_k Z_2 (X-rho)^k. If S_n is the odd saturation of D_n and
  C_(n,r)=min{||Q||_2:Q in S_n,Q(r) nonzero mod 3}, then
  (V_n-log2 C_(n,r))/n tends to infinity exactly when rho is not a
  reduced rational a/b with b>0, gcd(b,6)=1, and a/b=r mod 3.
  Such a convex sample exists for every sequence T_j as above.
  Consequently primitive families from these original-bank D_n with no
  common positive-integer root and unbounded common value margin per n
  exist exactly when rho is not a positive integer.
  Any nonzero affine integer polynomial P with v2(P(rho))>=tau_(n-1)
  has P^n in S_n. Its odd lift to D_n yields primitive margin per n
  at least tau_(n-1)-log2(||P||_1), preserving residue escape.
status: proved
tier: 0
depends_on: [L3430]
created: 2026-10-26T13:45:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3431_sampled_primitive_cosets

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3431_sampled_primitive_cosets/_proof|_proof]]: Explicit jet witnesses and a small-character height dichotomy.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
uses the odd-saturation and elementary character lemmas of
[[theory/g1_tower/L3430_primitive_coset_rational_obstruction/_index|L3430]],
whose proofs are retained. No independent review, formal verification,
or external theorem is presumed. Finite computations are not premises.

**Certificate convention.** If Q in D_n has coefficient content c and
primitive part P, its value precision is at least V_n-v2(c), and its
value margin is V_n-v2(c)-log2(||P||_1). A family has no common
positive-integer root when at each positive integer at least one member
does not vanish. Every member uses the same original variable X. Odd
saturation is exactly the optimization allowed by primitive normalization,
even when sampling creates large odd indices.

**Application and limit.** Every reset tape has increasing T_j, including
tapes with shallow bursts. The construction samples its original affine
forms and never replaces its bank by a later bank. This resolves the
geometric sampling obligation for this replacement family. It does not
show that a positive integer cannot realize a prescribed tape:
[[theory/spine_potential/L527_g1_tower_kill/_index|that arithmetic exclusion remains the L527 obligation]].
This is an explicit supplier equivalence, not a solution or a strictly
weaker keystone.

The final affine-power assertion transports a short degree-one
certificate into the actual sparse product family. It supplies no
arithmetic gain that the affine certificate did not already have.

**Controls.** Sampling a constant-bank cycle at triangular indices makes
the clocks strictly convex and the witness lattice full rank. Its bank
one remains an exception, and every genuinely short polynomial vanishes
there. Thus neither sampling nor full rank removes the cyclic controls
for 3x+1, 3x-1, or 5x+1. Delta(s)=9(s-7)/4096 is unaffected.

**How to verify.** Check the marked-factor minimum and the normalized
witness matrix, then the finite height dichotomy. In particular check
the nonzero zeroth moment and the exclusion of even denominators before
taking an infinite subsequence.

## Roadmap

The stated sparse-jet sampling and rational-bank equivalence are closed at author standing (tier 0; no independent review or Lean formalization). Proving that no positive integer realizes an H1 reset tape toward [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] remains open.
