---
name: theory/models_computation/fixed_source_rigidity/L11286_bordered_hankel_content
title: "L11286: bordered carry determinant with full original content"
desc: "An affine Hankel determinant identity with its forced scalar, extra valuation, shifted source chart and odd cofactor price."
tags: []
sources: []
id: L11286
statement: "Let p>q>=2 be coprime, c=p-q, and let q*y_(j+1)=p*y_j+c*e_j be a finite integral path through y_(2n-1), n>=1, with arbitrary integer e_j. Set Delta_n=det(y_(i+j+1))_(0<=i,j<n), delta_n=Delta_n/c^(n-1), D=det(q*e_(i+j)-p*e_(i+j-1))_(1<=i,j<n), and B_j=q^j*y_j-p^j*y0, with empty determinant 1. Then delta_n is integral and det(p^(i+j+1)*Y+B_(i+j+1))=q^((n-1)^2)*c^(n-1)*(p*D*Y+q^(2n-1)*delta_n-p*y0*D). At shift s and chart y0=(a*N+b)/h, the complete affine pullback has value h*q^(s+2n-1)*delta_(n,s); after its full gcd g is removed, its exact nonzero valuation is (s+2n-1)*v2(q)+v2(h)+v2(delta)-v2(g). If q is a power of 2 and delta is odd, reducing D/delta=r/t with t>0 gives primitive local value with odd part t/gcd(p,t), and surviving valuation (2n-1)*v2(q)-v2(gcd(r,q^(2n-1)))."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:24:30Z
---

# L11286: bordered carry determinant with full original content

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11286_bordered_hankel_content/_proof|_proof]]: An affine Hankel determinant identity with its forced scalar, extra valuation, shifted source chart and odd cofactor price.

***

**Standing.** Author-recorded tier 0. The argument is not independently verified.

## How to verify

Read the self-contained [_proof.md](_proof.md), including its scope and content calculations.
The finite checks run from the repository root:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --quotient-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|evidence page specifies the checked finite domains]]. Finite checks supply no eventual source bound.

## Roadmap

The identity and all primitive prices are proved at author scope. They give no primitive norm upper bound. [[theory/models_computation/fixed_source_rigidity/L11287_unit_contact_conductor/_index|The full contact-lattice parity selector supplies useful forms whose conductor cannot collapse]], while its same-source height remains open.
