---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/orbit_obstruction
title: D1-only no-shrink lemma
desc: |
  The D1-only no-shrink lemma: D1 moves preserve signed mass in every
  coset of Z*(A,-K); the K carry coordinates occupy K distinct
  unit-mass cosets, terminal states are D1-irreducible with l1 norm
  at least K, and only the zero-mass high-pair cosets cancel. A
  second coset-crossing relation is required for any shrinkage.
tags: []
sources: []
created: 2026-07-31T16:58:06Z
updated: 2026-07-31T16:58:06Z
---

# D1-only no-shrink lemma

***

**Lemma (candidate proof, elementary).** Fix a cell `(K,A)`. Under D1 and its
inverse, a monomial coordinate `(a,b)` can move only inside its lattice coset

`(a,b) + Z*(A,-K)`.

Consequently the signed coefficient sum in each such coset is invariant. Every
coset meeting `Z_{>=0}^2` has a unique representative whose 2-exponent lies in
`[0,A)`: repeatedly replace `(a,b)` by `(a-A,b+K)` while `a>=A`. Uniqueness
follows because two representatives with 2-exponents in `[0,A)` cannot differ
by a nonzero multiple of `(A,-K)`.

For a staircase residual, all coordinates `(q_i,K-i)` already lie in the
fundamental rectangle `[0,A) x [0,K)`. They occupy distinct D1 cosets: the
difference of two such coordinates has both coordinate magnitudes strictly
less than `A` and `K`, so it cannot equal a nonzero multiple of `(A,-K)`.
Each coset has signed mass `+1`. Therefore every D1-equivalent multiset has at
least one occurrence in each of these `K` cosets and l1 norm at least `K`.
Moreover the residual itself admits neither orientation of D1: no term has
2-exponent at least `A`, and no term has 3-exponent at least `K`.

In the full closure lift, each high pair `(A+b,0)` and `(b,K)` occupies one D1
coset with opposite signs. The canonical rewrite cancels precisely these
zero-mass cosets, leaving the `K` irreducible carry cosets. Thus D1 alone can
never create a descent below `K` terms or merge two staircase terms. Any useful
bounded-family theorem must introduce a second relation that crosses the D1
cosets; merely iterating `2^A <-> 3^K` cannot shrink the normal family.

`orbit_audit.py` checks the invariant, cancellation, distinct-coset count, and
irreducibility on all 18 closing lifts in the filed census. This finite check is
illustrative; the paragraph above is the general proof.

