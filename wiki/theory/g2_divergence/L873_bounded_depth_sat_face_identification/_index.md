---
name: theory/g2_divergence/L873_bounded_depth_sat_face_identification
desc: |
  A depth ceiling at every time makes present-dominated times syndetic,
  so H2 holds at the ceiling, and divergence then forces NT by L785.
  The bounded-depth branch of the global CARRY face is therefore exactly
  the set of divergent orbits with bounded odd-point depth; no such
  orbit is excluded here.
tags: []
sources: []
id: L873
statement: |
  Let T(x)=(3x+1)/2 for odd positive integers x and T(x)=x/2 for even
  positive integers x. For a positive integer n put z_t=T^t(n) and
  d_t=v_2(z_t+1), so d_t=0 when z_t is even. Call a time t
  present-dominated, pd(t), when 3d_t>=3d_(t+s)-2s for every s>=0.
  Fix an integer B>=1 and suppose d_t<=B for every t>=0.
  (a) For every t>=0 some u with t<=u<=t+floor(3B/2) satisfies pd(u),
  and d_u<=B. In particular H2_B(n) holds: beyond every time there is
  a pd time of depth at most B.
  (b) If moreover z_t tends to infinity, then for every r>=0 and every
  real W only finitely many N>=1 satisfy 3^(O_r(N))<=2^(N+W), where
  O_r(N) counts the odd z_t with r<=t<r+N.
  Write Div(n) for divergence of the T-orbit, H2_V(n) for the existence
  beyond every time of a pd time with depth at most V, and NT(n) for
  the conclusion of (b). Consequently the set of positive n with Div(n), H2_V(n) for some
  V, NT(n) and sup_t d_t finite equals the set of positive n whose
  T-orbit diverges with sup_t d_t finite, and excluding either set is
  equivalent to excluding the other. No such orbit is excluded.
  [map: shortcut T; depth d_t=v_2(z_t+1) at every time]
status: proved
tier: 0
depends_on:
  - L785
created: 2026-10-20T23:14:52Z
updated: 2026-10-20T23:14:52Z
---

# theory/g2_divergence/L873_bounded_depth_sat_face_identification

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L873_bounded_depth_sat_face_identification/_proof|_proof]]: Maximizing 3d_(t+s)-2s gives a pd time within floor(3B/2) steps of
any time; L785(c) gives NT on a divergent orbit with a full depth
ceiling; the two conjuncts make the bounded CARRY branch equal to
bounded-depth divergence.

[[theory/g2_divergence/L873_bounded_depth_sat_face_identification/evidence/_index|evidence/]]: Exact controls for L873: pd times within floor(3B/2) steps of every
time on complete convergent orbits with a full depth ceiling, and the
tail-base product formula consumed through L785(c). Finite checks do
not prove the clause or exclude any orbit.

***

## Significance

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY interface]] defines its face by divergence, the H2 checkpoint
condition and global never-tameness NT, and then splits it by whether all
odd-point depths are bounded. This claim shows that on the bounded branch
the H2 and NT conjuncts are automatic. The branch is therefore not a
restricted part of bounded-depth divergence: it is the whole
bounded-depth divergence problem, a slice of the no-divergent-orbit
conjecture with no further hypothesis available. Any exclusion of the
branch must exclude every divergent positive orbit whose depths stay
bounded.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/_index|bounded-depth
SAT sketch]] uses this identification to drop H2 and NT as working
hypotheses and to state its target as bounded-depth divergence.

**Dependency roles.** Clause (b) is
[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|L785(c),
which supplies NT on every divergent orbit with a full depth ceiling
from the finite reciprocal mass of the survivor set]]. The pd predicate
is the vocabulary of L527, cited as a bare id for its definition only.

## Proof

The [[theory/g2_divergence/L873_bounded_depth_sat_face_identification/_proof|proof]]
maximizes `3d_(t+s)-2s` over `s>=0` for clause (a) and quotes L785(c)
for clause (b).

## Scope

The ceiling is imposed at every time, including every odd point. A
bound only at selected checkpoints does not imply (a), and H2 alone does
not imply a full ceiling. An eventual ceiling gives (a) on the
corresponding tail. The window `floor(3B/2)` in (a) is a sufficient
length, not a proved minimum. The claim excludes no orbit and asserts
nothing about the unbounded-depth branch or the CT face.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L873_bounded_depth_sat_face_identification/evidence/main.py
```

The [[theory/g2_divergence/L873_bounded_depth_sat_face_identification/evidence/_index|finite
controls]] compute the pd predicate exactly on complete convergent
orbits, whose futures are known, and test clause (a) at every time.
Clause (a) rests on the written proof; the controls are not a proof of it.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. No independent review or
formalization is asserted.

## Roadmap

Nothing in the statement is open. The bounded-depth exclusion it
identifies is the open target of the linked SAT sketch.
