---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/parity_quota_extinction/evidence/cylinder_obstruction
title: Finite-cylinder obstruction for cone-aware operator definitions
desc: |
  The cylinder lemma: every negative strict-EXACT rail edge has a
  positive exact lift realizing the same finite cylinder, so no
  existential-lift finite-cylinder state space excludes the rails;
  with the exhaustive 608-pair, 4,240-edge verification record.
tags: []
sources: []
created: 2026-07-31T06:35:17Z
updated: 2026-07-31T06:36:26Z
---

# Finite-cylinder obstruction for cone-aware operator definitions

***

This note records an obstruction to the finite-cylinder instantiation, not
an impossibility theorem for arbitrary finite operators.

## Lemma

Let \(z_0,\ldots,z_{\ell-1}\in\mathbb Z_2\cap\mathbb Q_{<0}\) be a
strict-EXACT periodic rail with

\[
 z_{i+1}=\frac{3^{d_i}z_i}{2^{1+d_i}}+1,\qquad
 v_2(z_i)=1+d_i,
\]

and \(z_\ell=z_0\).  Fix any finite precision \(K>\max_i(1+d_i)\).
For every rail edge there is a positive integer \(n_i\) which has the
same input cylinder as \(z_i\) through the precision needed by that edge,
and whose exact integer image has the same output cylinder as
\(z_{i+1}\) modulo \(2^K\).

### Proof

Set \(e_i=1+d_i\), and take the least positive residue

\[
 n_i=[z_i]_{2^{K+e_i}}\in\{1,\ldots,2^{K+e_i}-1\}.
\]

The denominator of \(z_i\) is odd, so this residue is defined.
Since \(v_2(z_i)=e_i<K+e_i\), one has \(v_2(n_i)=e_i\).  Therefore

\[
 n_i' = 3^{d_i}(n_i/2^{e_i})+1
\]

is a positive integer.  Reduction modulo \(2^K\) commutes with the
displayed division because the input agreement was taken \(e_i\) bits
deeper, and hence

\[
 n_i'\equiv z_{i+1}\pmod {2^K}.
\]

If the finite state also records a conductor phase modulo a fixed
integer and demands a canonical cone \(n<3^D\), choose \(D\) in the
recorded phase class sufficiently large.  Thus every individual rail
edge is indistinguishable from an exact positive-cone edge by any fixed
cylinder/phase test.  ∎

## Consequence for the posed operator

An existential-lift finite quotient cannot **exclude** any such rail
without also excluding a genuine positive lift of one of its edges.
Adding finitely truncated fuel, pattern memory, or conductor phase does
not change the argument: increase the input precision by the finite
amount read by the state.

A normalized weight could still assign product \(<1\) around the abstract
cycle, but finite-cylinder data forces it to assign the same local weight
to the positive realizers above.  The route has not specified a
faithfulness inequality saying how much mass a real positive transition
must retain.  Consequently “price below growth \(1\)” is underdetermined:
arbitrarily damping every edge would pass K-a/K-b while destroying the
counting meaning.  A valid repair needs either

1. path-coherent unbounded Archimedean information (height/cone slack),
2. an end marker on the complete finite digit string, or
3. an explicit lower/normalization law tying weights to exact positive
   path counts.

The first two are non-finitary at the configuration level.  End-marked
exact strings do exclude every negative rational rail by domain and
preserve the fuel identities under exact decoding, but their
configuration space is the countable set of all finite words, not the
literal finite state space demanded by P-c.  This is the precise point at
which the YAH stage-(a) probe in P-d departs from the dead finite-cylinder
shape.

The runnable companion `probe_cylinder_obstruction.py` exhausts every
rotation in the filed period-\(\le8\) rail census and \(K=9,\ldots,16\),
checking the positive-lift construction edge by edge with exact integers.

