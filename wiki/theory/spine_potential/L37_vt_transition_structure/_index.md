---
name: theory/spine_potential/L37_vt_transition_structure
desc: |
  L37 ((v,t)-transition structure): trailing-ones t is read off
  exactly t+1 low bits; the spine t >= 2 is deterministic (v = 1, t
  drops by one) precisely for maps with a - b = 2; branching lives
  only at t = 1, and each landing (v,t') is exactly one residue
  class mod 2^(v+t'+1), all realized, densities tiling the odds.
  Proved; map: Syr.
tags: []
sources: []
id: L37
statement: |
  For the Syracuse map Syr(n) = (an+b)/2^{v(n)}, v(n) = v2(an+b), on
  odd integers of either sign (a, b odd; Collatz case (3,1)), with
  t(m) = v2(m+1) for odd m != -1: (i) t(m) = t' iff m = 2^{t'} - 1
  (mod 2^{t'+1}) -- one reading class per value, map-free; (ii) if
  a - b = 2 then t(n) >= 2 implies v(n) = 1 and
  t(Syr(n)) = t(n) - 1, and this exact spine holds precisely for the
  maps with a - b = 2; (iii) for (3,1): t(n) = 1 iff n = 1 (mod 4)
  iff v(n) >= 2 -- branching only at t = 1; (iv) for any odd a, b
  and v, t' >= 1, { odd n : v(n) = v, t(Syr(n)) = t' } is exactly
  one residue class mod 2^{v+t'+1}, the solution of
  a n = 2^{v+t'} - 2^v - b (mod 2^{v+t'+1}); at v = 1 on (3,1) it is
  the reading class t(n) = t' + 1; (v) each landing class holds
  exactly 2^{K-(v+t'+1)} odd residues per period 2^K (K >= v+t'+1),
  the densities
  2^{-(v+t'+1)} sum to 1/2, and when a > 0 and a + b > 0 (as for
  (3,1)) the landing classes partition the positive odd integers
  exactly; for (3,1), over negative odds the exceptions are exactly
  -1 and its preimages -(2^v+1)/3, v odd. [map: Syr]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T12:04:02Z
updated: 2026-10-07T21:09:12Z
---

# theory/spine_potential/L37_vt_transition_structure

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L37_vt_transition_structure/_proof|_proof]]: Proof of L37 ((v,t)-transition structure): five exact congruence
arguments -- reading classes, the a - b = 2 spine characterization,
the Collatz branch criterion, one landing class per transition, and
the partition of the positive odds with the exact negative-side
exception set.

[[theory/spine_potential/L37_vt_transition_structure/evidence/_index|evidence/]]: Machine evidence for L37: exhaustive congruence checks of all five
parts on both signs (reading classes, spine and branch, landing
classes forward and converse, partition counts and uniqueness with
the exact exception set), the a - b = 2 spine-scope scan with
witness maps, and mutation falsifiability of the harness.

***

**Significance.** This is the exact symbolic dynamics of the pair (v, t)
under one Syracuse block, and the shared frame for the whole capstone
route: the (v,t)-alphabet it fixes is what schema certificates read
([[theory/spine_potential/L38_schema_v2_reduction/_index|L38]]), what the
negative-cycle shadows force onto positive integers
([[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]]), and what
the t-gauge impossibility argument prices transition by
transition ([[theory/spine_potential/L62_t_gauge_capstone/_index|L62]]). Its
content is deliberately modest -- five exact
congruence facts -- but the partition in (v) is the load-bearing point:
no congruence hypothesis excludes any recharge (v >= 2, t' >= 1), so a
certificate must pay for every transition, not avoid one. Landings are
pinned mod 2^{t'+1} only (the class fixes n at depth v+t'+1, the image at
depth t'+1), which is the class-refinement pressure that defeats
fixed-modulus rules elsewhere in the area.

**Map scope is part of the claim.** (i) is map-free; (iv) and the counts and
densities of (v) hold for any odd a, b; (v)'s partition of the positive odds
needs an + b > 0 there (a + b > 0 with a > 0, as for (3,1), (3,-1) and
(5,1)), and its negative-side exception set is computed for (3,1); (ii) --
the exact spine -- holds precisely for the maps with a - b = 2; (iii) is
specific to (3,1). The converse half of (ii) means cousin
maps (any a - b != 2) have no constant t-drop: arguments about cousins must
compute their own symbol dynamics, never transfer the spine (see the
[[research/spine_potential/vt_transition_structure_l37/doors/general_map_transfer/_index|general
map transfer door]]). Negative odd arguments are included deliberately: L39's
shadow machinery reads (i) and (iv) at negative cycle elements, and the
exception set of (v) -- the fixed point -1 and its preimages -- is stated
exactly.

**How to verify.** [_proof.md](_proof.md) is self-contained congruence
arithmetic: each part is a two-line exact congruence plus the a - b = 2
characterization; no induction on orbits, no density input.
`evidence/main.py` checks every part exhaustively in range, on both
signs, on (3,1)/(3,-1)/(5,1) where the scope admits it -- reading
classes, spine and branch, landing classes forward and converse, the
v = 1 column, exact partition counts and uniqueness with the exact
exception set, the spine-scope characterization with all witness maps --
and proves the harness falsifiable by mutation (a shifted class formula
and a false spine must and do produce detections).

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), and author-recorded at tier 0. An independent
fresh-context refutation review -- re-derivation of all five parts
including the (ii) converse case split and the exact two-direction pinning
of (iv), an exhaustive scan of (i)-(v) over all odd n to 2^18 with tiling
exactness checked to period 2^12 against an exact uncovered-count formula,
the negative-odds exception set verified to 2^16, a cousin-map boundary
scan over a <= 25, |b| <= 25 with an a - b = 2 blindness control, an
independent spine-word closed form with exact branch exit, a landing-class
modulus minimality probe (half-modulus lifts flip symbols; the image is
pinned mod 2^(t'+1) and no deeper), and external mutation tests of the
harness -- is described here as having failed to refute the claim; no
report, grade or verification record of that review is retained in this
repository, so it warrants no tier, and the claim stands as author-recorded
until a record is filed under `evidence/verify/`. Depends on no other
claim. No Lean declaration for this claim exists in this tree, and no
tier is asserted on kernel grounds. On 2026-10-07 the statement's clause
(v) was corrected from an unscoped "the landing classes partition the
positive odd integers exactly; over negative odds the exceptions are
exactly -1 and its preimages" to the partition when a > 0 and a + b > 0
(as for (3,1)) and the negative-side exception set for (3,1), the scope
that the coverage step of [_proof.md](_proof.md) (v) and its Remark 2
support (at (3,-5), n = 1 lands on -1); the clause is weaker for general
odd a, b.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the certificate stratum's shared frame: the
exact (v, t)-alphabet every schema, shadow, and impossibility
argument of the stratum reads]].

## Roadmap

Closed on the mathematics -- five exact congruence facts with both doors
walled, consumed downstream as the area's shared (v, t)-alphabet; open
only on standing, where no verification record is filed.

- [x] All five parts proved in [_proof.md](_proof.md).
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes (exhaustive
  scan to 2^18, tiling exactness to period 2^12, the cousin-map boundary
  scan, the modulus minimality probe) left none.
- [x] Evidence green: every part exhaustive in range, on both signs, on
  (3,1)/(3,-1)/(5,1) where the scope admits it; harness
  mutation-falsifiable.
- [x] Both doors walled:
  [[research/spine_potential/vt_transition_structure_l37/doors/general_map_transfer/_index|general_map_transfer]]
  by the a - b = 2 characterization,
  [[research/spine_potential/vt_transition_structure_l37/doors/refutation_by_scan/_index|refutation_by_scan]]
  preserved as the evidence legs.

## Research

Approaches and exploratory work concerning L37 are collected in
[[research/spine_potential/vt_transition_structure_l37/_index|its research collection]].
