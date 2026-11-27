---
name: theory/g1_tower/L944_unbounded_binary_denominator_coefficients
title: Uniform coefficient envelopes fail on complete binary contact lines
desc: |
  At the coupled logarithmic scales, one binary word has complete paid
  contact lines whose primitive denominators have unbounded second
  coefficient. All reciprocal poles have modulus sqrt(2), and explicit
  scalar and width bounds still supply the literal exit.
tags: []
sources: []
id: L944
statement: |
  Put k=2^n, d=n+6, D=3^d, M=ceil(16k/d),
  q=2^(floor(log_2 D)-2)/D and H_0=D^floor(M/4).
  There exists one infinite binary transition word such that, at every
  sufficiently late window starting at k, its normalized coefficients
  c_0=1, c_(i+1)/c_i in {1,2} admit coprime integer P_n,Q_n
  with Q_n(0)=1, contact at least M, and joint degree
  p_n=M/3+o(M). For every nonnegative Delta_n=o(M), put
  L=floor(5M/8)+Delta_n. The entire integer contact-M lattice
  at cap L has basis z^j(P_n,Q_n), 0<=j<=L-p_n, and every
  basis row has joint height at most H_0 eventually. Thus every
  complete priced span containing all height-H_0 rows is the whole
  contact space. Its primitive common model has (Q_n)_2 tending
  to infinity. For every fixed A>0 it eventually violates
  |(Q_n)_j|<=|(Q_n)_0| A^j, already at j=2.
  Nevertheless every reciprocal root of Q_n has modulus sqrt(2),
  and for all 0<q<1/4 one has 1<P_n(q)/Q_n(q)<2,
  |H_M(q)-P_n(q)/Q_n(q)|<1 and
  Q_n(q)/N(Q_n)>7/(12 times 2^r_n),
  where N(Q)=sum_j |Q_j|2^(-j), r_n tends to infinity and
  r_n=O(log M). The same full-contact model row realizes these
  bounds within the original price. Individual integral removal
  of common evaluation zeros preserves the formal contact line.
status: proved
tier: 0
lean: Collatz.L944.claim
depends_on: []
created: 2026-10-21T22:35:48Z
updated: 2026-11-05T19:35:16Z
---

# Uniform coefficient envelopes fail on complete binary contact lines

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L944_unbounded_binary_denominator_coefficients/_proof|_proof]]: Pairwise coprime periods give binary contact until their first
intersection. A growing collection of periods raises an early
denominator coefficient while preserving stable poles, full
affordability and bounded actual comparison.

***

**Conventions.** Contact means QH_M-P vanishes modulo z^M,
where H_M=sum_(i<M)c_i z^i. Height is the ordinary joint
coefficient height. The second coefficient means the coefficient of
z^2. A complete priced span contains the real span of all integral
contact rows under the stated original height and stays inside the
same degree-capped contact space. The polynomial model is primitive,
not an arbitrarily rescaled chosen row.

**Scope.** The counterfamily covers the entire contact lattice,
every height inflation and nonnegative sublinear cap enlargement,
and the cofinal windows of one binary word. It refutes a uniform
coefficient-envelope antecedent, not the scalar or width supplier.
Its independently bounded comparison and paid width exit are part
of the theorem.

## Significance

Increasing a fixed coefficient-growth base cannot repair the
coefficient implication tested in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/sparse_models|the binary supplier route]].
Numerous harmless factors can make an early coefficient large.
Actual value, a product over roots, or weighted width retains
the distinction that the coefficient envelope loses.

## How to verify

Read [_proof.md](_proof.md) for the explicit coprime-period
construction, complete-lattice and price arguments, and cofinal
embedding. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/_index|public evidence]]
checks coupled finite examples, the integer right-inverse certificate,
the first binary failure, and the same-row literal and weight interface.
The unbounded conclusion is proved algebraically, not inferred from
finite checks.

## Current standing

Proved, tier 0: author-recorded mathematics by Plasma AI.
The declaration named in the `lean:` field, `Collatz.L944.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained, and no independent review
or grade is claimed, so the card stays author-recorded (tier 0).
The arbitrary binary supplier and L527 remain open.

## Roadmap

The stated coefficient obstruction and its paid exits are closed
at author standing. The supplier still owes a dense-model factor
or actual-value bound, or a paid independent evaluated direction,
on a sufficient cofinal set of arbitrary binary windows.
