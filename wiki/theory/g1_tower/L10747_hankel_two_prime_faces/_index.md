---
name: theory/g1_tower/L10747_hankel_two_prime_faces
desc: "Two explicit binary-defect Hankel faces decide the first value and content levels, and on a nonsingular ternary face the full primitive norm has a two-sided bound retaining every other odd divisor."
tags: []
sources: []
id: L10747
statement: |
  Use the definitions of L10746, N>=2,a>=1, and
  xi=-(35+c sum_(k>=0) f_k)/27 in Q_2. Let I_N,a be the complete
  row-cleared determinant, P_N,a its primitive part, and D2,D3 the
  binary and ternary exponents of the row-clearing product. Put
  A=sum_(i=0..N-1)binom(a+2i,2), J=sum_(i=0..N-1)E_(a+2i),
  R=48N^2+48aN-40N-15a-8 and V=10A+J+11N+R.
  Then v2(content I_N,a)=D2-10A-J and P_N,a has odd leading coefficient.
  One has v2(P_N,a(xi))>=V, allowing infinity, with equality exactly
  when det(1-epsilon_(a+i+j+1))_(0<=i,j<N-2) is nonzero over F_2;
  the empty determinant is one.
  Also v3(content I_N,a)>=D3-22N(a+N-1), with equality exactly when
  det(1-epsilon_(a+i+j))_(0<=i,j<N) is nonzero over F_3. The floor is
  11N(N-1)-sum_(k=a+N-1..a+2N-2)epsilon_k.
  On this nonsingular ternary face, for d the full part of content I_N,a
  coprime to six and F=8A+J+22N(a+N-1),
  (31/50)^N 3^F/d < ||P_N,a||_1 < 100^N 3^F/d.
  When both faces are nonsingular, the degree-paid gain differs by a
  bounded absolute amount from (V-log2(3)F+log2 d)/N. For a=1 its
  numerator has leading term ((20-16log2 3)/3)N^3+log2 d+O(N^2).
  No all-order face condition or bound on d is asserted.
status: proved
tier: 0
depends_on: ["L10746"]
created: 2026-10-28T17:57:00Z
updated: 2026-10-28T18:11:54Z
---

# theory/g1_tower/L10747_hankel_two_prime_faces

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10747_hankel_two_prime_faces/_proof|_proof]]: Complete author argument with every source, denominator, content and scope condition retained.

***

**Standing.** Author-recorded, tier0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant.

**Dependency roles.** [[theory/g1_tower/L10746_positive_source_hankel_guard/_index|L10746 supplies the full pencil, positive coefficients and the published positivity premise]].

The positive-definiteness argument consumes [[../library/craven_csordas_1998_strict_total_positivity/theorem_2_2|the published adjacent-entry criterion]] at claims-checked reading depth.

**Significance.** The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/_index|original-source construction sketch]] uses this result
at its stated scope. It does not prove L527 or supply a uniform cofinal
estimate on one actual H1 source.

**Integrality and controls.** The integer-polynomial consumer uses one
fixed positive ordinary integer and a nonzero actual value. Finite parity
realizers, rational sources and 2-adic words do not replace that hypothesis.
The algebraic statements do not exclude the inhabited signed or quinary
controls; no positive-three H1 selector is silently transferred to them.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/finite_tests|exact finite comparisons]]. From the repository
root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/evidence/main.py
```

The finite tests check complete original coefficients, content, norm and
source precision. The general statements rely on the proof, not a census.

## Roadmap

The stated algebraic or conditional estimate is proved at author standing.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/_index|cofinal original gain and arbitrary-H1 selection]]
remain open; no strictly weaker keystone classification is asserted.
