---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/completion_fiber_escape_bound
desc: |
  An elementary completion-side fiber bound via (4/3)-orbit escape,
  with its literal form refuted and its corrected form verified: the
  boundary-free estimate sum ||r_i/L||^2 >= s/(154 log2 L) is FALSE
  at (L, j, s) = (29, 1, 1) (left side 1/841 < 1/770), while the
  endpoint-corrected block form sum >= floor(s/B_L)/64 with
  B_L = 1 + min{t : 8*4^t >= L*3^t} survived 42,666,624 exact rows
  (all odd 3-free L <= 2000, all j, s <= 64). Two gaps bar any
  corner conclusion: the fixed-weight k-section decomposition is
  unfilled, and triangle summation needs 32 b(b-1) >= s, i.e.
  modulus bit-length below 1,938,807,116 at the corner's full
  dimension -- an uncovered large-modulus regime beginning near
  crossing 2.77e8 at the measured ~7 lcm bits per crossing. Tier 0.
tags: []
sources: []
status: open
created: 2026-08-01T01:40:00Z
updated: 2026-08-01T01:47:30Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/completion_fiber_escape_bound

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/completion_fiber_escape_bound/evidence/_index|evidence/]]: escape_probe.py: the exact battery (--max-modulus 2000 --max-s 64
--fiber-max-modulus 2000) -- the (29,1,1) refutation of the literal
estimate, zero failures of the corrected block form on 42,666,624
rows, and true fixed-weight fiber ratios at (8,4), (12,6), (16,8),
(18,9). scale_audit.py: the corner arithmetic for the large-modulus
regime bound (b >= 1,938,807,116). scale_audit.md: the audit prose.
Integer-only; both scripts exit 0 from this location.

***

**Standing: author-recorded, tier 0.** A candidate elementary mechanism
for the completion-side multiplicity half of the corner door's open
decay lemma, filed with its refuted crude form, its verified corrected
form, and its two named gaps.

## The mechanism and its corrected form

For odd 3-free L, the fiber generating function factors along disjoint
position-pairs with multipliers v_i on the (4/3)-orbit mod L. If every
normalized residual on a stretch stays below 1/8, the integer recurrence
3 r_{i+1} = 4 r_i holds exactly, so the residual grows by 4/3 per step
and escapes within log_{4/3} L steps: every window of B_L consecutive
pairs, B_L = 1 + min{t : 8*4^t >= L*3^t}, contains one pair with
||j v_i / L|| >= 1/8. The corrected consequence

    sum_{i < s} ||j v_i / L||^2  >=  floor(s / B_L) / 64

held with zero failures on all 42,666,624 exact rows (odd 3-free
L <= 2000, every 1 <= j < L, every s <= 64). The literal boundary-free
form without the floor -- s/(154 log2 L) -- is false at
(L, j, s) = (29, 1, 1): the left side is 1/841, strictly below
1/770 = 1/(154 * bitlen(29)). The strongest one-step witness recorded is
(1999, 1, 1).

## The two gaps, exactly

(i) The k-section: the cube-coordinate factorization lives on the free
tail set; restriction to fixed ones-count fibers is the unfilled bridge.
Measured fixed-weight fiber ratios at (a,k) = (12,6) reach
max/(mean) = 7048/924 at L = 881 and 117451/48620 at (18,9), L = 1753 --
finite but nonuniform at toy scale, deciding nothing about a corner
constant in either direction. (ii) The large-modulus regime: converting
the block bound into a nonprincipal-character kill by triangle summation
needs floor(s/B_L)/32 >= log(L-1); for L = 2^b - 1 with b >= 18 one has
B_L > 2b, so the guaranteed exponent falls below s/(64b) against a
required (b-1)/2 -- solvable only for bit-lengths b with
32 b(b-1) >= s, i.e. b >= 1,938,807,116 at the corner's full pair
budget. Realized moving-lcm sizes below that escape the argument only in
the early-crossing regime (~first 2.77e8 crossings at the measured ~7
lcm bits per crossing); no hypothesis of the decay lemma caps every
realized modulus there.

## Status and sharpening

The bound is a magnitude (upper-multiplicity) sublemma: sign-independent
and twin-safe by construction; the +1 enters only downstream through the
realized modulus and signed target. Sharpening: fill the k-section
bridge, and replace triangle summation in the large-modulus regime
(moment or bilinear assembly instead of per-character bounds). The
literal boundary-free form is dead and stays dead; only the corrected
block mechanism is live.
