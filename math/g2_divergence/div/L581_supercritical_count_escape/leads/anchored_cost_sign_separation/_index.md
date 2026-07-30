---
name: g2_divergence/div/L581_supercritical_count_escape/leads/anchored_cost_sign_separation
desc: |
  Lead (sign audit): the anchored cost Z asks the same 2-adic
  question on both lanes with opposite targets — Z+ = 0 iff
  3^{O_a} = -1 mod 2^{d_a} (impossible at depth >= 3, since -1 is
  not in <3>), while the mirror's Z- = 0 iff 3^{O_a} = +1 (the group
  identity, generic). So the Z-FLOOR is plus-only by a proved group
  fact, and the diagonal exposure statement is sign-blind (holds
  verbatim on 3n-1) — it can wall routes but never join a kill that
  must consume L321's plus-only obstruction.
tags: []
sources: []
status: open
created: 2026-07-30T11:35:00Z
updated: 2026-07-30T11:48:33Z
---

# g2_divergence/div/L581_supercritical_count_escape/leads/anchored_cost_sign_separation

[[g2_divergence/div/L581_supercritical_count_escape/leads/_index|..]]

[[g2_divergence/div/L581_supercritical_count_escape/leads/anchored_cost_sign_separation/evidence/_index|evidence/]]: Two-lane census at the pinned range (seeds to 4001, 48 steps): on
the plus lane zero deep (d >= 3) zero-cost late cells with zero
identity/run failures; on the mirror lane thousands of zero-cost
deep cells, every one at 3^{O_a} = +1 mod 2^{d_a}; the group
certificate (-1 never in <3> mod 2^d, 3 <= d <= 12; +1 always);
the exceptionless depth-3 parity mechanism in both directions.
Standard library only.

***

**Lead, tier 0 (author-recorded page); a component sign-audit and a
negative result about one currency.** It asserts no divergence kill,
proves nothing about L528, and prices no separator beyond naming which
side of [[wall/strips/L321_twin_strip_finiteness/_index|L321]]'s
asymmetry each currency sits on.

## Vocabulary (imported, cited, not re-proved)

Plus lane: T(x) = (3x+1)/2 on odd x, x/2 on even; germ depth
d_a = v_2(x_a + 1). Mirror lane: (3x-1)/2 with mirror depth
v_2(x_a - 1). On both lanes w_j is the parity word,
O_a = sum_{j<a} w_j, u_a = 3^{-O_a} in Z_2, the affine channel
2^a x_a = 3^{O_a} n +/- c_a
([[wall/sign_datum/L146_additive_sign_datum/_index|L146]](P3),
tier 1), the anchored predictor q_a = n + 2^a z_a with z_a = -u_a x_a,
and the anchored cost Z[a, a+d_a) = the Hamming defect of q_a's bits
against the word over the descending run. Carriers:
[[wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1) (tier 2) for
the realizer-residue identification,
[[wall/wallb/d1/L265_run_ledger/_index|L265]] Lemma RL1 (depth-run law),
L334 Lemma DL-2 with its twin clause, and the elementary index-2
structure of <3> in (Z/2^d)^*.

## Statement (the separation)

For every n and every a >= bitlen(n), on each lane: the descending run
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
| Z-FLOOR (Z+ >= 1 per deep run) | anchored | unbounded | sign-sensitive, by the separation above |

Two rulings: (1) the sign-blind half is the half that walls BW-EXPOSE —
legitimate, a negative result may be sign-blind, but a statement true
verbatim on 3n-1 can never be a component of any KILL, since it cannot
consume L321's plus-only obstruction; (2) the sign-sensitive half is
the half with unbounded budget, so any reactivation of the insurance
program on
[[g2_divergence/div/L581_supercritical_count_escape/doors/h2_cap_div/_index|h2_cap_div]]
must build on Z+, and it now has a PROVED reason why Z+ is plus-only
rather than an assumption that it is. The weight duty (the currency
must not be a reparametrization of the occupancy obligation) is
recorded on that door beside this note.

## What is NOT claimed

No divergence kill; no progress on PF-H2-minus or L528; no claim that
the mirror's divergence-only FLOOR analogue is true or false; no claim
that Z+ >= 1 per deep run funds anything (the finite-word fence and its
LATE-PHASE-COMPLETION gap are untouched). The separators L260/L261
(tier 2) and L321 (tier 1) remain the price.
