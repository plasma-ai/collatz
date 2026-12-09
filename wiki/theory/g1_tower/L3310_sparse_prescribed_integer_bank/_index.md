---
name: theory/g1_tower/L3310_sparse_prescribed_integer_bank
desc: |
  Positive sparse sources with an increasing valuation clock and any finite
  literal prefix can have a fixed integer bank while violating the reset odd-part rule.
tags: []
sources: []
id: L3310
statement: |
  Let 0=p_0<p_1<... be integers, with Delta_j=p_(j+1)-p_j tending
  to infinity and Delta_j=o(p_j). For every m>=0 there exist a positive
  odd integer M and positive odd integers b_j, with b_j=1 for j<m,
  b_m>1 and b_j<2^(Delta_j+3), such that
  Phi(z)=sum_(j>=0)2^j b_j z^p_j has radius of convergence exactly 1,
  is nonrational over Q(z), and satisfies Phi_2(2/3)=-3M. Its nonzero
  coefficients have valuation exactly j. If m=0, M may be any prescribed
  positive odd integer. The original series f=z Phi therefore has dyadic
  value -Y at the same positive integer Y=2M. These sources are not literal
  reset sources: their valuation increments would force g_j=1 and b_j=1
  for every j, contrary to b_m>1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3310_sparse_prescribed_integer_bank

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3310_sparse_prescribed_integer_bank/_proof|_proof]]: An exact negative-tail recurrence constructs the prescribed dyadic bank and isolates the missing reset coefficient identity.

[[theory/g1_tower/L3310_sparse_prescribed_integer_bank/evidence/_index|evidence/]]: Exact finite tail recurrences, prefix congruences, prescribed integer banks and a forced nonliteral coefficient.

***

**Standing.** Author-recorded, tier 0; no independent review is claimed.
The [proof](_proof.md) gives the infinite construction and its exact
boundary of applicability. The finite [evidence](evidence/_index.md)
checks its divisions, prescribed prefixes and one-bank identities.

The Thue support p_j=sum_(i=1..j)(1+i+t_i), with t_i the binary
digit-sum parity, satisfies the hypotheses. Thus positivity, the literal
support, a strictly increasing valuation clock, real convergence and
formal nonrationality do not by themselves exclude a fixed integer bank.
Even an arbitrarily long finite prefix of the coefficients 2^j can be
preserved. The bank is fixed throughout each infinite construction;
the prefix-length quantifier may choose a different bank.

The missing property is the full coefficient identity
c[p_j]=(2^g_j-1)2^G_j with G_(j+1)-G_j=g_j. This control does not
obey that identity and is neither an H1 Collatz orbit nor a refutation
of a supplier that uses it. It concerns the scope of the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/logical_scope|full-source arithmetic argument]],
not a solution of L527.

## How to verify

Read the induction and prefix congruence in the proof. From the repository
root run `uv run --no-sync python wiki/theory/g1_tower/L3310_sparse_prescribed_integer_bank/evidence/main.py`.
The infinite assertions use the proof, not an extrapolation from these checks.

## Roadmap

The stated nonliteral prescribed-bank construction is closed at author standing (tier 0; no independent review or Lean formalization). Incorporating the full reset odd-part coefficient identity $c[p_j] = (2^{g_j}-1)2^{G_j}$ into the arithmetic exclusion in [[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/logical_scope|the full-source arithmetic argument]] remains open.
