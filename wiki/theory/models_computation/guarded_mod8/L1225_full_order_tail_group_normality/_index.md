---
name: theory/models_computation/guarded_mod8/L1225_full_order_tail_group_normality
desc: "Full-order prime rational tails become uniform after any fixed finite group and window decoration."
tags: []
sources:
  - "N. M. Korobov, On the distribution of digits in periodic fractions, Matematicheskii Sbornik 89(131) (1972), 654-670 (English translation: Mathematics of the USSR-Sbornik 18 (1972), 659-676), identity (4); carded on the library card korobov_1972_sbornik"
  - "O. Carton and J. Vandehey, Preservation of normality by non-oblivious group selection, arXiv:1905.05801v1, Theorem 7 and the measure of item 4 (p. 11); carded on the library card carton_vandehey_2019_preservation_normality_non_oblivious_group_selection"
id: L1225
statement: |
  Fix a finite group G with two digit generators and a fixed window
  length ell. Let D tend to infinity through odd primes for which 2 has
  order D-1, and let a nonzero numerator modulo D specify a periodic
  binary rational tail, read most significant first. Over a full joint
  digit/group period, every prefix-group/length-ell-window decoration
  has frequency 1/(|G|*2^ell)+O_(G,ell)(1/sqrt(log D)), uniformly in the
  nonzero numerator and initial group state. No existence assertion is
  made about arbitrarily large such denominators among guarded expanding
  Collatz walls. [fixed-window frequencies; full joint period includes
  the order of the group product of the binary period]
status: proved
tier: 0
depends_on: []
created: 2026-10-24T23:53:22Z
updated: 2026-11-25T22:24:09Z
---

# theory/models_computation/guarded_mod8/L1225_full_order_tail_group_normality

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1225_full_order_tail_group_normality/_proof|_proof]]: Full-order prime rational tails become uniform after any fixed finite group and window decoration. Complete argument at author standing.

***

The [complete argument](_proof.md) retains the stated hypotheses and exact scope.

**Dependency roles.** The proof uses an elementary rational carry count and finite-group correlation argument, with no arithmetic wall-supply premise.

**Literature.** Attribution only: the proof consumes nothing from the sources.
Its window count (FD) reads the binary digits of the tail through dyadic
windows, which is
[[../library/korobov_1972_sbornik/identity_4|Korobov's identity (4) at base 2]]:
the starts of a digit block in the period of a/m are the x with a q^x mod m in
a window (h_1,h_2]
([[../library/korobov_1972_sbornik/_index|Korobov (1972)]], Russian p. 655 /
English p. 660, and display (14), 657-658 / 662-664, read on the page images).
At full order the walk meets every nonzero residue, so the count needs no
exponential-sum estimate. The rest of Korobov's method, which
[[theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality/_index|L1235's
card credits for the large-order case]], is not used here. This credit covers
only the window count. The conclusion for an infinite normal sequence is
classical:
[[../library/carton_vandehey_2019_preservation_normality_non_oblivious_group_selection/_index|Carton
and Vandehey state it as their Theorem 7]] (arXiv v1, p. 11): for a
transitive automaton whose augmented shift preserves the measure giving the
cylinder of a state q and a following word w the mass 2^(-|w|)/#Q (their
item 4, p. 11, at alphabet size 2), a normal sequence started at any state is
normal for that measure. The reader that tracks the prefix group in G=<u,v> is
such an automaton, transitive since u and v generate G and measure-preserving
since each digit permutes G, and the measure gives each decoration of the
statement the frequency 1/(|G|*2^ell) (the corpus's reading, not
independently reviewed). Not found in the sources read: the method of the
proof, a van der Corput estimate over the unitary irreducible representations
of G with the spectral radius of (U+V)/2 below one away from the length
characters, and its finite rate O(1/sqrt(log D)) over a full joint period. A
credit check does not prove novelty. The paper is an unrefereed preprint as
read, and the card records only what it states. The identity is claims checked on the Korobov card, and Theorem 7 on
the Carton-Vandehey card; the identity's derivation is not verified there,
and the paper gives no proof of Theorem 7.

## Standing and scope

Proved, tier 0, author-recorded. No independent acceptance is asserted.
This is not a proof or refutation of YAH Conjecture 4.13.

## How to verify

Read the mathematical argument. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/joint_configurations/evidence/main.py`.
The [[research/models_computation/guarded_mod8_termination/joint_configurations/evidence/_index|evidence account gives finite coverage and limitations]].
The asymptotic assertion rests on the proof, not on finite samples.

## Roadmap

The stated conditional or scoped result is complete at author standing.
[[research/models_computation/guarded_mod8_termination/configuration_frontier|The configuration frontier states the remaining endpoint, boundary, wall-supply and certificate gaps]].
