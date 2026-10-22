---
name: theory/g0_cycles/L937_haar_green_branch_concentration
desc: |
  The complete inverse Green function has an exact conditional Haar
  mean for 1<s<2. Near the negative fixed address its Green-weighted
  dominant branch tends to full mass, while dense rational poles
  prevent an automatic transfer to positive integer roots.
tags: []
sources: []
id: L937
statement: |
  For 1<s<2 extend T_s to Z_3 by summing (3/2^a)^s f((2^a x-1)/3)
  over a>=1 with 2^a x=1 mod 3. Put F_m=T_s^m 1, V=sum_{m>=0}F_m,
  w=(3/2)^s, gamma=3^(s-1)/(2^s-1), rho=(3/4)^s,
  h=w rho=(9/8)^s and C=1/(2(s-1)). With normalized Haar measure,
  0<gamma<1, integral V=1/(1-gamma), and on any cylinder x+3^t Z_3,
  E[V | x+3^t Z_3]=sum_{j=0}^{t-1} F_j(x)+F_t(x)/(1-gamma).
  On C_t=-1+3^t Z_3, t>=1, let A_t=E[V|C_t] and
  D_t=E[V-w V(R_1(x))|C_t]. Then
  0<=D_t/A_t<=(1-gamma)w^(-t)
    +C(1+(1-gamma)/(h-1))rho^t.
  Consequently, for each kappa<1, a set of positive Haar measure
  satisfies w V(R_1(x))/V(x)>kappa, with V finite there.
  Every rational address -2^(1-a), a>=1, has V=infinity; these
  addresses are dense in the units of Z_3. At every positive odd
  integer V is the finite function of L902. The Haar conclusions
  therefore do not assert a counterexample at a positive integer.
status: proved
tier: 0
depends_on: [L902, L903]
created: 2026-10-21T12:58:24Z
updated: 2026-10-21T12:58:24Z
---

# theory/g0_cycles/L937_haar_green_branch_concentration

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L937_haar_green_branch_concentration/_proof|_proof]]: Haar integration pays every time tail by the exact mean factor.
First arrivals at the negative fixed point then bound the full
Green complement; rational pullback poles explain the missing
pointwise integer transfer.

[[theory/g0_cycles/L937_haar_green_branch_concentration/evidence/_index|evidence/]]: Exact complete geometric address sums and conditional cylinder
means at small depths, rational bounds for the s=3/2 Green
concentration estimate, and the pole residues at finite levels.

***

**Standing.** Plasma AI author work at tier 0, without independent
verification. This is a statement about the complete Green function
under Haar measure, with its infinite time tail summed. It does not
supply a bound or counterexample for the full Green branch fraction
at a positive integer.

**Dependency roles.**
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]]
identifies and bounds the restriction to positive odd integers.
[[theory/g0_cycles/L903_inverse_word_entropy_concentration/_index|L903]]
supplies a negative first-arrival inequality, re-derived in the proof.
Its finite-horizon word law is not the Green-terminal-weighted law.
The new conditional expectation formula sums that different law
explicitly before using the inequality.

**Role.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|strict
inverse sketch]] cannot obtain a uniform branch gap by first proving
that gap Haar-almost everywhere: the latter statement is false.
Whether the required gap holds at all positive odd integers in the
surviving range is a separate question. Dense rational poles also
rule out a locally bounded continuous Green extension near those
integer units.

**How to verify.** Read the [proof](_proof.md), then run
`uv run --no-sync python wiki/theory/g0_cycles/L937_haar_green_branch_concentration/evidence/main.py`.
The evidence checks full geometric address sums at small depths,
the conditional-mean algebra, rational bounds at $s=3/2$, and dense
pole residues at finite levels. The unbounded assertions use the proof.

## Roadmap

The Haar concentration and dense-pole statements are proved at author
standing. Neither resolves the integer branch gap or the strict
fixed-root inverse exponent.
