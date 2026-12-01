---
name: theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction
desc: |
  No signed affine assignment for the mixed binary and ternary numeral
  system, in any finite dimension, is weak on all eleven rules and has a
  larger constant on the left side of any rule: weakness forces the
  constants of the two sides of every rule to be equal, for natural
  entries of any size and integer constants of any sign. So the signed
  loop certificate for the cycles of the shortcut map does not exist.
  Dimensions two, three and four also have direct proofs by finite orbit
  segments.
tags: []
sources: []
id: L13517
statement: |
  T is the shortcut map on the positive integers: T(n) = n/2 for even n
  and T(n) = (3n + 1)/2 for odd n. The symbols are L, R, f, t, 0, 1, 2
  and the eleven rules are f0 -> 0f, f1 -> 0t, f2 -> 1f, t0 -> 1t,
  t1 -> 2f, t2 -> 2t, L0 -> Lt, L1 -> Lff, L2 -> Lft, fR -> R and
  tR -> 2R. For an integer d >= 1, an assignment gives each symbol s a
  map (x, y) -> (x + l_s y + c_s, M_s y + v_s) of Z x N^(d-1), where
  N = {0, 1, 2, ...}, the row l_s, the square matrix M_s and the vector
  v_s have entries in N, and c_s is an integer. A string acts by
  composing the maps of its symbols, the first symbol first, so its map
  has the same form, with a row, a matrix, a vector and a constant. An
  assignment is weak when, for each of the eleven rules, every entry of
  the row, of the matrix and of the vector of the left side is at least
  the corresponding entry of the right side, and the constant of the left
  side is at least that of the right side. Then for every d >= 1 and
  every weak assignment, the constants of the two sides of every rule
  are equal. In particular no weak assignment has a larger constant on
  the left side of tR -> 2R, or of any other rule. The entries and the
  constants are not bounded. [map: shortcut T]
status: proved
tier: 0
depends_on: [L1202, L1205, L5354]
created: 2026-12-01T01:54:00Z
updated: 2026-12-01T02:14:21Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/_proof|_proof]]: Proof that a weak signed affine assignment for the eleven rules has
equal constants on the two sides of every rule, in every dimension: the
setting and the value of a numeral, the passage to a natural weighted
automaton at the price of the binary length, the two comparisons of
L1202 and the estimates of L1205 with that price carried through, the
integer segments with a tunable gain of length, and the contradiction.
Then three direct proofs by finite orbit segments in dimensions two,
three and four, the controls, and what the argument uses.

[[theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/evidence/_index|evidence/]]: Exact checks of the finite facts of the proof: the numeral system and
its derivations, the orbit segments and rule counts of the three direct
proofs, the matrix tests of dimension four on every support, the packet
of section 4, the examples and the three control systems, and a search
of two small boxes by a solver.

***

## Statement

**The system.** `T(n) = n/2` for even n and `T(n) = (3n + 1)/2` for odd
n, on the positive integers. The symbols are `L, R, f, t, 0, 1, 2`. The
binary numeral of n is `L w R`, where w lists the binary digits of n
below its leading one, with f for 0 and t for 1. The eleven rules are

- six carries, `f0 -> 0f`, `f1 -> 0t`, `f2 -> 1f`, `t0 -> 1t`,
  `t1 -> 2f`, `t2 -> 2t`;
- three leading rules, `L0 -> Lt`, `L1 -> Lff`, `L2 -> Lft`;
- two dynamic rules, `fR -> R` and `tR -> 2R`.

One step of T on `n >= 2` is a derivation from the numeral of n to that
of `T(n)` with exactly one dynamic rule.

**Assignments.** For an integer `d >= 1`, an assignment gives each
symbol s a map of `Z x N^(d-1)`, with `N = {0, 1, 2, ...}`:

    (x, y) -> (x + l_s y + c_s, M_s y + v_s).

The row `l_s`, the matrix `M_s` and the vector `v_s` have entries in N,
and the constant `c_s` is an integer. A string acts by composing the
maps of its symbols, the first symbol first; its map has the same form.
The assignment is **weak** when, for each rule, every entry of the row,
the matrix and the vector of the left side is at least that of the right
side, and so is the constant.

**Claim.** For every `d >= 1` and every weak assignment, the constants
of the two sides of every rule are equal. No bound is put on the entries
or on the constants.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim.

**Two proofs, of different standing.**

- **Every dimension** (sections 1 to 6 of the [proof page](_proof.md)).
  This argument uses the written proofs of three claims of the corpus,
  each author-recorded at tier 0, and uses two of them otherwise than
  their statements allow:
  - [[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_index|L1202 bounds a natural weighted automaton whose value does not rise on guarded steps]].
    The value built here can rise, by a multiple of the gain in binary
    length. The proof goes through L1202's own proof and carries that
    term through its two comparisons of values.
  - [[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_index|L1205 compares such a value at the two ends of selected segments]].
    The proof uses the path expansion and the estimates inside L1205's
    proof, which come before its use of descent, and then its own
    segments in place of L1205's.
  - [[theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_index|L5354 makes the high binary digits of a parity residue uniform for biased parities]],
    used as stated. L5354 has a Lean proof.
