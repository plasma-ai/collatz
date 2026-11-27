---
name: theory/models_computation/fixed_source_rigidity/L11318_uniform_section_bank/_proof
title: "Proof of L11318"
desc: "Complete author argument for uniform analytic compression of the section bank."
tags: []
sources: []
created: "2026-10-30T00:45:26Z"
updated: "2026-10-30T00:45:26Z"
---

# Proof of L11318

***

**Standing.** Author-recorded, without independent review.

Let q<p<2q be coprime integers and fix one infinite positive ordinary
path q y_(j+1)=p y_j+(p-q)e_j, y_0=s>=1, with binary digits.
Put theta=p/q and

    F(z)=sum_(j>=0) z^y_j.

For M=q^L write its complete sections as

    F(z)=sum_(r=0)^(M-1) z^r F_(M,r)(z^M).

Remove just their constant terms, which together encode the actual prefix
below M, and at 0<t<1 define

    B_M(t)=sum_r (F_(M,r)(t)-F_(M,r)(0))
          =sum_(j:y_j>=M) t^floor(y_j/M).

Let b be the least positive integer with theta^b>=2. For every M>=s,

    t <= B_M(t) <= b t/(1-t).                                  (PB)

In addition, terms of degree at least K have total value at most
b t^K/(1-t), and the part of degrees 1,...,K-1 has at most
b ceil(log_2 K) monomials, counted across all sections, for integer K>=2.
These bounds are uniform in L. They also apply to a shifted positive path
once M is at least its new starting state; this does not erase the cost of
reaching that state from the original.

Proof. Since y_(j+b)>=theta^b y_j>=2y_j, each interval
[kM,(k+1)M), k>=1, contains at most b states. Summing the resulting
geometric series proves the upper and tail bounds. Each dyadic band
[2^h M,2^(h+1)M) likewise contains at most b states, proving the sparse
truncation bound. If J is the first crossing of M, then either y_J=M=s
or, using the integrality y_(J-1)<=M-1,

    y_J<=theta(M-1)+(theta-1)=theta M-1<2M.

Thus floor(y_J/M)=1 and its contribution is t. This proves the lower
bound and uses q<p<2q for all three native ratios and the 3/2 control.
For a finite prefix the upper bounds hold for its observed states; the lower
bound holds whenever the prefix reaches M. No infinite extension is inferred.

This is an actual uniform compression statement in the stated analytic norm.
It is not the paid useful quotient estimate. A term t^k in section r has
the original exponent Mk+r. Reassembly before evaluation at the integer 2
restores the term 2^(Mk+r). For that single term its absolute value equals
the full 2-adic divisor 2^(Mk+r); there is no strict small-integer inequality.
The residue label and the substitution z^M cannot be assigned zero price.
Evaluation at 1/2 instead introduces precisely the growing nonunit
denominator that the integer consumer would have to pay.

The original-source prefix cannot be discarded as an uncharged constant.
For the branch series of [[theory/models_computation/fixed_source_rigidity/L11314_fixed_source_branch_flow/_index|the finite flow identity]], it satisfies

    z D A_J+D B_J=z^(s+1)-z^(y_J+1).

Subtracting the source term leaves the full terminal monomial, not zero.
At z=2 that terminal again has absolute value equal to its complete 2-adic
divisor. The bank bound therefore supplies neither a primitive nonzero
affine form at the unchanged physical original nor the required useful row.
This is the exact failure of this direct analytic-to-integer lifting rule,
not a prohibition on signed combinations or a different priced functional.

The lower bound in (PB) also shows why multiplying this norm by the naive
branch fraction 2/q at every depth is not justified. Conditional on a
survivor, this bank does not decay to zero. A native theorem forcing such
decay would itself exclude that survivor; it is unproved here, not refuted
by the conditional lower bound. The actual q=2 infinite control satisfies
(PB), so the analytic estimate alone cannot be an exclusion mechanism.
