---
name: theory/models_computation/fixed_source_rigidity/L11310_finite_geometric_consumer
title: "L11310: a finite source-sensitive geometric consumer"
desc: "A finite real-tail guard forces a nonzero integer value, with every endpoint and the complete original affine content retained."
tags: []
sources: []
id: "L11310"
statement: "Let p be odd and q>=2 be a power of two, with p>q, c=p-q, r=p/q, and let a binary word of length R+k define H_(j,i)=e_(j+i). For a nonzero integer contact lambda in ker H^t write Lambda(X)=sum lambda_j X^j and ||lambda||_pm=max(sum lambda_j^+,sum lambda_j^-). At any real source s>=L0>0, L0|Lambda(r)|>=(q/p)^k||lambda||_pm implies Phi=sum lambda_j y_j(s)!=0 for the formal recurrence q y_(j+1)=p y_j+c e_j. If its endpoints through R+k are ordinary integers, q^k divides Phi and W=sum |lambda_j|y_j>=q^k, while W<||lambda||_1(s+1)r^R. At shift m on one original chart y0=(a n+b)/h with h>0, the complete pair A=a p^m alpha, B=b p^m alpha+h Gamma_m, alpha=q^R Lambda(r), Gamma_m=sum lambda_j(q^(m+j)y_(m+j)-p^(m+j)y0)q^(R-j), has value h q^(m+R)Phi_m. For its full gcd g>0, K=(m+R+k)v2(q)+v2(h)-v2(g) and P=h q^(m+R)W/g satisfy P/2^K=odd(h)W/(odd(g)q^k)."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T22:04:17Z"
updated: 2026-10-29T22:09:38Z
---

# L11310: a finite source-sensitive geometric consumer

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11310_finite_geometric_consumer/_proof|_proof]]: Complete author argument, with the original-source and finite-scope limitations retained.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean proof is claimed.

A finite real-tail guard forces a nonzero integer value, with every endpoint and the complete original affine content retained.

Read [[theory/models_computation/fixed_source_rigidity/L11310_finite_geometric_consumer/_proof|the complete argument]]. The
[[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/_index|source-sensitive acquisition sketch]] distinguishes
this proposition from the remaining original-source rigidity problem.

## Roadmap

The stated proposition is complete. Its finite controls are replayed by
the [[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence/_index|focused evidence]], whose finite scope
does not certify an unbounded acquisition statement. The general useful-row
supplier, uniform shifts and transfers to other orbit classes remain open.

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence/main.py
