---
name: theory/models_computation/fixed_source_rigidity/L11279_aligned_shift_denominators
title: "L11279: coherent short-row sources have controlled denominators"
desc: "Aligned row vanishing forces the affine source recurrence; a long chain excludes negative 2-adic valuation, not positive integers."
tags: []
sources: []
id: L11279
statement: "Let p>q=2^a, a>=1, be coprime, and let 0<=c_i<=M be integer carries on consecutive windows of L rows and D+1 columns, D=3L. Set B=8(M+1)L^2 and assume MB<q^L. Suppose for each start m=0,...,K there is a real sigma_m annihilating every integral kernel row of weight <=R, where R>=B(p/q)^D. Then sigma_m is rational with reduced denominator <=Bp^D and q sigma_(m+1)=p sigma_m+c_m. If 2q^(K-j)>Bp^D, sigma_j has nonnegative 2-adic valuation. For each native ratio (9,8),(243,128),(2187,2048), K=4L satisfies this denominator test eventually; the same K shifts at one fixed positive integer original are all within the forced-vanishing radius whenever eta B p^(7L)<q^(8L), where u_i<=eta(p/q)^i."
status: proved
tier: 0
depends_on: ["L11278"]
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# L11279: coherent short-row sources have controlled denominators

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11279_aligned_shift_denominators/_proof|_proof]]: Author proof of coherent short-row sources have controlled denominators.

***

Each window uses its own actual segment of one carry tape. A common zero
means a zero for every row in the stated ball, not for a sampled basis.
The valuation of zero is +infinity. The conclusion does not assert that
all late endpoints of a finite chain are integral.

**Dependency roles.** [[theory/models_computation/fixed_source_rigidity/L11278_cheap_hankel_nonroot/_index|L11278 supplies a nonroot row with one spare degree]].
**Standing.** Author-recorded tier 0.

## How to verify

Read [_proof.md](_proof.md). From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|exact evidence describes its finite domains and controls]].
The argument is author-recorded; computation does not verify an asymptotic bound.

## Roadmap

The denominator conclusion is proved. Ordinary positive integers and
odd-denominator rational sources remain; [[theory/models_computation/fixed_source_rigidity/L11281_positive_integer_row_escape/_index|their cheap-row exclusion is open]].
