---
name: research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif
desc: |
  Tier-0 record: TIF* holds outright on the eventually-periodic
  parity-word class, with no H1 hypothesis -- the divergent regime
  forces the 2-adic seed to be a NEGATIVE rational, which never
  terminates. Hence every TIF* counterexample word is aperiodic.
  The former exact-rational disjointness claim is false; the converse
  rational-to-periodic implication is an open Periodicity Conjecture.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-30T13:27:09Z
updated: 2026-10-08T01:52:16Z
---

# research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/evidence/_index|evidence/]]: The periodic-point formula verified as a 2-adic identity at
several depths, DIV* iff 3^k > 2^p measured on six periodic words,
nu < 0 with nonzero high-band bits, the eventually-periodic formula
matched against the raw residue in 24 cases, and the bridge lead's
gcd-23 witness confirmed outside the DIV* class, the one-way
implication isolated, and the exact 1110 overlap witness checked,
with a three-mutation scratch-copy audit.

***

**Status: open; tier 0 throughout.** The mathematics below is classical;
what is recorded here is its consequence for this corpus's tape route.

## Independent verification

An independent verifier ruling (frozen 2026-07-30T13:55:32Z, report of
2026-07-30T17:16:25Z) reconstructed the periodic formulas and the
structured-weld consequence independently rather than trusting the
package's evidence output; it ran isolated from the author, received no
messages, and read committed-byte archives. It preserved (1)--(3), the
eventual-periodic TIF* theorem, and the aperiodicity of every TIF*
counterexample. It refuted an advertised exact-rational disjointness: only
eventual periodicity implies rationality here, while the reverse
implication is the open Periodicity Conjecture. The exact witness below
also directly refutes bare disjointness. The record at `evidence/verify/`
is a candidate refutation-failed verdict on the repaired package, the
`-19/11` witness and the conditional consequence included; it is
recorded at tier 0 and promotes nothing. Parts (1)--(2) are
self-contained. Part (3) is proved directly below; L601 names the same
digit criterion but is not a premise, and its tier-0 status therefore
carries no dependency load.

## Statement

Let `w` be an eventually periodic parity word: a prefix of length `L`,
then a period-`p` block carrying `k` ones. Then

1. `DIV*(w) ⟺ 3^k > 2^p`;
2. in that regime, with `D := 3^k − 2^p > 0`,

       ν(w) = −(2^L C_p + D·C_L) / (D·3^{O_L})  <  0,

   and for `L = 0` this reads `ν(w) = −C_p/D`;
