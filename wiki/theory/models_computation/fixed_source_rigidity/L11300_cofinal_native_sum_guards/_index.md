---
name: theory/models_computation/fixed_source_rigidity/L11300_cofinal_native_sum_guards
title: "L11300: cofinal native coefficient-sum guards"
desc: "Difference Hankel units supply cofinal useful GE rows, without supplying the full primitive conductor or an upper price."
tags: []
sources: []
id: "L11300"
statement: "Let q y_(i+1)=p y_i+(p-q)e_i, e_i in {0,1}, be an infinite positive ordinary integer path with (p,q)=(243,128) and y_i=106 mod115. At every fixed shift s and for each ell in {5,23}, there are cofinally many k with det(e_(s+i+j+1)-e_(s+i+j))_(i,j<k) nonzero mod ell. For each such k the (k+1)-by-k digit-window matrix H has a primitive integral left-kernel row lambda with coefficient sum a unit mod ell, so Phi=sum lambda_r y_(s+r) is nonzero and q^k divides Phi. The guard alone does not preserve the ambient original conductor: at N=572071,word01,k=1,lambda=(1,0), the full affine gcd is128 and the primitive valuation is9 rather than ambient16."
status: "proved"
tier: 0
depends_on: ["L11292", "L11295"]
created: "2026-10-29T16:00:00Z"
updated: 2026-10-29T16:12:35Z
---

# L11300: cofinal native coefficient-sum guards

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11300_cofinal_native_sum_guards/_proof|_proof]]: Difference Hankel units supply cofinal useful GE rows, without supplying the full primitive conductor or an upper price.

***

**Standing.** Author-recorded proof, tier 0. The uniform fixed-source
rigidity theorem remains open; no independent examination is claimed.

[[theory/models_computation/fixed_source_rigidity/L11292_effective_odd_order_gaps/_index|Ordinary-source nonperiodicity]]
supplies the obstruction to a permanent finite-field recurrence. The
first-discrepancy argument is rederived below over both odd fields.
[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|Paid window identities]] supply
divisibility and the full original pullback. The guard is only a
coefficient-sum guard; it is not the complete native image condition.

## Roadmap

The [_proof.md](_proof.md) gives the complete argument and exact scope.
The [[research/models_computation/source_arithmetic_tools/rigidity/useful_rows/_index|useful-row sketch]] explains its role and the
remaining source-conditioned estimate.

## How to verify

Read the proof and, from the repository root, run:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/useful_rows/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/useful_rows/evidence/_index|evidence page]] specifies the finite
input domains, exact witnesses, arithmetic and reduced-check option.
The computation does not establish an unbounded height estimate.
