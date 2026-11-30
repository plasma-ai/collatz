---
name: theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/evidence
desc: |
  Exact checks for the obstruction to a first certificate stage on two
  block pairs: the rules as maps, the actual segments, the rational
  pullbacks and their window counts, the packet translations and the
  interval energy, every interpretation in dimension one with entries
  up to 4, a solver search in dimension two with the smallest entries,
  a contracting control, and the disjoint residue sets of the
  arithmetic form.
tags: []
sources: []
created: 2026-11-30T17:57:36Z
updated: 2026-11-30T18:09:09Z
---

# theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/evidence

[[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_index|..]]

[[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/evidence/main.py

The full run takes under a minute. `--quick` enumerates entries up to 2
in place of 4, runs fewer solver searches, and shortens two loops; it
takes a few seconds. Exit status 0 means every check
passed.

All arithmetic is exact: integers, fractions, and integer arrays for
the enumeration.

**What the checks can and cannot show.** The claim is about every
dimension, and its proof compares growth rates along families of
segments. No finite computation checks that comparison. The checks do
two other things. They confirm the arithmetic that the proof takes as
input, so a wrong constant, residue, denominator, order or valuation
would fail here. And they test the claim itself where it can be
enumerated: in dimension one with entries up to 4, and in dimension
two with the smallest entries. A counterexample there would refute the
claim; none exists. The counts of weak interpretations are pinned, so a
change in the reading of the definitions would show.

**What is checked.** Section names are those of the
[proof page](../_proof.md).

1. **Section 0.** Both sides of each transport are the same affine map
   of the value. Each block rule is its stated map on its residue
   class. For every start below a bound, the rewritten numeral
   normalizes under the transports alone to the numeral of the image.
   The first pair is the pair of parity blocks `110`, `101` in the
   coordinate `g = (x + 5)/2`, and the second is the pair `1101110`,
   `1110110` in the native coordinate.
2. **Sections A5 and C1.** For every word of at most 6 blocks and for
   random words of 10, 25 and 60 blocks: the bounds on C, r and c hold;
   every lift `r + Q^N t` tried follows the word step by step and ends
   at `c + a^N t`; and for words of 1 and 2 blocks no other residue
   follows the word.
3. **Section A4.** For every prefix of at most 7 blocks ending in the
   opposite letter, the pullback of the fixed point is `-A/9^J` with
   the stated A, lies strictly between -1 and 0, has A prime to 3, and
   its residue follows the prefix and then the constant tail. The order
   of 2 modulo `9^J` is `2 * 3^(2J-1)` for `J <= 8`. For `J = 3` and
   `J = 4` the numbers `h_j` run through every unit once in a period,
   give the top bits of the padded residue, and meet each cell of up to
   6 bits within 2 of the mean.
4. **Section C2.** The fixed points are `-b_i/115`. For every prefix of
   at most 4 blocks ending in the opposite letter the pullback has
   denominator `115 * 3^(5J-2)` in lowest terms and lies strictly
   between -3 and -2. The orders of 2 modulo 5, 23 and 115 are 4, 11
   and 44, and 3 divides `2^44 - 1` exactly once. For `J = 1` and
   `J = 2` the numbers `h_l` are units in `(0, D)`, satisfy
   `floor(2^l h_l / D) = r_l + 2`, give the top bits for `l >= H + 7`,
   fill one residue class modulo 345 on each index class modulo 44, and
   meet each cell of up to 6 bits within 1 of the mean.
5. **Sections B4 and C4.** One changed letter translates the residue by
   the stated amount, of 2-adic valuation `3l` in the first system and
   `7l + 2` in the second. The valuations of `9^(2^t) - 1` and of
   `243^(2^(t+1)) - 1` are `t + 3`. For three coins of valuations 1, 3
   and 5 modulo `2^12`, the mean interval energy over the 512
   multipliers that are 1 modulo 8 is exactly
   `2^(-I) (l_0 - l_0^2/n_0) = 110`, with a translation that depends on
   the multiplier; and the passage from intervals to cells holds for
   each multiplier at two values of the free parameter.
6. **The claim in dimension one.** Every interpretation with entries
   from 0 to 4 over the naturals (`25^7` of them) and with entries
   bottom or 0 to 4 over the arctic semiring (`35^7`) is enumerated,
   for both systems. The interpretations weak on all eleven rules
   number 23598200 and 26594280 over the naturals and 91417051 and
   106790038 over the arctic semiring, and none is strict on a block
   rule.
7. **A control.** For the contracting pair `fffR -> 0R`, `tttR -> 2R`,
   which is `8u -> 3u` and `8u + 7 -> 3u + 2`, the same enumeration
   finds 2820 natural and 4105558 arctic interpretations that are weak
   on all rules and strict on both block rules. So the enumeration
   finds certificates where they exist.
8. **The claim in dimension two, smallest entries.** A solver finds no
   weak interpretation strict on a block rule over the naturals with
   entries 0 and 1, for both systems, and none over the arctic
   semiring with entries bottom, 0 and 1 for the first system. It finds
   one for the contracting control in each semiring. It also finds one,
   with entries up to 2, for the first system with either one of its
   two block rules removed (over the naturals for each rule, over the
   arctic semiring for the first rule): the claim needs both rules.
9. **The arithmetic form.** For the first system in the native
   coordinate, with the maps `(9x + 5)/8` and `(9x + 7)/8`, and for the
   second system: for every `j <= 14`, no end of a word of j blocks is
   congruent modulo `Q^j` to the least start of a word of j blocks; and
   the least positive start of 2j blocks exceeds `Q^j` for `j <= 7`.
   For the first system that least start is 3711083, 11090041 and
   11090041 at `j = 5, 6, 7`, which is 113, 42 and 5 times `Q^j`.
   This is the statement left open on
   [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin|the research page]],
   checked at small j. It is not part of the claim.

The four counts of check 6 agree with the counts that the adversarial
reading named on the claim card reported from its own enumeration.
