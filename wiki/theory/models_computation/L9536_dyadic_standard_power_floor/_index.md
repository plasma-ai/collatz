---
name: theory/models_computation/L9536_dyadic_standard_power_floor
desc: "Open exponential gap-floor condition for dyadic powers of consecutive standard words, allowing zero growth at individual transitions."
tags: []
sources: []
id: L9536
statement: |
  Let alpha=log2(3)-1=[0;a1,a2,...]. Set S_-1=B, S_0=A,
  S_1=A^(a1-1)B and S_n=S_(n-1)^a_n S_(n-2) for n>=2; q_n=|S_n|.
  There exist eta>0 and n0 such that for every n>=n0 and every
  j in {2} union {2^r:r>=1 and 2^r<=a_(n+1)}, the least positive
  gap survivor satisfies mu(S_n^j)>=2^(eta*(j-1)*q_n).
status: open
depends_on: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9536_dyadic_standard_power_floor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9536_dyadic_standard_power_floor/evidence/_index|evidence/]]: Complete bounded ternary-cylinder searches, exact finite failed induction rules, and the length-18 recurrence-constrained optimizer counterexample.

***

Open. No proof, independent examination, or strict-weakness certification.


This condition is denoted $\mathrm{DP}(\eta)$. All its words are critical:
standard prefixes and their permitted powers are explained in
[[theory/models_computation/L9537_dyadic_characteristic_floor_transfer/_index|L9537]].
The explicit return-map certificate in
[[theory/models_computation/L9541_exact_guarded_composition_certificates/_index|L9541]]
rephrases the missing bound as exclusion near the original source zero.
It does not prove that exclusion uniformly.

The first standard lengths are $1,2,5,12,41,53,306,665,15601$.
There is a zero gain $\mu(S_5)=\mu(S_6)=90842733$, and
$\mu(S_4^4)=90842733<2^6\mu(S_4^3)$ with
$\mu(S_4^3)=31866777$. These refute specified scalar induction rules,
not this eventual condition. The [local evidence](evidence/_index.md)
reconstructs the finite exclusions and witnesses, including the separate
initial $B$. Solver timeouts at larger scales are inconclusive.


## Roadmap

The missing step is uniform exclusion of the source intervals in L9541 for these dyadic powers. The condition is equivalent up to constants to an exponential all-factor gap floor, not certified strictly weaker than boundedness.

The complete conditional consumer is the
[[research/record_depth_duality/characteristic_hard_factors/_index|characteristic hard-factor sketch]]. Its arithmetic floor,
arbitrary-path charge and matching FAST estimate remain separate obligations.
