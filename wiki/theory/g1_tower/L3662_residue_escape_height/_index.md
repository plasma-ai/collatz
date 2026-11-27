---
name: theory/g1_tower/L3662_residue_escape_height
desc: Odd-prime residue escape converts dyadic lower values into a conditional integer-height contradiction.
tags: []
sources: []
id: L3662
statement: 'Let rho be in Z_2, p an odd prime, n>=0 an integer, K an integer, and r in F_p. If integer
  polynomials P_i of degree

  at most n have v2(P_i(rho))>=K, every integer combination Q with Q(r)!=0

  mod p is nonzero at every integer M congruent to r mod p. If M=rho, then

  2^K<=max(1,abs(M))^n ||Q||_1. If a finite collection has no common zero

  on F_p and each norm is at most B, some combination is nonzero on all F_p

  and has norm at most p(p-1)B/2. Complete primitive division preserves

  residue escape and reduces K by the dyadic order of the content.'
status: proved
tier: 0
lean: Collatz.L3662.claim
depends_on: []
created: 2026-10-27T12:29:05Z
updated: 2026-11-23T20:33:20Z
---

# theory/g1_tower/L3662_residue_escape_height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3662_residue_escape_height/_proof|_proof]]: Odd-prime residue escape converts dyadic lower values into a conditional integer-height contradiction. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is a complete
argument at the stated scope. The declaration named in the `lean:` field,
`Collatz.L3662.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and no independent review is claimed, so the tier
stays as recorded. Finite checks are supplied by the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|re-runnable construction evidence]],
whose success does not establish a cofinal height theorem.

**Dependency roles.** The statement is elementary and has no claim dependencies. The application uses the same original bank of L3650, as specified on the research page.

## Roadmap

The conditional bridge is closed. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/residue_escape|The centered construction has positive finite certificates]], but the cofinal norm of an escaping member remains open.
