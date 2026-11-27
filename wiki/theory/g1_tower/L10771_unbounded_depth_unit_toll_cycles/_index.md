---
name: theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles
desc: |
  Open supplier of unit-toll integer cycles at unbounded depth with any fixed valuation floor.
tags: []
sources: []
id: L10771
statement: |
  For every integer h>=1 and every integer D>=1, there exist an integer d>=D, a period t>=1, positive integers m_0,...,m_(t-1) coprime to six, and integers K_0,...,K_(t-1)>=h such that 2^K_i m_(i+1 mod t)=3^d m_i+1 for every i.
status: open
depends_on: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-29T07:41:49Z
---

# theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles

[[theory/g1_tower/_index|..]]

***

## Statement

For every integer h>=1 and every integer D>=1, there exist an integer d>=D, a period t>=1, positive integers m_0,...,m_(t-1) coprime to six, and integers K_0,...,K_(t-1)>=h such that 2^K_i m_(i+1 mod t)=3^d m_i+1 for every i.

This asks for actual finite positive integer cycles, with depth unbounded separately for every fixed floor. Different cycles may have different sources. It asserts neither an infinite orbit of one source nor ordinary Collatz cycles with a 3x+1 multiplier at every step.

**Standing.** Open. The known small-depth witnesses, rational constructions, and uniform exclusions of restricted word families neither prove nor refute this statement.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|The full
construction sketch]] retains the target's exact integer closure and valuation
floor. The bounded-drop theorem L10772 rules out the two-drop subclass at
unbounded depth. The replacement uses a one-run seed and an unrestricted
equal-clock partner, allowing growing drop count and changing prime support.

L10773 forces the source cofactor to be a small least modular inverse at
large native depth. A structural choice of clocks that also gives bank
integrality, exact valuation and complete decoding of the partner is missing.
This sufficient subclass has not been shown equivalent to the target, nor
has its hardest selection step been proved strictly weaker. The finite
failures of particular lifts do not settle it.

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection|partial prime-power repunit interface]]
removes the unnecessary whole-depth cut and gives a complete clock reduction.
Its coefficient must have exponential height and leave every fixed prime
support and signed binary budget (L10779--L10780). A carry rule selecting the
remaining changing coefficients at growing precision is not established;
its full partner and the all-h quantifier remain open.

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/coupled_selection|coupled selection sketch]]
states the exact quantified arithmetic and full-return conditions, with
the implication direction preserved. L10781--L10784 restrict integer-mean,
exponent-period, direct norm and whole-square constructions. L10785 extends
the sufficient interface to odd excess and either factor. None supplies an
unbounded native family, and no implication from the Collatz conjecture to
this sufficient generalized-cycle family is established.

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/primary_lifts|primary-only and distinct-factor repairs]]
extend the complete coefficient reduction to either parity and factor
(L10786), exclude fixed or subexponential square-lift denominators
(L10787), and give a distinct-factor product with two precise failed
specializations (L10788). The remaining construction must select changing
factors with enough actual primary valuation while preserving size, bit
and bank congruence, then prove the complete partner return. None of
these restrictions refutes the unrestricted statement above.

No external open problem is known to follow from this exact supplier beyond
the generalized multiplier-cycle question itself; no independence assertion
is intended.
