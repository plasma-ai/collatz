---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/gamma_fixed_point_quantization/evidence/formulation
title: Lemma-shaped formulation actually probed
desc: |
  The lemma-shaped quantization statement (unit prefix, orbit-constant
  counts, rotation quantum) with its elementary group-action proof.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Lemma-shaped formulation actually probed

***

Let (K,A\ge1) be coprime, let
(N=|2^A-3^K|>1), and choose integers (x,y) with (Kx+Ay=1).
Because (gcd(6,N)=1), put

\[
g=2^x3^y\pmod N,\qquad \Gamma=\langle g\rangle
   \subseteq(\mathbb Z/N\mathbb Z)^\times.
\]

Then (g^K=2) and (g^A=3\pmod N).  Fix (D\ge1) and suppose

\[
G_d:=\gcd(N,2^d-1,3^d-1)=1\quad(1\le d\le D).
\tag{Q}
\]

The exact quantization assertion is:

1. For every (1\le d\le D), (g^d-1) is a unit modulo (N).
   Consequently (0) is the only target fixed by (g), and every nonzero
   target in (mathbb Z/Nmathbb Z) has a (Gamma)-orbit longer than (D).
2. For any (r\ge1) and fixed signs
   (epsilon_i\in\{+1,-1\}), let
   
   \[
   F(t)=\#\{(z_1,\ldots,z_r)\in\Gamma^r:
              \sum_i\epsilon_i z_i=t\pmod N\}.
   \]
   
   Then (F(ht)=F(t)) for every (h\in\Gamma), and the diagonal
   (Gamma)-action on the solutions at (t=0) is free.  Hence
   (|\Gamma|\mid F(0)), so (F(0)=0) or (F(0)\ge|\Gamma|>D).
3. Let (W_0(K,A)) be the binary words of length (A), weight (K),
   whose L2 carry is (0\pmod N).  Cyclic rotation preserves (W_0).
   Since (gcd(K,A)=1), every such word has full rotation period (A);
   therefore (A\mid |W_0|).  This is the admissible-word quantum; unlike
   the free quantum, it uses rotation rather than all of (Gamma).

This statement is sign-blind with respect to replacing (2^A-3^K>0) by
(3^K-2^A>0).  Its lens obligation is therefore only a dichotomy, never an
exclusion: the inhabited twin must realize the nonzero branch.  The forward
`+1` enters only in a future upper bound capable of beating the quantum.

What it would yield at the corner (using the already recorded (D=20000)
scan) is the exact free dichotomy (F(0)=0) or (F(0)>20000), and the
admissible dichotomy (|W_0|=0) or (|W_0|\ge A).  It does not itself decide
which branch holds.

