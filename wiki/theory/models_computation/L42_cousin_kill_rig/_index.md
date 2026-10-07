---
name: theory/models_computation/L42_cousin_kill_rig
desc: |
  L42 (the 3n-1 kill rig): flipping one production of De Mol's
  system (a -> cb for bc) and shifting the unary encoding by one
  gives a 2-tag system D' computing the 3n-1 shortcut T' exactly;
  the immortal encoding cycle E(5) -> E(7) -> E(10) -> E(5)
  (20 steps) makes termination on encodings FALSE. Sign gate: any
  certificate argument for D invariant under [bc -> cb, unit
  shift] is unsound. Proved; map: 3n-1 shortcut T' (cousin rig).
tags: []
sources: []
id: L42
statement: |
  Fix the 3n-1 shortcut map T' on Z_{>=1}: T'(n) = n/2 for even n,
  (3n - 1)/2 for odd n. Let D' be the 2-tag system over {a, b, c}
  with productions a -> cb, b -> a, c -> aaa (deletion number 2: a
  step reads the head letter, deletes the first two letters, and
  appends the head's production; a word halts when its length drops
  below 2 — tag conventions as in L17), with the offset unary
  encoding E(n) = a^(n-1) for n >= 1 (E(1) and E(2) are halted
  words). THEOREM: (i) for even k = 2s >= 2 the run of D' from a^k
  reaches a^(3k/2) in exactly k steps, and (ii) for odd
  k = 2s+1 >= 3 it reaches a^((k-1)/2) in exactly k+1 steps, in both
  cases through explicit word inventories with no premature halt and
  no intermediate pure-a word; (iii) hence D' computes T' on the
  encoding E exactly — the pure-a words of the run from E(n) are
  E(n), E(T'(n)), E(T'^2(n)), ... in orbit order, the run halting
  iff the orbit reaches {1, 2}, with segment costs n-1 tag steps for
  odd n >= 3 and n for even n >= 4; (iv) T' has the positive cycle
  5 -> 7 -> 10 -> 5, so E(5) -> E(7) -> E(10) -> E(5) is a 20-step
  immortal orbit of D' through encodings, and termination of D' on
  its encoding set is FALSE. COROLLARY (the sign gate): any
  termination argument for De Mol's system
  D = {a -> bc, b -> a, c -> aaa} on a^n whose validity is preserved
  by the substitution [a -> bc becomes a -> cb, encodings shifted by
  one] would certify the false statement (iv); a sound termination
  argument for D must consume the orientation of the pivot pair —
  equivalently, the sign of the additive constant. Typed as an
  unsoundness gate for certificate classes, not a claim about 3n-1
  orbits. [map: 3n-1 shortcut T' (cousin rig)]
status: proved
tier: 0
depends_on: [L17]
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T19:20:35Z
---

# theory/models_computation/L42_cousin_kill_rig

[[theory/models_computation/_index|..]]

[[theory/models_computation/L42_cousin_kill_rig/_proof|_proof]]: Proof of L42 (the 3n-1 kill rig): the even and odd segment
inventories of D' (a-phase, pivot, b/c-phase, endpoint, exact
step counts, side conditions), their composition into an exact
simulation of the 3n-1 shortcut T' on E(n) = a^(n-1), the
20-step immortal encoding cycle at E(5), and the sign-gate
corollary.

[[theory/models_computation/L42_cousin_kill_rig/evidence/_index|evidence/]]: Machine evidence for L42: word-for-word segment-inventory
comparison to k = 400, composition on 632 start values, the
20-step immortal cycle at E(5) and the 640-step cycle at E(17),
the D-vs-D' contrast on a shared seed, the bridge identity
T'(n) = -T(-n) swept to 10^6, and two mutation-falsifiability
probes. Exact string and integer arithmetic; quick ~0.1 s,
full ~3 s.

***

**Significance.** The tag-side sign gate. The additive constant +1 of
the 3n+1 map is invisible to any argument that only tracks magnitudes
or congruence budgets, and this page makes that blindness operational:
one production-pair orientation flip (a -> cb for a -> bc) plus a unit
encoding offset turns De Mol's system
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]] for the
3n+1 shortcut into a system D' computing the 3n-1 shortcut T' exactly
— and T' has positive cycles, so D' has immortal encoding orbits. Any
certificate class whose soundness survives the flip would prove a
false theorem; the operational form is a standing harness rule: run
every candidate certificate class against (D', E), and a class that
"succeeds" there is refuted a priori. The rig is one of the
independent sightings of the sign/integrality-blindness wall across
the program; the same fact has a transducer formalism (the negation
conjugation family, claim
[[theory/models_computation/L491_negation_conjugation_transducer/_index|L491]])
and congruence- and stratum-side
formalisms in other areas.

**Derivation, not choice.** The productions are derived, not guessed:
within the schema c -> a^p on De Mol's wiring, an odd input n lands on
(p n + p - 2)/2, so multiplier and additive constant are coupled
through p — p = 3 forces +1, and no production-length choice yields
3n - 1 (the constant -1 arises only at p = 1, with multiplier 1). The
pivot flip decouples them by exchanging which parity class runs the 3x
phase; the whole content of the sign lives in the orientation of one
appended pair plus the unit offset. See
[_proof.md](_proof.md) for the inventories.

**The bridge identity.** The number-level content of the pivot flip is the
negation conjugation T'(n) = -T(-n), an identity on both parities (even n:
-(-n)/2 = n/2; odd n: -(3(-n) + 1)/2 = (3n - 1)/2). At the class level the
induced involution neg_l(s) = (2^l - s) mod 2^l transports (m, +1) automata data
to (m, -1) exactly off the unique exceptional class s = 0 (note neg_l also fixes
s = 2^(l-1), which is a generic instance, not an exception); the class-naming
anchor at 1 on the positive side has its mirror at that exceptional class. The
transducer-side family — the conjugation for every odd m >= 3 and odd b, with
the class involution realized by an explicit 2-state LSB-first transducer — is
claim [[theory/models_computation/L491_negation_conjugation_transducer/_index|L491]]
(transducers cluster); this rig is its m = 3 tag-side fiber, so kill-rig
constructions here are expected to generalize along (m, b) exactly as far as
that family's hypotheses reach (see the
[[research/models_computation/cousin_kill_rig_l42/doors/general_mb_kill_rigs/_index|general_mb_kill_rigs]]
door).

