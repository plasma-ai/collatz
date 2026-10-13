---
name: research/g2_divergence/div/supercritical_count_escape_l581/leads/anchored_cost_sign_separation
desc: |
  Lead (sign audit): at finite-depth late anchors the anchored cost
  Z asks the same 2-adic question on both lanes with opposite
  targets — Z+ = 0 iff 3^{O_a} = -1 mod 2^{d_a} (impossible at
  depth >= 3: -1 is not in <3>), while the mirror's Z- = 0 iff
  3^{O_a} = +1 (the group identity, generic). The Z-FLOOR is
  plus-only by a proved group fact; the diagonal exposure statement
  is sign-blind — it walls routes but cannot by itself supply the
  sign distinction a kill consuming L321's plus-only obstruction
  needs.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-30T11:35:00Z
updated: 2026-10-08T01:55:27Z
---

# research/g2_divergence/div/supercritical_count_escape_l581/leads/anchored_cost_sign_separation

[[research/g2_divergence/div/supercritical_count_escape_l581/leads/_index|..]]

[[research/g2_divergence/div/supercritical_count_escape_l581/leads/anchored_cost_sign_separation/evidence/_index|evidence/]]: Two-lane census at the pinned range (seeds to 4001, 48 steps; the
mirror census skips the fixed point seed 1, whose mirror depth is
infinite): on the plus lane zero deep (d >= 3) zero-cost late
cells with zero identity/run failures; on the mirror lane
thousands of zero-cost deep cells, every one at
3^{O_a} = +1 mod 2^{d_a}; the group certificate (-1 never in <3>
mod 2^d, 3 <= d <= 12; +1 always); the exceptionless depth-3
parity mechanism in both directions. Standard library only.

***

**Lead, tier 0 (author-recorded page); a component sign-audit and a
negative result about one currency.** It asserts no divergence kill,
proves nothing about L528, and identifies no separator beyond naming which
side of [[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]]'s
asymmetry each currency sits on.

## Vocabulary (imported, cited, not re-proved)

Plus lane: T(x) = (3x+1)/2 on odd x, x/2 on even; germ depth
d_a = v_2(x_a + 1). Mirror lane: (3x-1)/2 with mirror depth
v_2(x_a - 1). On both lanes w_j is the parity word,
O_a = sum_{j<a} w_j, u_a = 3^{-O_a} in Z_2, the affine channel
2^a x_a = 3^{O_a} n +/- c_a
([[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]](P3),
tier 0), the anchored predictor q_a = n + 2^a z_a with z_a = -u_a x_a,
and the anchored cost Z[a, a+d_a) = the Hamming defect of q_a's bits
against the word over the descending run. Carriers:
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1) (tier 0) for
the realizer-residue identification,
[[theory/wall/wallb/d1/L265_run_ledger/_index|L265]] Lemma RL1 (depth-run law, tier 0),
[[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_index|L334]]
Lemma DL-2 (tier 0) with its twin clause, and the elementary index-2
structure of <3> in (Z/2^d)^*.

## Statement (the separation)

For every n and every a >= bitlen(n) with d_a < ∞ — the finite-depth
hypothesis is load-bearing: on the mirror lane it excludes exactly the
fixed point x_a = 1, where d_a = v_2(0) = +∞ and neither the
length-d_a run nor the modulus 2^{d_a} is defined (the census leg
skips that orbit; see the verification record) — on each lane: the
descending run
is all-odd of length exactly d_a (RL1; RL1's argument with DL-2's twin
clause on the mirror), n < 2^a gives bit_{a+s}(q_a) = bit_s(z_a) for
s < d_a, and the lane enters only through x_a's own form:

- plus: x_a = 2^{d_a} m - 1, so z_a = +u_a mod 2^{d_a};
- mirror: x_a = 2^{d_a} m + 1, so z_a = -u_a mod 2^{d_a}.

Hence Z+ = d_a - popcount(u_a mod 2^{d_a}) and
Z- = d_a - popcount(-u_a mod 2^{d_a}) — the same expression at +u_a
and -u_a — and

