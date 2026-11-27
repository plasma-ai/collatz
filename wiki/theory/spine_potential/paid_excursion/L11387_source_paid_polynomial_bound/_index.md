---
name: theory/spine_potential/paid_excursion/L11387_source_paid_polynomial_bound
title: "L11387: A source-paid polynomial inequality and delayed consumer"
desc: "Exact endpoint integrality pays polynomial approximation only when its original-source evaluation is nonzero."
tags: []
sources: []
id: L11387
statement: |
  Let p>q>1 be coprime integers, c and N positive integers, and
  qZ_(j+1)=pZ_j+c e_j for 0<=j<N, with every Z_j a positive
  integer and e_j in {0,1}. Put beta=q/p and F_N=sum_(j<N)e_j z^j.
  For integer P,Q of degree at most D>=0 with
  QF_N-P=0 modulo z^N, put Qhat=p^D Q(beta), Phat=p^D P(beta),
  A=pZ_0 Qhat+c Phat, H=max(|coefficients of P and Q|), and
  S_D=sum_(j=0..D) q^j p^(D-j). Then q^N divides A and
  |A|<=H(pZ_0+c)S_D. If A is nonzero, q^N<=H(pZ_0+c)S_D.
  In particular, if q^4>p^3, no infinite such orbit at one fixed
  positive Z_0 admits, along unbounded n, integer polynomials
  deg P_n,deg Q_n<=3n, Q_n=C_n+z^n R_n with C_n>0,
  Q_n F-P_n=0 modulo z^(4n), log(H_n/C_n)=o(n), and
  limsup log(H_n)/n < log(q^4/p^3), where F=sum_(j>=0)e_j z^j
  and H_n is the full coefficient height of P_n,Q_n.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:24:15Z
---

# L11387: A source-paid polynomial inequality and delayed consumer

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11387_source_paid_polynomial_bound/_proof|_proof]]: A denominator-localized endpoint identity, its integer lower bound, and a real sign argument for delayed polynomials.

***

This is an author-recorded conditional theorem, tier 0. Read the
[complete proof](_proof.md). It supplies no polynomials with the
stated asymptotic height. The
[[theory/spine_potential/paid_excursion/L11389_native_delayed_polynomial_lifting/_index|native lifting assertion]]
is an open possible supplier, not a premise proved by finite linear
algebra.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|exact evidence]]
retains the complete endpoint identity, every coefficient, source
admission and terminal, and source-zero and opposite-sign controls.
Finite checks do not certify the conditional asymptotic hypothesis.
No independent examination is claimed.

## Roadmap

The inequality and its conditional consumer have no open proof
obligation at author standing. Constructing appropriately cheap
integer polynomials at unbounded horizons of one actual original
is the exact missing input; a nonzero coefficient vector alone
does not suffice.
