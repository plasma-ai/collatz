---
name: research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/ess_uniform_count
desc: |
  Open lead: L580(b)'s endpoint-only bridge identity normalizes to an
  ESS equation of rank at most 2W+1 whose exponent word is
  recoverable from the normalized tuple, so the imported QUALITATIVE
  finiteness is replaceable by ESS Theorem 1.1's coefficient-uniform
  COUNT -- an explicit closed-form bound on the number of bounded-bank
  anchor pairs on any divergent orbit. Counts, does not locate:
  heights, moving banks, and pd transfer stay open. Tier-0; candidate
  proof that one independent pass failed to refute; minted as L612.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T04:52:24Z
updated: 2026-10-07T20:58:00Z
---

# research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/ess_uniform_count

[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/_index|..]]

[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/ess_uniform_count/evidence/_index|evidence/]]: The preserved fresh-context reproduction leg from the lead's
independent verification pass: 5,000 real parity-run chains for
each W = 1..4 (20,000 total), bridge/nondegeneracy/recovery
checks, the exponent lattice compiled independently with symbolic
ranks 3,5,7,9, constant-offset and bridge-sign mutations rejected,
and the exact sentinel — under an exit-determining wrapper with a
two-mutation scratch-copy audit.

***

The posed count is minted as
[[theory/g1_tower/L612_low_low_hop_census/_index|L612]] (the five-step assembly
written out, both nondegeneracy pullback directions proved, window-density
and return-gap displays included), on the import row
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]]; L612
stands proved, tier 0, as repaired, stated as an explicit conditional on
L580(b) and L611, with its post-repair re-verification open.

**Status: open (probed).** Tier 0; **candidate proof that an
independent fresh-context verification pass failed to refute,
conditional on L580(b)'s endpoint-only bridge identity,
nondegeneracy, and recovery** — a candidate verdict, not a tier
move; L580 remains the named condition, consumed at the tier the
live ledger row carries. A disjoint checker
generated real parity-run chains, checked
bridge/nondegeneracy/recovery, compiled the exponent lattice
independently, and obtained ranks 3, 5, 7, 9 for W = 1, 2, 3, 4. The
reproduction leg is preserved at `evidence/`, the verifier's
implementation unchanged apart from the name of its pass sentinel (the
wrapper adds fixed bounds, output read-back, and exit-determining
aggregate checks). Author-side assessment: the normalization (steps 1–2), the
nondegeneracy transfer (step 3, riding L580's parity/valuation
exclusion), and the word recovery (step 4) were walked and hold at
the stated rung; the counts-not-locates fence and the
astronomical-constant honesty are exactly right; that steps 3–4
discharge L528 ess_rider's two standing obligations for this object
shape is a fact for that lead's page to weigh, not this one.
Independent whole-statement verification of this lead remains open.

**The statement.** With `B_W = exp((6(2W+1))^(3(2W+1))·(2W+2))`, for all
integers `M, K >= 1` every divergent positive `T`-orbit carries at most

    ceil(M/2)^2 · sum_{W=1..K} B_W

ordered anchor pairs separated by at most `K` consecutive hops with both
endpoint mantissas at most `M`. For adjacent hops the per-ordered-endpoint
bound is `B_1 = exp(4·18^9)`.

**Why it is not a restatement of L580(b).** L580's imported theorem is
carried explicitly as *"qualitative finiteness only, NO effectivity
available"*, and clause (d) states the ineffectivity loud. This lead swaps
the import: Evertse–Schlickewei–Schmidt (Annals 155 (2002), Theorem 1.1) is
**coefficient-uniform** — for a subgroup of rank `r` the number of
nondegenerate solutions of `a_1x_1 + ... + a_nx_n = 1` is at most
`exp((6n)^(3n)(r+1))`, whatever the coefficients. What has to be established
corpus-side is that L580's object is such an instance, and that is the
lead's content:

1. Dividing L580(b)'s `2W+2`-term endpoint-only identity by the nonzero term
   `m_0·3^(D_0)` gives `a_1x_1 + ... + a_nx_n = 1` with `n = 2W+1` and fixed
   coefficients `m_W/m_0`, `1/m_0`, `−1/m_0`.
2. Every exponent in the resulting coordinates is a Z-linear form with no
   constant term in the `2W+1` free word parameters
   `(d_0,...,d_W,g_0,...,g_{W−1})`, so word ↦ tuple is a group homomorphism
   from `Z^(2W+1)` and its image has rank at most `2W+1`.
3. Nondegeneracy transfers: a vanishing subsum of the normalized left side
   pulls back to a *proper* vanishing subsum of L580's `2W+2` terms, which
   L580's parity/strict-valuation argument excludes.
4. L580's term-ratio recovery is injective on words —
   `x_{i,−}/x_{i,+} = 2^(g_i)`, `x_{i+1,+}/x_{i,−} = (2/3)^(d_{i+1})`,
   `x_{0,+} = 3^(−d_0)`, `x_*/x_{W−1,−} = 2^(d_W)` — so counting tuples
   counts words.
5. A word plus `m_0` fixes the source anchor `2^(d_0)·m_0 − 1`, and
   [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29(i)]] allows one
   visit; summing over the `ceil(M/2)` odd mantissas per endpoint and over
   `W <= K` gives the displayed bound.

**Adjacent ground, cited so this is not read as re-walking it.** The
coefficient-uniformity itself is already recorded, on a different object, at
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/ess_rider/_index|L528's
ess_rider]], whose three standing obligations are the seam, an injectivity
lemma, and a vanishing-subsum classification — steps 4 and 3 above are those
two obligations discharged for L580's object, and they transfer to any
consumer of the same shape. Separately,
[[research/g0_cycles/real_relaxation_barrier_l5/doors/s_unit_subspace_recast/_index|L5's
walled s_unit_subspace_recast door]] records that Evertse-style counts
*"cannot reach emptiness"*. That wall stands and does not apply here: its
target is emptiness on the cycle side, while this lead's target is a
quantitative strengthening of a finiteness statement on the divergence side,
where a count is precisely the deliverable.

**The fence.** The count does not locate. There is no height bound on the
solutions, no last-occurrence, no exponent or source-anchor cutoff, and the
bound is per fixed `(M,K)`. The number is also astronomically large. The
sibling
[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/two_completion_bank_pinch/_index|two_completion_bank_pinch]]
lead is the complementary attack: it locates, but only on the `W = 1`
3-power-ratio slice.

**Sign story.** The `+1` is used, not bypassed: it is the positive Mersenne
carry `2^g − 1`, whose expansion creates L580's signed terms and the strict
2-adic ladder that makes the identity nondegenerate. A coefficient-free,
carry-free count would not be an instance of this argument at all.

**Bridge obligations (Tier 0; they inform, never support).** HEIGHT-CUTOFF
(bound the heights of the nondegenerate solutions uniformly in the endpoint
coefficients — ESS gives none; the `W = 1` first increment is executed on the
3-power-ratio slice by the sibling lead), MOVING-BANK, PD-TRANSFER.