3. a 2-adic integer has finitely many nonzero binary digits iff it is a
   **non-negative** rational integer
   ([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s card), and a
   negative rational is not.

**Therefore `ν(w)` has infinitely many nonzero binary digits: TIF* holds
outright on the eventually-periodic class, with no `H1` hypothesis. Every
TIF* counterexample word is aperiodic.**

## Proof

(1) `P_N = 3^{O_N}/2^N ~ 2^{N(k·log₂3/p − 1)}`, so `P_N → ∞` iff
`3^k > 2^p`; if `3^k < 2^p` then `S_N ~ 2^{N(1 − k·log₂3/p)}` and
`P_N(1+S_N) = O(1)`, so `DIV*` fails.

(2) For a purely periodic word the 2-adic seed is a periodic point of
`T`, so `2^pν = 3^kν + C_p` and `ν = C_p/(2^p − 3^k) = −C_p/D`. With a
prefix, the cylinder identity `2^Lx_L = 3^{O_L}ν + C_L` and
`x_L = −C_p/D` give the displayed formula. `C_p > 0` for a nonzero period
and `C_L ≥ 0`, so `ν < 0`.

For (3), finite binary support in \(\mathbb Z_2\) is literally a finite sum
of nonnegative powers of two, hence a nonnegative ordinary integer.
Conversely every nonnegative integer has finite binary support. A negative
rational 2-adic integer cannot be a nonnegative integer, so its expansion
does not terminate. This is also L601's named digit criterion, but the
argument here is self-contained. ∎

## Consequence for the structured-numerator weld

[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s currency is
the 2-adic expansion of an **exact rational** `−b/D`. Eventually periodic
parity words have rational tapes, but the converse is not available: for
the parity-vector conjugacy it is precisely the still-open
Bernstein--Lagarias Periodicity Conjecture (the reverse implication in
[[research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary/_index|the conjugacy dictionary]]).
Thus no exact-rational equivalence follows, and the route is not closed.

Bare disjointness is false even before that open bridge is considered.
For the purely periodic word with period `1110`,

    k = 3,  p = 4,  C_p = 19,  D = 3^3 - 2^4 = 11,
    ν = -19/11.

This is an exact rational and, by (1)--(3), has infinitely many nonzero
binary digits and satisfies TIF*. Exact-rational tapes and TIF*-satisfying
tapes therefore overlap. The valid narrower conclusion is only this:
eventually periodic words cannot be TIF* counterexamples. Conditional on
the open rational-to-eventually-periodic implication, the same exclusion
would hold for every rational parity seed in the divergent regime. No
unconditional L568 weld is obtained.

## Classical-contact embargo

The implication from eventually periodic parity vectors to rational
2-adic points is classical: Bernstein 1994 proves it as Corollary 1
(`Φ(Q ∩ Z_2) ⊆ Q ∩ Z_2`), and Lagarias 1985 (page 18) poses it only as one
inclusion of the Periodicity Conjecture
([[../library/lagarias_1985_generalizations/_index|the Lagarias 1985
card]]). The sign argument that the divergent regime yields a negative
fixed point is the elementary periodic-point computation of (2), filed
in the corpus as [[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]]
T2; no printed source for it is pinned here. **No novelty is claimed for
(1)–(3).** The reverse rational-to-periodic implication must not be
imported as classical: it is open. The corpus-local contribution here is the repaired
dependency statement and exact counterexample to the former disjointness
claim.

## Kill tests

1. **Twin:** the argument is a sign computation on `ν` and transports to
   the `3n−1` twin with the twin's own conductor; it asserts no sign
   force, so the twin answer is not a refutation.
2. **Creature:** objects are `C_p`, `C_L`, `D = 3^k − 2^p`, `ν` — live
   carriers of L601 and L337; no new creature.
3. **Scope:** the record excludes eventually periodic words from the
   TIF*-*counterexample* class. It does **not** exclude them from TIF*
   (indeed it proves they satisfy it), does not bound anything on the
   aperiodic class, and must never be cited as progress toward TIF* itself
   or as an unconditional exact-rational classification.
   The aperiodicity forcing is 2-adic through and through — the one bit it
   reads, whether `ν(w)` has finite binary support (a non-negative
   integer), lives at the prime 2, and `DIV*` forces `ν(w) < 0`, which
   clears it — so transported to a frame (an ambient modulus `M` in the
   covering-system sense) it binds only where `v2(M) ≥ 1`: at odd frames
   (`v2(M) = 0`) the mechanism is empty and constrains nothing, and the
   recorded odd-frame witness — an explicit tower of odd frames carrying, as
   received, a periodic, payable relaxation at every depth — is the
   [[research/spine_potential/g1_tower_kill_l527/leads/odd_frame_periodic_relaxation/_index|odd_frame_periodic_relaxation]]
   lead.

## Evidence

`evidence/main.py` runs `periodic_tif.py` and `consequence_check.py`
beside it (8 exit-determining
checks: the periodic-point formula as an exact 2-adic identity at depths
through 60 bits, `DIV*` growth on six periodic words, all six in the
regime `3^k > 2^p`, `ν < 0` with a nonzero bit in the high band
`[250, 300)`, the eventually-periodic formula against the raw residue in
24 prefix cases at depths through 80 bits, and the bridge lead's gcd-23
witness word, with `3^k < 2^p`, confirmed **outside** the `DIV*` class —
`P_N(1+S_N) = 0.0098`, flat — the only subcritical word measured), the
one-way implication truth table, and the exact `1110` overlap witness.
The measured words illustrate (1); the proof above carries it. `evidence/mutation_audit.py` plants a
wrong-sign conductor, reverses the implication, and corrupts `C_p` on
scratch copies; each must exit nonzero at its named check.

## Standing on the front

**A note-level record.** TIF\* on the
eventually-periodic class follows from classical facts and holds
outright; the record excludes eventually periodic words from the TIF\*
counterexample class — the `1110` witness is eventually periodic and
satisfies TIF\* — and its scope clause (Kill tests, 3) reads: "It does
**not** exclude them from TIF\* (indeed it proves they satisfy it), does
not bound anything on the aperiodic class, and must never be cited as
progress toward TIF\* itself or as an unconditional exact-rational
classification." Its value is exactly the novelty framing the record
fixes: any TIF\* fragment on a named word class must be beyond
eventually-periodic to count. Tier 0. Since the review, the
classical-contact attribution is pinned to Bernstein 1994's Corollary
1, the quotation of the scope clause matches its text, and an
unsupported claim that the post_tape_entry_theorem lead's novelty note
relies on this framing is removed; it touches no examined statement,
proof, code or input.
