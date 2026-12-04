---
name: theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction
desc: |
  For the two block pairs behind L9960 and L9400, written as rewriting
  rules beside the nine transports: no affine interpretation over the
  naturals or the arctic semiring, in any dimension and with any
  entries, that is weak on all eleven rules makes a block rule strict.
  So no certificate of this kind, in any number of stages, proves
  either exclusion. An author-recorded argument; the card says what was
  checked by program and what was read without being derived again.
tags: []
sources: []
id: L13508
statement: |
  Numerals are strings L s_1 ... s_n R over the letters f, t, 0, 1, 2,
  read from the left from the value 1: f sends v to 2v, t sends v to
  2v + 1 and the digit i sends v to 3v + i. The transports are the nine
  rules f0 -> 0f, f1 -> 0t, f2 -> 1f, t0 -> 1t, t1 -> 2f, t2 -> 2t,
  L0 -> Lt, L1 -> Lff, L2 -> Lft. The first pair of block rules is
  fffR -> 00R, tttR -> 22R; the second is tfttfttR -> 20111R,
  ftfftttR -> 02211R. Fix a dimension d >= 1 and a semiring K, either
  the naturals with sum and product or N with -infinity under maximum
  and sum (the arctic semiring). An interpretation gives each of the
  seven symbols a d x d matrix and an offset vector of length d over K;
  a string is interpreted by composing the affine maps of its symbols,
  the first symbol applied first. In the arctic case each symbol has a
  finite top-left matrix entry or a finite first offset. A rule
  l -> r is weak when every matrix entry and every offset of l is at
  least that of r. It is strict when it is weak and, over the naturals,
  the first offset of l exceeds that of r; over the arctic semiring,
  each of the d + 1 entries of the first row of l, the offset included,
  exceeds that of r or both are -infinity.
  Claim: for each of the two pairs, each K and each d, an
  interpretation that is weak on the nine transports and on both block
  rules of the pair is strict on neither block rule.
  [arithmetic: sum-product and max-plus; input: all canonical numerals]
status: proved
tier: 0
depends_on: ["L1201", "L1205", "L1209"]
created: 2026-11-30T17:57:36Z
updated: 2026-12-04T03:27:45Z
---

# theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_proof|_proof]]: The argument that no affine interpretation over the naturals or the
arctic semiring, weak on the nine transports and on both block rules,
makes a block rule strict, for the two-block classes of L9960 and
L9400: the setting, the arctic case, the natural case, and the second
class. An author-recorded argument that consumes lemmas from the
proofs of L1201, L1205 and L1209.

[[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/evidence/_index|evidence/]]: Exact checks for the obstruction to a first certificate stage on two
block pairs: the rules as maps, the actual segments, the rational
pullbacks and their window counts, the packet translations and the
interval energy, every interpretation in dimension one with entries
up to 4, a solver search in dimension two with the smallest entries,
a contracting control, and the disjoint residue sets of the
arithmetic form.

***

## Statement

**Numerals and rules.** A numeral is a string `L s_1 ... s_n R` over the
letters `f, t, 0, 1, 2`. It is read from the left from the value 1:
`f` sends v to `2v`, `t` sends v to `2v + 1`, and the digit i sends v
to `3v + i`. The nine **transports**

    f0 -> 0f   f1 -> 0t   f2 -> 1f   t0 -> 1t   t1 -> 2f   t2 -> 2t
    L0 -> Lt   L1 -> Lff  L2 -> Lft

keep the value and move ternary digits to the left until only `f` and
`t` remain. Two pairs of **block rules** act at the right end:

- the first pair, `fffR -> 00R` and `tttR -> 22R`, which are the maps
  `8u -> 9u` and `8u + 7 -> 9u + 8`;
- the second pair, `tfttfttR -> 20111R` and `ftfftttR -> 02211R`, which
  are the maps `128u + 91 -> 243u + 175` and `128u + 39 -> 243u + 76`.

**Interpretations.** Fix a dimension `d >= 1` and a semiring: the
naturals with sum and product, or the arctic semiring, which is the
naturals with `-infinity` under maximum and sum. An interpretation
gives each of the seven symbols a `d x d` matrix and an offset vector
over the semiring, that is, an affine map. A string is interpreted by
composing the maps of its symbols, the first symbol applied first. In
the arctic case each symbol must have a finite top-left matrix entry or
a finite first offset.

A rule `l -> r` is **weak** when every matrix entry and every offset
of l is at least the corresponding one of r. It is **strict** when it
is weak and, over the naturals, the first offset of l exceeds that of
r; over the arctic semiring, each of the `d + 1` entries of the first
row of l, the offset included, exceeds that of r or both are
`-infinity`.

**Claim.** For each of the two pairs, each of the two semirings and
each dimension: an interpretation that is weak on the nine transports
and on both block rules of the pair is strict on neither block rule.

## What it says

The first pair is the pair of parity blocks `110` and `101` of the
shortcut map in the coordinate `g = (x + 5)/2`, and the second is the
pair `1101110` and `1110110` in the native coordinate. So an infinite
run of the first system from a numeral is an orbit excluded by
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960, which is open]],
and one of the second is an orbit excluded by
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400, which is open]].

