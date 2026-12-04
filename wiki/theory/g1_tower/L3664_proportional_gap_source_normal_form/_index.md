---
name: theory/g1_tower/L3664_proportional_gap_source_normal_form
desc: Explicit degree-three source relations give a unique degree-two normal form and refute nonzero-input
  escape.
tags: []
sources: []
id: L3664
statement: 'Under L3663''s definitions, let ell>=2 and m>=N+ell. Put

  E_-(v)=product_s(v-r^(-m)/zs), E_+(v)=product_s(v-r^(-(m+h+1))/zs).

  The full field source map U -> (A_U(1),B_(0,U)(1),B_(1,U)(1)) has

  rank three over Q(t). For 0<=j<=ell-3 its kernel has basis

  v^j*(E_-(v)-r^(N+j+3)*v*E_+(v)). Every U therefore has a unique

  representative of degree at most two with the same three source values.

  The reduction coefficients belong to Z[1/2,t], and for fixed ell,

  m=5h+2ell their denominator and coefficient log-heights are O_ell(h).

  For ell>=3 these relations give nonzero integral solutions of the

  rationality equations with identically zero output.'
status: proved
tier: 0
depends_on:
- L3663
created: 2026-10-27T12:29:05Z
updated: 2026-12-04T02:10:50Z
---

# theory/g1_tower/L3664_proportional_gap_source_normal_form

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3664_proportional_gap_source_normal_form/_proof|_proof]]: Explicit degree-three source relations give a unique degree-two normal form and refute nonzero-input escape. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is a complete
argument at the stated scope; no independent review or formal verification is
claimed. Finite checks are supplied by the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|re-runnable construction evidence]],
whose success does not establish a cofinal height theorem.

**Dependency roles.** [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663 defines the source map and supplies its coefficient identity and leading-order calculation]].

## Roadmap

The source kernel and normal form are closed at author standing. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/rational_normalization|A norm estimate on the escaping rational image, beyond the cheap null directions, remains open]].

- [ ] The proof takes two facts from L3663's proof that L3663's statement does
  not assert: the coefficient identity, display (3) there, and the leading
  coefficient of the first source, display (4) there. Dependency roles
  credits L3663 with both. A pointer to each display where it is used, and a
  clause for them in L3663's statement or a proof here, would close this.
