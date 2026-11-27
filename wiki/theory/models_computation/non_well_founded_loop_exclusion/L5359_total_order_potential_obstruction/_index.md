---
name: theory/models_computation/non_well_founded_loop_exclusion/L5359_total_order_potential_obstruction
desc: "Two finite trajectories exclude monotone total-order digit interpretations even when only one dynamic rule is strict."
tags: []
sources: []
id: L5359
statement: |
  Let D be a totally ordered set, a in D, F,T:D->D order-preserving maps,
  and R:D->R an order-preserving map to the reals. Define s(1)=a,
  s(2m)=F(s(m)), s(2m+1)=T(s(m)) for m>=1 and h(n)=R(s(n)).
  Put C(n)=n/2 for positive even n and C(n)=(3n+1)/2 for positive odd n.
  It is impossible that h(n)>=h(C(n)) for every n>=2 and either
  h(n)>h(C(n)) for every even n>=2 or h(n)>h(C(n)) for every odd n>=3.
  No well-foundedness, finiteness, linearity, continuity or uniform strict
  margin is assumed.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:22:08Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5359_total_order_potential_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5359_total_order_potential_obstruction/evidence/_index|evidence/]]: Exact trajectory and numeral checks for the total-order obstruction.

***

This excludes scalar monotone nonlinear interpretations as well as linear
ones. It does not apply to a vector partial order: totality is used at one
explicit step. The target of excluding nonterminal integer cycles remains
open.

## Argument

The trajectory

    6 -> 3 -> 5 -> 8 -> 4 -> 2 -> 1

has four even and two odd inputs. Either strictness alternative yields
h(6)>h(1). If s(6)<=a, monotonicity of R would give h(6)<=h(1).
Totality therefore forces s(6)>a.

Write a word in f,t for the bits below the leading binary 1; f acts by F
and t by T, in written order. The words for 6, 27 and 107 are tf, tftt,
and tftftt, respectively. Let W be the order-preserving map for tftt.
Then

    s(27)=W(a),    s(107)=W(s(6)).

It follows that s(107)>=s(27), hence h(107)>=h(27). But the exact segment

    27 -> 41 -> 62 -> 31 -> 47 -> 71 -> 107

has one even and five odd inputs. Either strictness alternative gives
h(27)>h(107), a contradiction.

## Interface and limits

A monotone total-order interpretation of the mixed-base auxiliary rules,
weak on both dynamic rules and strict on one, would give these canonical
comparisons by normalization. The proof uses only those comparisons and
monotonicity of the binary digit maps and right marker. It places no
condition on the numeral of 1 beyond its being the initial state; no
nonexistent strict odd rewrite at 1 is used.

The exact failure in a partial order is that R(s(6))>R(a) excludes
s(6)<=a but does not imply s(6)>=a. Incomparability can survive every
step of this argument. The integers and their finite numeral identities
are essential witnesses; no rational or 2-adic periodic word is substituted.

## Standing and verification

Author-recorded, tier 0. No independent verification or Lean proof is
claimed. From the repository root run
`uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5359_total_order_potential_obstruction/evidence/main.py`.
It checks both trajectories, both parity counts, and the numeral identity.

## Roadmap

No gap remains in this obstruction. The
[[research/models_computation/non_well_founded_loop_exclusion/_index|whole-cycle construction sketch]]
must use a partial order that can keep s(6) incomparable with a.
