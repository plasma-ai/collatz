---
name: theory/models_computation/source_elimination/L10000_center_family_shadow_bound
desc: "A terminal source shadows each negative O^kE center for fewer than N/70 letters, by a resonance identity, a finite lift and Yu's 2-adic bound."
tags: []
sources: []
id: L10000
statement: "For k>=4 let Q=3^k-2^(k+1) and P=9Q-2^k. For an integer A>=2 put v=v2(Q*3^A-P), and for even A>=4 put u=2+v2(A-2). Then v=k if A=2, v=1 if A is odd, v=min(k,u) if A>=4 is even and k!=u, and v>u if k=u. If A=2 modulo4 and 6<=A<2^52, then v<=63 for every k>=4. If A>=2^52, then v<2^33*(log A)^2 for every k>=4, where log is natural. The 2-adic integer P/Q-10 has native shortcut parity word (O^kE) repeated, so the native word of 3^A-10 agrees with it in exactly v letters. Consequently, for N=181549864782+188286357654*j with j>=0 and A=2N/3+2, every k>=4 gives v<N/70."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10000_center_family_shadow_bound

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10000_center_family_shadow_bound/_proof|_proof]]: Valuation identity, resonance, finite lift below 2^52 and Yu's Theorem 1 over Q(zeta_3) above it.

[[theory/models_computation/source_elimination/L10000_center_family_shadow_bound/evidence/_index|evidence/]]: Exact valuation identity, resonant lifts, cycle words and Yu's constant with rational bounds.

***

For k>=4 let Q=3^k-2^(k+1) and P=9Q-2^k. For an integer A>=2 put
v=v2(Q*3^A-P), and for even A>=4 put u=2+v2(A-2). Then v=k if A=2,
v=1 if A is odd, v=min(k,u) if A>=4 is even and k!=u, and v>u if k=u.
If A=2 modulo4 and 6<=A<2^52, then v<=63 for every k>=4. If A>=2^52,
then v<2^33*(log A)^2 for every k>=4, where log is natural. The 2-adic
integer P/Q-10 has native shortcut parity word (O^kE) repeated, so the
native word of 3^A-10 agrees with it in exactly v letters. Consequently,
for N=181549864782+188286357654*j with j>=0 and A=2N/3+2, every k>=4
gives v<N/70.

The [proof](_proof.md) combines an elementary valuation identity, a
finite 2-adic lift and a specialization of
[[../library/yu_1999_padic_logarithmic_forms_ii/_index|Theorem 1 of Yu (1999)]].
The [executable evidence](evidence/_index.md) checks the identity, the
lifts, the cycle words and the constant with rational bounds.
Standing is author-recorded only.

The negative centers are the unbounded-period survivor streams of the
[[research/models_computation/recursive_source_guards/_periodic_survivors|periodic-survivor analysis]].
The bound ends every such shadow inside the terminal window of
[[theory/models_computation/source_elimination/L5513_odd_companion_window/_index|L5513]].
It does not end the floor obstruction, which persists after the exit until
the E-sum of
[[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_index|L10001]]
reaches9.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/_index|The changing-center sketch]] records
the conditional route to original coverage and its remaining gaps.

## Roadmap

- [x] Give the scoped proof and executable author evidence.
- [ ] Obtain independent scrutiny before use in a candidate solution.