**Scope and honesty.** The claim classifies nothing about 3n-1 orbits: the rig
needs exactly one immortal encoding orbit, exhibited and machine-verified (the
11-cycle at 17 is also machine-verified as extra rig validation, unclaimed by
the statement). What the corollary does and does not license: it refutes
argument schemes invariant under the [bc -> cb, unit shift] substitution; it
does not by itself refute a scheme that merely fails to mention the orientation
— the test is whether the scheme's soundness proof survives the substitution,
and the harness implements the operational form (SAT on (D', E) = refuted).
Step-count bookkeeping uses T'-segment costs (n-1 for odd, n for even), which
differ from D's (n+1 for odd, n for even; L17); no cross-system step-count
comparison may mix the two. D' also admits a mirrored regular
over-approximation, not needed by this claim and left unformalized (see the
[[research/models_computation/cousin_kill_rig_l42/doors/mirrored_regular_invariant/_index|mirrored_regular_invariant]]
door).

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the sign gate this claim operationalizes on the tag
side: the unsoundness harness every certificate class in the area
must clear]].

**How to verify.** `python3 evidence/main.py` (full: about 3 s) or
`python3 evidence/main.py --quick` (about 0.1 s). The evidence
compares the full run trace from a^k word-for-word against the
closed-form inventories (k <= 400 full), checks composition on 632
start values, verifies the 20-step immortal cycle at E(5) and the
640-step cycle at E(17), contrasts D and D' on the same seed value,
sweeps the bridge identity to 10^6, and runs mutation-falsifiability
probes (the inventory check must fail on D's productions; no false
period is accepted). Exact string and integer arithmetic throughout.

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is self-contained
(segment inventories, composition, and the cycle re-derived in-page; only the
tag conventions of [[theory/models_computation/L17_tag_system_equivalence/_index|L17]]
are consumed). Machine evidence green in quick and full modes.
Author-recorded at tier 0. An adversarial re-verification program — re-derive
the inventories from the statement alone, sweep the bridge identity, D-side
convention sanity — is recorded at the
[[research/models_computation/cousin_kill_rig_l42/doors/refute_the_rig/_index|refute_the_rig]]
door, walled by the exactness of the inventories; that door is research prose
whose legs were folded into this claim's own evidence, it names no
fresh-context reviewer or grader, and no report, grade or verification record
is retained under this claim, so it warrants no tier. No Lean declaration
exists for this claim in this tree.

## Roadmap

- [x] Proved on [_proof.md](_proof.md): the even and odd segment
  inventories of D', their composition into an exact simulation of
  T' on E(n), the 20-step immortal encoding cycle at E(5), and the
  sign-gate corollary.
- [x] The adversarial re-verification program (independent inventories,
  both cycles, the bridge-identity sweep to 10^6, D-side convention sanity) run
  to ground and walled at
  [[research/models_computation/cousin_kill_rig_l42/doors/refute_the_rig/_index|refute_the_rig]];
  its legs live in this claim's own evidence, and it is not a verification
  record.
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  revision and paths, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer.
- [x] Machine evidence green in quick and full modes with mutation
  probes.
- [ ] Kill rigs along general (m, b), the L491 conjugation family's tag-side
  fibers:
  [[research/models_computation/cousin_kill_rig_l42/doors/general_mb_kill_rigs/_index|general_mb_kill_rigs]].
- [ ] The mirrored regular over-approximation R' with its 3-shape parameter
  table, unformalized until a use case appears:
  [[research/models_computation/cousin_kill_rig_l42/doors/mirrored_regular_invariant/_index|mirrored_regular_invariant]].
- [ ] No Lean declaration exists for this claim in this tree.

**Next:**
1. Build the (m, -1) rig at the first odd m >= 5 with a tag system
   computing the (m, +1) shortcut — an orientation flip plus
   encoding offset, giving the certificate-class harness a gate per
   step datum (general_mb_kill_rigs).
2. Formalize R' with its parameter table only when a cousin-side
   shape-indexed certificate search needs it
   (mirrored_regular_invariant).

## Research

Approaches and exploratory work concerning L42 are collected in
[[research/models_computation/cousin_kill_rig_l42/_index|its research collection]].