A weak interpretation that is strict on one block rule would be the
first stage of a termination certificate: every use of that rule would
lower a natural number that no other rule raises, so the rule could be
used only finitely often and could be deleted. The claim says that no
first stage exists, in either semiring, for either pair. A certificate
in several stages needs a first one, so no certificate of this kind
proves either exclusion, whatever the dimensions and however the
semiring changes between stages.

The reason is growth. Both pairs expand: a block multiplies by `9/8`
or by `243/128`. The proof builds, for every interpretation, actual
positive segments whose two ends have binary expansions with the same
leading and trailing words and controlled digits between, and compares
the value at the two ends. The value can then drop by far less than
one for each use of the block rule.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. The [proof page](_proof.md) holds
the argument as its author wrote it. It is condensed, and three of its
steps consume lemmas from inside other proofs of the corpus, all at
tier 0. What stands behind each part:

- **Checked by program** (the [evidence](evidence/_index.md)): the
  rules as maps of the value and the two readings as parity blocks;
  the residues, constants and bounds of the actual segments (sections
  A5 and C1), followed step by step; the pullbacks of the fixed points,
  their denominators and the orders of 2 that give the window counts
  (A4 and C2); the translations of the residue under one changed
  letter and their valuations, the interval energy and the passage
  from intervals to cells (B4 and C4); and the claim itself in
  dimension one, by enumerating every interpretation with entries up
  to 4 in both semirings.
- **Derived again by hand for this card:** section 0; the unit drop of
  section A1; the arithmetic of A4, A5 and C1, C2; the contradiction of
  A6 from the two bounds of A3 and the steering of A5; the energy
  identity and the passage from intervals to cells in B4.
- **Read once and not derived again:** the support group and the
  available components (A2); the two bounds from windows (A3); the
  steering of the source to a prescribed group element (A5); the
  comparison of exponential rates, the identity word and the light
  type (B1 to B3); the polynomial reader, its estimates and the final
  minimisation (B5 to B7); and the transfer of these to the second
  pair (C3 to C5).
- **On record:** one adversarial reading of the whole argument accepted
  it after one correction, to the order of two limits in section C3;
  the proof page has the corrected order. That reading is not a filed
  review, so it gives no tier.

A reader who needs the claim as a premise should treat the third item
as unverified and commission a review of the proof page with the three
consumed proofs.

**Dependency roles.**
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|The proof of L1201 supplies the minimum-rate lemma for max-plus digit matrices (its lemma C1) and the passage from interval energy to cells (its section D)]].
[[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_index|The proof of L1205 supplies the expansion of a natural reader with bounded internal products into ordered detours, and its four identities with their truncation estimates (its sections 2 to 5 and 9)]].
[[theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/_index|The proof of L1209 supplies the carry estimate for a forced output window (its section 2)]].
Those three claims are about another rewriting system. Only the named
lemmas are used, and their hypotheses are supplied for the two block
systems on the proof page. If one of those lemmas falls, this claim
falls with it.

## What must not be concluded

- **Neither exclusion.** L9960 and L9400 stay open. The claim removes
  one way to prove them and says nothing about whether they hold.
- **Not every certificate.** The claim covers interpretations by
  affine maps over the two semirings that are weak on all nine
  transports, with strictness as defined. It does not cover a
  certificate that drops or reorders transports, labels the letters
  by more context, uses another ordered algebra, or orients the
  system differently. *Reported, not verified by the corpus:* a
  search for a certificate in max-plus with negative entries, in
  min-plus, and with letters labelled by the value before them,
  found none in the ranges tried;
  [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin|the research page for the two block problems has the tables]].
- **Not one block alone.** The proof uses both blocks: it pulls a
  fixed point of one back through the other. With either block rule of
  the first pair removed, the evidence finds an interpretation in
  dimension two that is weak on the transports and strict on the rule
  that is left.
- **Not a contracting pair.** The proof uses that the common
  multiplier exceeds 1. The evidence has a contracting pair with
  certificates in dimension one.

**Relation to the corpus.**
[[theory/models_computation/guarded_mod8/L1207_natural_live_rule_removal_obstruction/_index|L1207]]
and
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201]]
are the same kind of obstruction for the guarded system with labels
modulo 16. This claim carries the method to two systems without
labels, where the arithmetic that the method needs has to be supplied
again: the windows of the residues come from rational pullbacks of a
fixed point, and the fresh digits from packets of blocks.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin|The research page on the block problem of L9400 says where the route through certificates stopped and what arithmetic statement is left]].

## How to verify

Read the [proof page](_proof.md) with the three consumed proofs open.
Then rerun the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/evidence/main.py

The checks cover the arithmetic of the proof and the claim in
dimension one. They do not replace the comparison of growth rates that
carries the proof in every dimension.

## Roadmap

No gap is known. The claim stands at tier 0 until an independent
review of the proof page, read together with the lemmas it consumes,
is filed. The first thing such a review should test is the third item
under Standing.
