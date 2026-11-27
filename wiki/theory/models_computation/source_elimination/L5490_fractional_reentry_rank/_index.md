---
name: theory/models_computation/source_elimination/L5490_fractional_reentry_rank
desc: "The natural compiler after a fractional exit has exact rank (Z+9)/16 and exceeds the original threshold on the retained translation-exit family."
tags: []
sources: []
id: L5490
statement: "For positive odd Z,X with 2^b X=Z+9, b>=10 and 3 not dividing X, the shortcut 3x+1 map follows OOOEEOE from Z to y=81*2^(b-7)*X-5. The odd compiler m2=(3y+11)/4 has canonical rank rho(m2)=(Z+9)/16. Let W0=(OOE)^7 OOEOE and let D be the source word of the nineteen paired gaps to (h,c)=(0,6) displayed in the proof. For every positive n divisible by three whose actual source word is W0 D O and whose final value Z has v2(Z+9)>=10, the companion m=(3n+11)/4 reaches X=(Z+9)/2^b at clock 52+b, while the source reaches Z at clock 54, and rho(m2)>rho(n)=n+1>rho(m)=(n+5)/2. Thus this particular re-entry compiler cannot be an original-rank-decreasing switch anywhere on that guarded exit family."
status: proved
tier: 0
depends_on: [L5488]
created: 2026-10-27T03:25:00Z
updated: 2026-10-27T03:30:05Z
---

# theory/models_computation/source_elimination/L5490_fractional_reentry_rank

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5490_fractional_reentry_rank/_proof|_proof]]: A forced seven-letter suffix computes the new rank; the exact translation-exit word makes it larger than the original rank.

***

The [proof](_proof.md) is author-recorded. It uses
[[theory/models_computation/source_elimination/L5488_critical_guard_returns/_index|L5488's literal entry and translation transitions]]
to identify the two actual orbit values and their unequal clocks.
Canonical rank is the odd-part rank used there: if x is odd, remove
every factor of three from x+1 and replace it by two.

The fractional relation does return the source to a packet congruence.
That return does not supply an eligible new companion. This theorem
rejects the specific compiler (3y+11)/4, including every representative
of its canonical fiber. Other companions and later meetings remain open.
It neither refutes convergence nor proves indefinite guard persistence.

The [switching-guard analysis](../../../../research/models_computation/recursive_source_guards/_switching_guards.md)
gives the conditional consumer, the exact small-precision suffixes and
the expanding exit-to-exit word. Positive witnesses and their replay
are retained in its [evidence](../../../../research/models_computation/recursive_source_guards/evidence/_index.md).

## Roadmap

The stated rank identity and rejection are proved at author standing.
Closing this exit requires another companion of rank below the original
threshold, or a later dominated checkpoint with a valid companion clock.
Packet membership alone supplies neither.
