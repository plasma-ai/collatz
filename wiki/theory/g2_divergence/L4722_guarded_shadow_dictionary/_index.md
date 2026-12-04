---
name: theory/g2_divergence/L4722_guarded_shadow_dictionary
title: Guarded shadows are equivalent to positive integer F orbits
desc: A branch-dependent multiplication map on three scale-64 windows reconstructs every integer block without rounding error.
tags: []
sources: []
id: L4722
statement: >-
  Let F consist of blocks 110 and 1110. Set
   V2=[5/11,1/2) union [21/22,1), V3=[7/11,2/3),
   p2=9/8 and p3=27/16. Positive infinite real sequences eta_k
   satisfying frac(eta_k) in V_(d_k) and eta_(k+1)=p_(d_k)*eta_k
   are in bijection with positive integer shortcut 3x+1 orbits whose
   full tape is a concatenation of F blocks. If eta_k=q+f, reconstruct
   x_k+5 as 64q+32, 64q+44 or 64(q+1) in the respective ordered
   windows. Infinitely many d_k are three in every such sequence.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T07:18:17Z
updated: 2026-12-04T02:12:50Z
---

# Guarded shadows are equivalent to positive integer F orbits

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded argument and exact finite checks,
tier 0. No independent verification or solution of L528 is claimed.

## Proof

At block boundaries write Y=x+5. The two maps are
f2(Y)=9Y/8 and f3(Y)=27Y/16-9/4. If M_k is the accumulated
multiplier, the convergent backward shadow satisfies

$$Y_k=M_kL+\theta_k,\qquad
\theta_k=\frac{9}{4}\sum_{j\ge k,\ d_j=3}\frac{M_k}{M_{j+1}}.$$

The inverse recurrences are theta_k=(8/9)theta_(k+1) on block two
and theta_k=(16/27)theta_(k+1)+4/3 on block three. They give
0<=theta<=36/11. A positive integer all-two tail would require
8^j to divide its fixed positive Y for every j; hence threes occur
infinitely, theta>0, and the branch ranges are (0,32/11] and
(4/3,36/11]. A positive F start has x>=3, so
L=Y_0-theta_0>0. Requiring the next F start to have Y' in 4Z forces
Y=0 or 32 modulo 64 for block two and Y=44 modulo 64 for block three.
Dividing Y-theta by 64 gives exactly V2,V3 and the stated reconstruction.

Conversely use that reconstruction from a positive surviving eta.
Set theta=Y-64eta. The same branch bounds hold. Both reconstructed
Y' and f_d(Y) belong to 4Z, and

$$f_d(Y)-Y'=p_d\theta-c_d-\theta',$$

where c2=0,c3=9/4. Both p_d theta-c_d and theta' lie in
(0,36/11], so their difference has absolute value less than 4.
It is a multiple of four, therefore zero. The residues give the
actual parity block in each case. Positive eta reconstructs Y>=32,
so x=Y-5 is a positive integer. Infinite all-two continuation is
impossible by the divisibility argument. Finally bounded theta and
M_k tending to infinity recover L=64eta_0 uniquely, proving bijection.

## Controls and scope

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/shadows|shadow analysis]] gives the exact failure of the
broader scale-16 reconstruction, and the quinary dictionary with
coordinate 17x+7. The signed 5,7,10 cycle has shadow limit zero,
outside the positive hypothesis. Small windows alone do not force
escape; the integer part and branch-dependent multiplier are retained.

## Roadmap

The dictionary is complete. Excluding positive survivors of these
windows is open and would exclude F-infinite positive sources only.
No reduction of general H2 to this language is supplied.

## Evidence

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/evidence/_index|portable source-phase driver]]
recomputes the declared finite checks and controls. Its owning page gives
the command and exact domains. These checks do not extend the scope of
the proof to an unproved infinite supplier.