- **Dimensions two, three and four** (sections 7, 8 and 9). These use
  no claim: each is a short argument on the powers of the matrix of the
  digit 0 and two or three explicit orbit segments. The
  [evidence](evidence/_index.md) replays every segment, every count of
  rule uses, and the matrix tests of dimension four on all 512 supports.

**On record.** One adversarial reading of the whole argument, made on
2026-12-01 by gpt-6.2-astra, the model that wrote the proof, in a fresh
session charged to break it. Its verdict was that the argument stands.
It read the two comparisons inside L1202's proof, the part of L1205's
proof before its use of descent, and the fixed-prefix clause of L5354,
and it rebuilt the finite checks with its own programs. Its repairs are
applied on the proof page: the reading of estimate (2) as a statement
about selected segments, the remark that the shifted value need not be
weak, and the case heading of section 7. That reading is not a filed
review, so it gives no tier.

**Derived again for this card:** the Setting of the proof page, the
example after inequality (1), and the three direct proofs. **Read once
and not derived again:** sections 2 to 6. A reader who needs the claim
in dimension five or more as a premise should treat sections 2 to 6, and
the proofs of L1202 and L1205 behind them, as unverified and commission
a review.

**What it says.** A signed loop certificate was a finite object that
would have excluded every cycle of T other than `{1, 2}`: an assignment
that is weak on the eleven rules and whose first coordinate falls
strictly at `tR -> 2R` at every state, which for a weak assignment
means a larger constant on the left side. Along a cycle the first
coordinate of the numeral would never rise and would fall at each odd
step. The claim
says that no such object exists, in any dimension: a weak assignment is
flat on every rule in its constant. The reason is arithmetic. The
assignment is turned into a weighted automaton over the natural
numbers, at the price of a term proportional to the binary length, and
integer segments are built on which the length grows as slowly as one
likes while every rule is used a fixed share of the time.

**Relation to the corpus and to print.**

- [[theory/models_computation/non_well_founded_loop_exclusion/L5358_prefix_monotone_potential_obstruction/_index|L5358 excludes the case in which appending a binary digit never lowers the value]].
  A negative constant, or a right marker that reads the second
  coordinate, escapes L5358; this claim covers both.
- [[theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/_index|L5355 excludes max-plus automata with a uniform drop]].
  It covers assignments whose natural coordinates take finitely many
  values on numerals. This claim does not use it.
- [[theory/models_computation/weak_proper_interpretations/L5301_natural_weak_properness_obstruction/_index|L5301 excludes weak values over the naturals that grow along numerals]],
  assuming L1202 and sections 7 to 10 of the proof of L1205. The
  argument here has the same inputs and a different conclusion: no
  rule is strict, with no growth condition.
- [[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_index|L13508 concerns two pairs of blocks with other dynamic rules]].
  It does not give this claim.
- [[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu, Aaronson and Heule (2021)]]
  introduced the system; their Theorem 3.8 excludes natural matrix
  interpretations that are weak on a unary system of Zantema and strict
  on one rule.
- [[../library/nashida_2026_arctic_interpretation_barriers/_index|An unrefereed preprint of Nashida (2026)]]
  is the nearest statement the reading found: its Theorem 9.2 excludes a
  strict rule on the same system when every entry and constant is
  natural. Signed constants fall outside it. The reading's account of
  that preprint was not checked for this card.

**What must not be concluded.**

- **Nothing about cycles.** The non-existence of a certificate of this
  form does not bear on whether T has a cycle other than `{1, 2}`.
- **Nothing about other formats.** Negative entries off the first row,
  entries that are not integers, another coefficient on the first
  coordinate, and max-plus arithmetic are not covered.
- **Nothing about strictness on reached states only.** The claim
  concerns the constants. An assignment with equal constants whose
  rows differ is strict only where the natural coordinates are
  positive; whether one exists that is strict at every state reached
  from a numeral is another question, which
  [[theory/models_computation/non_well_founded_loop_exclusion/L5360_two_coordinate_nonnegative_certificate_obstruction/_index|L5360 answers in dimensions one and two for real matrices]].
- **Nothing about weak values that grow.** A value that is weak on the
  rules and tends to infinity along numerals is another object;
  [[theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/_index|L13518 excludes one format of it through dimension three]].
- **No bound on where a candidate fails.** The proof produces a
  violating segment for each candidate and does not bound its length.

**How to verify.** Read the Setting and sections 7 to 9 of the
[proof page](_proof.md), which are self-contained. Sections 1 to 6 need
the proof pages of L1202 and L1205 at hand. Then rerun the evidence
from the repository root:

    uv run --no-sync python \
      wiki/theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/evidence/main.py

## Roadmap

The certificate format of this claim is closed. An explicit bound, in
the size of a candidate, for the least integer at which it fails is not
known; the proof gives none.
