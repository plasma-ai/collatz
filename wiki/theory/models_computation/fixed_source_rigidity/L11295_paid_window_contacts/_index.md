---
name: theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts
title: "L11295: window contacts with full original-source prices"
desc: "Balanced and unbalanced window relations retain the original bank and compare their coefficientwise polynomial and state prices within a fixed-source factor."
tags: []
sources: []
id: "L11295"
statement: "Let p>q>=2 be coprime integers with q a power of two, c=p-q, and q*y_(j+1)=p*y_j+c*e_j on one positive integer path with binary e_j. For a rational row lambda supported in 0,...,R, R>=1, put Phi=sum lambda_r*y_r and suppose sum lambda_r*e_(r+i)=0 for 0<=i<k. With A=sum lambda_r X^(R-r), P=(AE)_{<R}, beta=q/p, one has AE-P=0 mod X^(R+k), deg A<=R, deg P<=R-1, and q^R*Phi=p^R*A(beta)*y0+c*p^(R-1)*P(beta). For B=p^R*y0*H_beta(A)+c*p^(R-1)*H_beta(P) and W=sum |lambda_r|*y_r, B<=q^R*W<=(1+1/y0)*B. Integral lambda gives q^k dividing Phi. At an integer chart y0=(aN+b)/h with N,h>0 the full original form is (a*alpha,b*alpha+h*eta), so the comparison remains valid after multiplication by h, coefficient clearing and division by its entire nonzero affine gcd. Balanced degree-d contact at shift s corresponds to windows s+1,...,s+d+1 of length d-1 and has the analogous factor 1+1/y_s."
status: "proved"
tier: 0
lean: Collatz.L11295.claim
depends_on: []
created: "2026-10-29T12:30:00Z"
updated: 2026-12-09T08:08:24Z
---

# L11295: window contacts with full original-source prices

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_proof|_proof]]: Balanced and unbalanced window relations retain the original bank and compare their coefficientwise polynomial and state prices within a fixed-source factor.

***

**Standing.** Author-recorded proof, tier 0. The `lean:` field,
`Collatz.L11295.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); no `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and the
tier stays as recorded. No independent examination, eventual height
estimate or positive-survivor exclusion is claimed.

The balanced specialization compares directly with [[theory/models_computation/fixed_source_rigidity/L11288_paid_odd_quotient_norm/_index|the existing fully normalized odd-image norm]]. It preserves its original image and complete content; it is not a new height estimate.

The [[research/models_computation/source_arithmetic_tools/rigidity/window_quotients|window quotient sketch]] retains the
exact remaining source-dependent price and consumer gaps.

## How to verify

Read [_proof.md](_proof.md), then run:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --windows-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|finite evidence]] preserves its exact
inputs, full original affine contents and rational optimization bounds.
Finite checks do not establish an infinite or eventual upper estimate.

## Roadmap

The stated balanced and unbalanced window-relation price comparison is closed at author standing (tier 0), with `Collatz.L11295.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Supply the remaining source-dependent height estimate and consumer input in [[research/models_computation/source_arithmetic_tools/rigidity/window_quotients|the window-quotients sketch]].
