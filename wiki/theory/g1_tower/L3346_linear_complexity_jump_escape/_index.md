---
name: theory/g1_tower/L3346_linear_complexity_jump_escape
desc: A jump of finite-prefix linear complexity forces a nonsingular leading Hankel matrix and a nonzero top-coefficient Pade character.
tags: []
sources: []
id: L3346
statement: |
  Let s_1,s_2,... be a sequence over a field F. Define L(T) as the least
  l>=0 for which s_1,...,s_T satisfies a forward recurrence of length l,
  with the recurrence imposed only at indices l+1,...,T. Let L(0)=0.
  If L(t+1)>L(t) and n=L(t+1), then L(T)>T-n for n<=T<2n,
  and det(s_(i+j+1))_(0<=i,j<n) is nonzero. Consequently, for every
  n<N<=2n, the rows (s_k,...,s_(k-n+1)), n<=k<N, are independent.
  In particular some Q in F[q], deg Q<n, satisfies [Q f]_k=0 for
  n<k<N but [Q f]_n!=0, where f=sum_(k>=1)s_k q^k.
  Over a finite field, a sequence that is not eventually periodic has
  such orders n unbounded. This supplies finite-field rank and a
  character, not an integer band lift or a coefficient-height bound.
status: proved
tier: 0
lean: Collatz.L3346.claim
depends_on: []
created: 2026-10-27T01:30:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/g1_tower/L3346_linear_complexity_jump_escape

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3346_linear_complexity_jump_escape/_proof|_proof]]: Cross-product degrees at the first failed recurrence prove the Hankel jump and its character consequence.

[[theory/g1_tower/L3346_linear_complexity_jump_escape/evidence/_index|evidence/]]: Exhaustive finite-field recurrence and Hankel-rank checks, with a noninvertible-recurrence control.

***

**Standing.** Author-recorded, tier 0. The elementary [proof](_proof.md)
uses the degree of a cross product of two rational approximants. No
external recurrence theorem or independent verification is assumed.
The declaration named in the `lean:` field, `Collatz.L3346.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded.

The [finite checks](evidence/main.py) compare linear complexity with
direct recurrence systems and test the Hankel conclusion over three
finite fields. Run from the repository root with
`uv run --no-sync python -O wiki/theory/g1_tower/L3346_linear_complexity_jump_escape/evidence/main.py`.
The full check takes a few seconds; its finite scope does not supply
the all-order quantifiers.

The [source-character application](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/prime_character.md)
uses this result only after normalizing complete source content. It
still needs an affordable integer vector in the permitted band.

## Roadmap

The finite-field assertion is closed at author standing. Integer lifting,
height and orbit-selected coverage remain separate application gaps.
