---
name: theory/models_computation/L9623_formal_cycle_certificate/_proof
title: "Argument for L9623"
desc: "formal affine cycle certificates are powers of formal descendants."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:15:00Z
---

# Argument for L9623

***

Use the numerator notation of L9622. First prove the cofactor fact, which
does not need gcd(p,k)=1. For r>=2 put

    Psi_r(U,V)=(U^r-V^r)/(U-V).

A type-(rp,rk) word T satisfies Psi_r(X^p,Y^k)|S_T if and only if T=u^r
for a type-(p,k) word u. The forward identity for a power follows by
affine composition. Conversely, reduce S_T modulo X^p-zeta*Y^k for
every nontrivial r-th root zeta of unity. At X-residue a, 0<=a<p, its
coefficient is P_a(zeta), where

    P_a(Z)=sum_{s_j=a+i*p} Z^i Y^(i*k+r*k-1-j).

The degree in Z is below r, and P_a vanishes at every nontrivial r-th
root. It is therefore c_a(Y)*(1+Z+...+Z^(r-1)). At each position there
is at most one one, so each coefficient is either zero or one monomial.
All positions a,a+p,...,a+(r-1)*p are consequently present together or
absent together. When present, equal Y-exponents force rank differences
k. Thus each length-p block is the same word u. Divisibility in the
Laurent ring is equivalent because Psi_r is prime to XY. The case r=1
is tautological.

Now D0=X^p-Y^k is irreducible in A by L9622, and coprime to S_w.
Indeed a nonzero numerator has X-degree below p and D0 is prime to XY.
If D0 does not divide D_T=X^P-Y^K, clearing the proposed affine identity
forces D_T|S_T, impossible by its X-degree below P. The lattice
description shows D0|D_T exactly when (P,K)=r(p,k), r>=1. In this case
D_T=D0*Psi_r and clearing denominators forces Psi_r|S_T. The cofactor
fact gives T=u^r. Cancelling it leaves

    S_u=f0*D0+f1*S_w.

Modulo D0 this is exactly s_w|s_u in Z[t^+-1]. Conversely lift the
Laurent quotient s_u/s_w through the coordinate isomorphism; the
difference S_u-f1*S_w is a multiple f0*D0. This constructs the identity.

For the polynomial extension let z=S_w/D0. If sum_i f_i*z^i has pole
order at most one along D0 and its largest degree is n>1, clearing
denominators and reducing modulo D0 shows D0|f_n, because S_w is a
unit in the fraction field of A/(D0). Replace f_n*z^n by
(f_n/D0)*S_w*z^(n-1) and repeat. The result is affine. The target
denominator has at most a simple pole, so this applies.

## Scope

The positive odd-count hypotheses exclude the all-zero numerator.
Conditional inversions after evaluating at (2,m), phase labels, floors
and inequalities are outside this theorem. L9626 gives a concrete
smaller native target outside formal descendants and two other sufficient
certificate classes. Thus formal classification is not a classification
of arithmetic selection.

The finite evidence independently reduces every word in seven declared
small signatures: 16956 words in total. This checks the cofactor argument;
the root-of-unity proof establishes its unrestricted scope.
