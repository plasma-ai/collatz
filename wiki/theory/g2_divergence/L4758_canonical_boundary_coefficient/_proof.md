---
name: theory/g2_divergence/L4758_canonical_boundary_coefficient/_proof
title: "Proof of the canonical boundary coefficient"
desc: "Coprime affine denominators, a real first-crossing bound and the invariant inverse interval give the exact coefficient residue."
tags: []
sources: []
created: 2026-10-27T14:50:51Z
updated: 2026-10-27T14:50:51Z
---

# Proof of the canonical boundary coefficient

***

Let the complete literal greedy past be u^n from an ordinary root R to a first boundary Y, with
data(u)=(t,o,E), Q=3^o-2^t, and e=no. The repeated affine identity is
2^(nt)*(QY+E)=3^(no)*(QR+E). Since the powers of two and three
are coprime, 2^(nt) divides QR+E. Thus a fixed integer coefficient obeys

```text
Q*R+E=C*2^(nt),        Q*Y+E=C*3^e.
```

For a literal boundary e=past(Y)>=K_b(Y), so Y<3^e. The full positive
affine return has Y=(3^e*R+E_(u^n))/2^(nt), and E_(u^n)>0. Consequently
R<2^(nt). Since R is a multiple of four, R<=2^(nt)-4. Also E<=4Q:
each real inverse offset sends 4 to at most 4, so its full composition
gives 4*2^t+E<=4*3^o. Therefore

```text
0<C=(Q*R+E)/2^(nt)<=Q.
```

The terminal equation and 4|Y,E give 4|C. As Q is odd, equality is
impossible. This proves the exact normal form

```text
0<C<Q,    4 divides C,
C = least nonnegative residue of E*2^(-nt) modulo Q.       (10)
```

For a first boundary, [[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|the literal boundary guard in L4100]] gives
s=e-K_b(Y) with 0<=s<=2. From
3^K_b<=6Y one also gets C>Q/(6*3^s)>=Q/54. In particular C has the
same logarithmic order as Q. It is not an independent unbounded variable
for a fixed literal period. For n=1 the formula still has full period
height, so it does not erase the arbitrary primitive-word cost.

The root is likewise the unique positive representative below 2^(nt) of
the past's affine congruence. Formula (10) is necessary, not sufficient:
positivity, the good greedy root, the complete past, terminal depth and
the first-crossing guards all remain mandatory.

This is the coupling retained by the normal form. For fixed u, cycle
C_n=E*2^(-nt) modulo Q; every literal boundary is in this finite list.
No coefficient is selected afresh at a future cut. For each surviving
coefficient and n progression, retain the fixed original power 3^(no).

## Scope, controls and verification

This proves [[theory/g2_divergence/L4758_canonical_boundary_coefficient/_index|the canonical coefficient statement L4758]].
The ordinary root and all intervening cuts must be positive integers;
the first-boundary inequality supplies Y<3^(no). A dyadic word alone
supplies neither condition. At n=1, C still has the height of Q.

For the 3x-1 cycle z=4, u=2, the signed carry is E=-4 and Q=1,
so C=0; the positive-carry argument does not apply. The literal 5x+1
prefix 332223 from R=14743768 to Y=214550063188 has
C=214535319420, R>=2^21 and Y>=5^15. It fails the boundary-height
premise and gives no contrary conclusion.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/evidence/_index|exact evidence]] replays the six specified
literal boundaries, the canonical residue, both controls and the
original-power identity. The proof is author-recorded; finite checks
do not establish a universal H2 bridge.