> Z+ = 0 iff 3^{O_a} = -1 (mod 2^{d_a});
> Z- = 0 iff 3^{O_a} = +1 (mod 2^{d_a}).

For d >= 3, <3> mod 8 = {1, 3} and -1 = 7 mod 8, so -1 is never in <3>
mod 2^d and **Z+ >= 1 unconditionally at depth >= 3**. But +1 is the
group identity, so **Z- = 0 at every mirror anchor with O_a divisible
by ord(3, 2^{d_a})** — at depth exactly 3 that is every even O_a. The
plus floor is free; the mirror floor collapses — for that reason alone.

## Consequence for the currency space

| statement | currency | total budget | sign character |
|---|---|---|---|
| diagonal exposure (EXPOSURE-INERT) | diagonal | popcount(n), bounded | sign-blind: e_N = bit_N(n) holds verbatim on the mirror |
| Z-FLOOR (Z+ >= 1 per deep run) | anchored | unbounded exactly on orbits with infinitely many deep anchors (no inventory theorem here) | sign-sensitive, by the separation above |

Two rulings, scoped: (1) the sign-blind half is the half that walls
BW-EXPOSE — legitimate, a negative result may be sign-blind — and a
statement true verbatim on 3n-1 cannot BY ITSELF supply the sign
distinction, so it can never alone consume L321's plus-only
obstruction; it may still ride in a kill as a component beside a
sign-sensitive premise (the interpreted-c fence of
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]: a sign-blind
arithmetic theorem may attach through an oriented diagram conjunct),
so no categorical component ban follows; (2) the sign-sensitive half
is the one with a per-deep-cell floor — its total budget is unbounded
exactly on orbits with infinitely many deep anchors, an inventory
nothing here proves — so Z+ is the currency of the two that CAN carry
a reactivation of the insurance program on
[[research/g2_divergence/div/supercritical_count_escape_l581/doors/h2_cap_div/_index|h2_cap_div]],
with a PROVED reason why it is plus-only rather than an assumption
that it is — not a proved necessity that every reactivation build on
it. The weight duty (the currency
must not be a reparametrization of the occupancy obligation) is
recorded on that door beside this note.

## What is NOT claimed

No divergence kill; no progress on PF-H2-minus or L528; no claim that
the mirror's divergence-only FLOOR analog is true or false; no claim
that Z+ >= 1 per deep run funds anything (the finite-word fence and its
LATE-PHASE-COMPLETION gap are untouched). The separators L260
(tier 0), L261 (tier 0) and L321 (tier 0) remain the obstacle to be met.

## Verification record

Adjudicated **refuted-as-stated** on the report of an independent
fresh-context verification (report of 2026-07-30), jointly with
[[research/g2_divergence/div/supercritical_count_escape_l581/leads/diagonal_exposure_wall/_index|diagonal_exposure_wall]];
this page is repaired to the surviving core. Defects found here:

- the separation quantified over every late anchor on both lanes
  without a finite-depth hypothesis, and is undefined at the mirror
  fixed point x = 1 (d_a = v_2(0) = +∞), which the census leg
  silently skips — the Statement carries the hypothesis;
- the currency table's unqualified "unbounded" total-budget entry
  omitted the required infinite deep-anchor inventory — re-scoped
  above;
- the categorical rulings ("can never be a component of any KILL";
  "any reactivation must build on Z+") over-entailed: sign-blindness
  bars a statement from supplying the sign distinction ALONE, not
  from joining a kill beside a sign-sensitive premise (L146's
  interpreted-c fence), and the currency comparison proves no
  necessity — re-scoped above.

Survives: both signed cost formulas and both iff statements at
finite-depth late anchors; the group asymmetry (-1 not in <3> mod 2^d
for d >= 3, +1 the identity); the exceptionless plus floor at depth
>= 3; the depth-3 even-O_a mirror criterion in both directions; and
both finite censuses on their finite-depth domain. Both frozen
evidence legs reran byte-identically for the verifier.
