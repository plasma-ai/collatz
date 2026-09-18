---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/opposite_symbol_reciprocity_ladder
desc: |
  Open route: two-term-reducible closure demands force opposite
  Jacobi symbols J(u^k1 - 1 | Delta) = -J(u^k2 - 1 | Delta) at the
  positive parity class, evaluated factorization-free by the
  reciprocity ladder to conductors 3^k - 2^k; verified k = 1..305 at
  (306,485), rejecting 58.03% of the unit two-term lattice. The
  as-written corner evaluation is dead (one side needs ~1.03e20
  bits); the posed sub-problem is the compression bridge. Live
  target: two-term-reducible strata within m >= 92 words.
tags: []
sources: []
status: open
created: 2026-07-31T05:20:35Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/opposite_symbol_reciprocity_ladder

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

***

**Status: open.** Tier-0 throughout; tiers below are read live from
`collatz/lemmas.md`.

## The invariant and the ladder

At the positive parity class, a two-term-reducible closure demand
u^k1 + u^k2-type vanishing forces opposite Jacobi symbols:
J(u^k1 - 1 | Delta) = -J(u^k2 - 1 | Delta) in the unit case, with a
trichotomy closing the remaining horns — a nonunit term yields an
order floor violation (the factorization-free order floors: Delta |
2^t - 1 forces 2^t > Delta, so ord_Delta(2) > log2 Delta, and
ord(u) >= log2(Delta)/log2 3), and a degenerate gcd event exposes a
factor of Delta (which the corner ground banks as progress, not
failure). Evaluation is factorization-free through the reciprocity
ladder

    J(u^k - 1 | Delta) = J(-1|Delta) * J(3|Delta)^k * J(3^k - 2^k | Delta),

which moves the evaluation to conductors 3^k - 2^k. Exact
verification: the ladder identity agreed with direct full-modulus
values for all k = 1..305 at (306,485) and k = 1..40 at (41,65),
including 17 zero-symbol/gcd events; the necessary opposite-sign bit
rejected 31,506/54,290 = 58.03% of the (306,485) unit two-term
lattice.

## What died, and the posed sub-problem

The as-written corner evaluation is dead: one side of every corner
two-term split needs a conductor of at least
102,816,109,436,699,298,129 bits (~12.85 decimal exabytes), so the
proposed implementation is infeasible while the invariant stands —
the version died, not the idea. Posed sub-problem: **the compression
bridge** — a complement identity, a compressed special-form Jacobi
algorithm for conductors 3^k - 2^k (binary-quadratic reduction on the
exponent pair rather than the integer), or a stratum choice that
avoids two-sided evaluation. Landing buys a factorization-free parity
sieve — one exact bit per two-term-reducible stratum — on the m >= 92
words of the corner's closure congruence (the corner window's fourth
amendment pins the live range; door page authoritative; the m = 2
instance at the corner is already closed on the door's own ground).

## Reach, honestly carried

One bit per TWO-TERM-REDUCIBLE stratum is the ceiling: primitive
m >= 3 vanishing sums admit no symbol consequence at all — the
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/character_one_bit_ceiling/_index|one-bit
ceiling]] bounds every character instrument on this ground. The
route's value is therefore as a composable stratum-closer: the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/_index|small-order
strata sieve]]'s cyclotomic-degenerate branch routes exactly to
antipodal/two-term-reducible words (half-turn symmetry, factor
1 + T^(d/2)), which is this route's reach.

## End-to-end map (navigation only; lead language throughout)

1. HELD — L1 (tier 0) and L2 (tier 1), read live (scope: positive
   T-cycles and the cycle-equation stratum). The closure demand whose
   two-term-reducible strata the symbol law prices.
2. GAP — the stratum inventory lemma (owner: the L526 program). What must
   exist: a classification "every m >= 92 word is two-term-reducible,
   antipodal-degenerate, or primitive" with the primitive class
   characterized exactly (the sieve's half-turn witnesses say the
   middle class is nonempty and structured). What it delivers: the
   symbol law plus the sieve then cover everything but the primitive
   class by named instruments. First construction step: census the
   reducibility classes of m <= 4-block words at the toy cells.
3. GAP — the symbol law as a minted claim (owner: the L526 program).
   What must exist: the opposite-symbol trichotomy stated and proved
   as a ledger row; the k = 1..305 ladder verification is its
   evidence base. First construction step: the unit-case proof at one
   toy cell transcribed claim-shaped.
4. GAP — the compression bridge (owner: this route; the posed
   sub-problem above). What it delivers: corner-scale evaluability.
5. HELD — the factorization-free order floors (tier-0 recorded,
   box-elementary; a one-line size argument any consumer re-derives
   in place). Closes the nonunit horn of the trichotomy. The floors
   are sign-symmetric (they spend |Delta|); consumers spend the sign.

## Lens, twin, fences

Finite-completion face only; the size face enters via the
trichotomy's order floors. Sign-site: J(-1 | Delta) = -1 iff
Delta > 0 — the sign is SPENT at the parity class, and twin-checked:
at the negative twin (7,11) both real closures satisfy the
sign-adjusted general law (zero violations) and the positive-corner
specialization correctly does not transport. This answers the corner
ideation door's sign-symmetry fixture: the deciding bit reads
J(-1|Delta), not a covariant magnitude. L5/L118/L167 respected (exact
symbol arithmetic; no real relaxation, no local-profile inference,
no certificate consumption). Fixed-conductor fence respected: the
ladder names no divisor of Delta; its conductors 3^k - 2^k are
foreign moduli whose symbols are computed, not factored.
