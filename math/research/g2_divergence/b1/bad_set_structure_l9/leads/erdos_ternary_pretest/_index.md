---
name: research/g2_divergence/b1/bad_set_structure_l9/leads/erdos_ternary_pretest
desc: |
  Open lead: the certified Erdos ternary-digit table gains a consumer.
  Via the Sterin-Woods 15-state machine it is a cheap pre-test for any
  never-dip realization instrument: decide an explicit orbit avoiding a
  digit-defined closed null set, or explain why the method is inapplicable.
  BB(5)/Antihydra anchors machine-real Collatz hardness at six states. The
  decide/excuse/calibrate protocol and finite calibration are filed.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/b1/bad_set_structure_l9/leads/erdos_ternary_pretest

[[research/g2_divergence/b1/bad_set_structure_l9/leads/_index|..]]

[[research/g2_divergence/b1/bad_set_structure_l9/leads/erdos_ternary_pretest/evidence/_index|evidence/]]: Machine support for the lead's pre-test protocol: the CALIBRATE
clause's finite calibration, reconstructing the base-3 digits of
2^n by two independent exact integer methods for every exponent
through 10^4 and checking that the digit-2-free exponent set is
exactly {2, 8}.

***

**Status: open.**

**The statement class.** Sterin-Woods (arXiv:2107.12475) construct
a 15-state Turing machine that halts iff Erdos's ternary conjecture
-- 2^n has a ternary digit 2 for every n > 8 -- fails.
The machine simulates a conceptually simpler 5-state, 4-symbol
machine constructed first.
Erdos-ternary is thereby the cheapest flagship of the same
statement class as never-dip non-realization: an explicit orbit
required to avoid a digit-defined closed null set, at dimension
about 0.63 against the never-dip class's certified range of about
[0.926, 0.950]
([[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]],
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]]).

**The discovered consumer.** The banked certified Erdos
ternary-digit table ([[theory/g2_divergence/_index|the area chapter]]'s
never-built-instruments section: exact base-3 digit counts of 2^n
for n <= 10^4, digit-2-free set exactly {2, 8}) is labeled a
calibration asset with no consumer. This entry is the consumer: a
pre-test protocol. Any proposed realization or non-realization
instrument aimed at the never-dip class must first decide, or be
explicitly distinguished from, the strictly easier flagship before its
applicability to the harder problem is accepted -- the banked table is that flagship's certified
calibration data.

**Frontier anchors.** The bbchallenge collaboration proved
BB(5) = 47,176,870 in July 2024 and formalized the proof in Coq;
the published account is arXiv:2509.12337. Its champion is the
Marxen-Buntrock Collatz-like machine, discovered in 1989 and
published in 1990. Among the machines whose
classification gates BB(6), Antihydra is a 6-state, 2-symbol
cryptid. Its high-level reduction iterates
H(x) = floor(3x/2) -- 3x/2 for even x and (3x - 1)/2 for odd x --
with halting equivalent to a parity-count race. Collatz-hardness is
machine-real at six states. Sterin-Woods arXiv:2007.06979 supply
the cellular-automaton clothing: their quasi-cellular automaton
takes x horizontally in base 2, writes successive Collatz iterates
in base 2 on its rows, and simultaneously iterates the map in base
3 down its columns. It thereby embeds base-3-to-base-2 conversion;
over Z_2 the cyclic Collatz case becomes a reachability problem.

**The pre-test protocol.** Before a proposed realization or
non-realization instrument is accepted as applicable to the never-dip class,
it must clear exactly one of the first two clauses; the third fixes
the finite calibration.

1. **DECIDE.** Run the instrument on the b-free Erdos flagship,
   whose dynamics is pure multiplication by 2 with no additive
   constant and whose digit-avoidance set has dimension about 0.63,
   against the never-dip range [0.926, 0.950]. It must settle the
   quantified tail: prove that every n > 10^4 has a digit 2 in the
   ternary expansion of 2^n, or exhibit a counterexample n > 8.
2. **EXCUSE.** If the instrument does not decide that flagship,
   file the exact +1-dependent mechanism it needs and the b-free
   problem lacks: a prefix remainder, a descent threshold, or
   another named additive layer. An excuse naming no +1 site is a
   confession of b-blindness. For an instrument resting on the L47
   coefficient-survival construction, L48 then closes it at the
   actual never-dip class by exactly the split recorded in
   [[research/g2_divergence/b1/bad_set_structure_l9/leads/compact_never_dip_skeleton/_index|compact_never_dip_skeleton]].
3. **CALIBRATE.** The finite calibration is the banked exact
   ternary-digit table for 1 <= n <= 10^4. This entry's
   `evidence/main.py` independently reconstructs every expansion
   by exact integer arithmetic and checks that its digit-2-free
   exponent set is exactly {2, 8}.

Passing this pre-test certifies nothing about never-dip
non-realization; it removes only the cheapest kill.

**Honest kill condition, recorded in advance.** Never-dip is a
survival-cocycle condition, not digit-defined in the same sense as
the ternary flagship; if the statement-class analogy fails under
scrutiny, the disanalogy is recorded on this entry and the pre-test
protocol dies with it.

**Upgrade condition.** The Sterin-Woods, BB(5), and Antihydra
anchors are pinned above; the pre-test protocol is filed; and the
entry-local exact-integer evidence leg supplies its finite
calibration. Two separate motions remain outside this entry's
ownership: updating the banked table's consumer note in the area
chapter, and shelving the two Sterin-Woods papers under
[[../library/collatz_computation|the computation shelf]] beside
the De Mol holdings. They await an owner of those paths.
