---
name: theory/g0_cycles/L936_uniform_green_branch_convergence
desc: |
  A uniform strict bound on full incoming Green branch fractions
  excludes every positive orbit with infinitely many distinct values.
  At the cycle consumer's threshold it implies full convergence and
  a logarithmic bound on total odd stopping times.
tags: []
sources: []
id: L936
statement: |
  Let U(z)=(3z+1)/2^(v_2(3z+1)) on positive odd integers, let s>1,
  T_s f(n)=sum_{a>=1: 3 divides 2^a n-1} (3/2^a)^s f((2^a n-1)/3),
  V_s=sum_{m>=0} T_s^m 1, and let M_s(n) be the supremum of
  (3/2^a)^s V_s((2^a n-1)/3)/V_s(n) over those branches, with
  supremum zero if there are none. If a finite set E and a constant
  0<kappa<1 satisfy M_s(n)<=kappa at every positive odd n outside E,
  then every positive odd forward orbit is eventually periodic.
  If E=F={1,3,...,199999}, every member of F reaches one, and
  kappa<exp(-s/600000), then every positive odd orbit reaches one.
  In that case, for each K>s/(-ln kappa) there is a finite B such
  that its total odd stopping time tau(z) is at most K ln z+B.
  In particular one can choose K<600000.
status: proved
tier: 0
depends_on: [L902]
created: 2026-10-21T12:58:24Z
updated: 2026-10-21T12:58:24Z
---

# theory/g0_cycles/L936_uniform_green_branch_convergence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L936_uniform_green_branch_convergence/_proof|_proof]]: Divide the Green potential by n^s and telescope its branch fractions
along a forward orbit. Distinct values incur only polynomial loss,
while a uniform branch gap would force exponential source mass.

[[theory/g0_cycles/L936_uniform_green_branch_convergence/evidence/_index|evidence/]]: Literal finite entry for every odd start through 199999, exact
telescoping tests, and the distinct-value positivity bound. These
checks do not establish the uniform Green branch hypothesis.

***

**Standing.** Plasma AI author work at tier 0, without independent
verification. This is a conditional implication. Its uniform branch
hypothesis is open in the range `1<s<2`.

**Role.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|positive
inverse sketch]] uses a uniform branch bound as one possible supplier
to L526. This implication shows the additional work that particular
supplier would accomplish. It does not refute the supplier and does
not assert that the strict fixed-root inverse bound alone implies
convergence of divergent orbits.

**Dependency role.**
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]]
supplies the finite Green function, the literal path weights and the
single-visit bound at a nonperiodic root. The proof below derives the
source-flow identity and its consequences directly. Finite entry into
one is an explicit hypothesis of the second conclusion; the local
evidence checks precisely that finite set.

**How to verify.** Read the [proof](_proof.md), then run
`uv run --no-sync python wiki/theory/g0_cycles/L936_uniform_green_branch_convergence/evidence/main.py`.
The evidence checks the finite-entry hypothesis and exact identities
on literal paths. It does not certify the uniform branch hypothesis.

## Roadmap

The conditional implication is proved at author standing. Establishing
or refuting the full uniform branch hypothesis in the surviving range,
and the weaker fixed-root strict inverse estimate, remain open.
