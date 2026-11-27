---
name: theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence
desc: "Guarded mod-8 rewriting is equivalent to Conjecture 4.13."
tags: []
sources: []
id: L1200
statement: |
  Let T(n)=n/2 for even positive n and T(n)=(3n+1)/2 for odd positive n.
  Let T7 have A={f0->0f,f1->0t,f2->1f,t0->1t,t1->2f,t2->2t},
  B={L0->Lt,L1->Lff,L2->Lft}, and
  D={fR->R,fftR->0tfR,fttR->1ftR,tftR->2ffR}.
  Then T7 terminates on all finite strings if and only if every positive
  T-trajectory that never reaches 1 contains an integer congruent to 7 modulo 8.
  The same equivalence holds for prefix labelling modulo 16, with L resetting
  the semantic residue to 1 and R to 0; this labelled system has 163 rules
  and 97 symbols. Each remainder obtained by deleting all B or all D rules
  terminates on all strings, before or after labelling.
  [map: shortcut T; numerals: finite strings with left marker L=1]
status: proved
tier: 0
lean: Collatz.L1200.claim
depends_on: []
created: 2026-10-24T11:22:40Z
updated: 2026-11-22T20:45:43Z
---

# theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence/_proof|_proof]]: Marker localization, guarded simulation, semantic labels and terminating remainders.

***

The statement supplies the exact mod-8 analogue of the rewriting equivalence
used in [[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu,
Aaronson and Heule's rewriting approach]]. Its proof is given here; it does
not assume an unstated mod-8 proposition from that source.

## Conventions and scope

The semantic residue reset at R concerns labelling, not the ordinary integer
value of a numeral. The latter leaves R as an identity. In a finite word
LwR the binary letters below L encode the digits below the leading 1.
Termination is quantified over every finite string, including inconsistent
labelled strings. The [proof](_proof.md) localizes an infinite derivation
between adjacent markers and proves both implications.

## Standing

Author-recorded, tier 0. The written argument is the warrant for the quantified
statement; finite exact checks test the stated constructions. The declaration
named in the `lean:` field, `Collatz.L1200.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as recorded.

## How to verify

Read [_proof.md](_proof.md), particularly the marker argument and the small
convergent exceptions 1,3,5. From the repository root run `uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.  The executable checks include exact
labelled rules and cyclic controls, not an exhaustive termination test.

## Roadmap

No gap remains in this equivalence. A terminating interpretation would be
sufficient for the target, but its existence is not proved necessary.
[[research/models_computation/guarded_mod8_termination/_index|The current sketch]] records the obstruction and open alternatives.
