---
name: theory/g1_tower/L3599_short_reset_positive_quadratics
desc: Short good resets supply positive primitive quadratics with growing excess source precision and an exact ternary root-class norm comparison.
tags: []
sources: []
id: L3599
statement: |
  Fix one positive odd original bank M and a complete shortcut Collatz
  reset chain 2^K_i m_(i+1)=3^D_i m_i+A_i, with positive odd banks
  m_i and tolls A_i, m_0=M, and positive K_i,D_i. Put N_0=S_0=B_0=0,
  N_(i+1)=N_i+K_i, S_(i+1)=S_i+D_i and
  B_(i+1)=3^D_i B_i+2^N_i A_i, so 2^N_i m_i=3^S_i M+B_i.
  Define g_i=gcd(3^S_i,B_i) and U_i(X)=(3^S_i X+B_i)/g_i.
  For i>=1 and every integer B let P_(i,B)=(B U_i+U_(i+1))^2+2U_i^2,
  T_(i,B)=content(P_(i,B)) and G_(i,B)=P_(i,B)/T_(i,B).
  Then G_(i,B) is a primitive quadratic strictly positive on the real
  line, v2(T_(i,B)) equals zero for even B and one for odd B, and
  v2(G_(i,B)(M)) equals 2N_i+1 for even B and 2N_i-1 for odd B.
  At a reset with nu_i=v3(A_i)<D_i, write U_i=aX+b, U_(i+1)=cX+d,
  sigma_i=S_i-v3(g_i), C_i=A_i/3^nu_i and
  R_i=3^(D_i+v3(g_i)-nu_i). Then U_(i+1)=R_i U_i+2^N_i C_i and
  Delta_i=ad-bc=2^N_i 3^sigma_i C_i. Its odd polynomial content
  is 3^L_B c_B with 0<=L_B<=sigma_i and c_B dividing C_i.
  For each 0<=L<=sigma_i, p in {0,1} and root rho^2=-2 modulo 3^L,
  let H_i(L,p,rho) be the minimum of
  H_i(B)=max(((a+b)B+c+d)^2+2(a+b)^2,
             ((a-b)B+c-d)^2+2(a-b)^2)
  over B congruent to p modulo two and to rho-d/b modulo 3^L.
  For L=0 the ternary condition is empty. These minima exist and
  are exactly computable by convex integer minimization. Put
  J_i=max_(L,p,rho) 2^(2N_i+1-p)3^L/H_i(L,p,rho) and
  E_i=max_(B in Z) 2^v2(G_(i,B)(M))/||G_(i,B)||_1.
  Then J_i<=E_i<=C_i J_i and E_i<=M^2. In particular C_i=1 gives
  an exact finite root-class computation of the optimum over all B.
  On an integer H1 pd chain in L3598's conventions there are cofinally
  many good resets with v2(G_(i,B)(M))-N_(i+1)>=2d_i for every B.
  These cutoffs can be chosen with K_i,D_i,log2(A_i),log2(C_i)=o(N_i).
status: proved
tier: 0
depends_on: [L3598]
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:32:18Z
---

# theory/g1_tower/L3599_short_reset_positive_quadratics

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3599_short_reset_positive_quadratics/_proof|_proof]]: Primitive parity, the determinant-two content budget, exact convex root-class minima, and their composition with the short good reset selector.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant. The H1
selection uses [[theory/g1_tower/L3598_short_reset_phase_mass/_index|L3598's
cofinal short good cutoffs]], at its retained author standing and on the
published fixed-dimensional arithmetic premise consumed there. The
quadratic identities and finite norm comparison are elementary and do
not require H1.

**Significance.** The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/_index|original-source
proof sketch]] now has a selected positive family with both actual-root
exclusion and primitive source precision exceeding the next original
clock by a quantity tending to infinity. It still lacks an ordinary
coefficient-norm bound that gives unbounded gain. The exact functional
J_i exposes that remaining estimate as a ternary root-distance problem
in the literal original coefficients.

The implication is a direct integer-polynomial consumer. A separate
reciprocal implementation must additionally retain its complete residue
multiplier and image; its different cost is not silently added to or
identified with the coefficient norm used here.

**Integrality and controls.** All cuts retain the same ordinary positive
M. Integer divisibility and positivity give E_i<=M^2. Finite realizers,
2-adic words and varying source banks do not supply the H1 hypothesis.
For multiplier five the positive concentration margin in L3598 is absent;
the negative-offset map does not inherit its positive-bank and toll
premises. Bounded control cycles satisfy no H1 hypothesis.

**How to verify.** Read the full proof and the finite comparisons in
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_quadratics|the
prefix-quadratic construction]]. Run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/main.py`.
The finite calculations check the original words, content, valuations,
root-class minima and named complete residue lifts. The cofinal conclusion
rests on L3598 and the proof, not on a finite census.

## Roadmap

The algebra, source precision and exact finite-class comparison are
proved at author standing. An H1-dependent estimate forcing unbounded
J_i, or unbounded E_i with every extra factor c_B paid, remains open.
That H1-restricted supplier is equivalent to L527 by the integer consumer
and vacuity, and is not asserted to be a strictly weaker keystone.
