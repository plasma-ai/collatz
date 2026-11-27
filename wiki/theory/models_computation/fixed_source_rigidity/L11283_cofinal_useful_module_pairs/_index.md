---
name: theory/models_computation/fixed_source_rigidity/L11283_cofinal_useful_module_pairs
title: "L11283: cofinal balanced useful pairs at one hypothetical binary source"
desc: "A full source-zero module supplies a simple-root differential, and state-series normal orders supply balanced degrees with the full primitive bill."
tags: []
sources: []
id: L11283
statement: "Let p>q>=2 be coprime, c=p-q, and suppose one y0 in Z_(>0) has an infinite integer path q y_(j+1)=p y_j+c e_j with e_j in {0,1}. Put beta=q/p and H_n=(y_(i+j+1))_(0<=i,j<n). There are unbounded n with det H_n!=0. For each such n>=2, set M=2n-1 and E_M=sum_(j<M)e_j X^j. The full Q[X]-module V_M of pairs (A,P) satisfying A E_M-P=0 mod X^M and p y0 A(beta)+c P(beta)=0 has a row-addition basis with both pivot degrees n and determinant c X^M(pX-q). Its basis differential, reduced modulo V_M and multiplied by its complete clearing/content factor t=D0/g>0, is a primitive integral pair of degree d<=n-1 and precision m=2n-2. It has G=p y0 A(beta)+cP(beta)=-t c^2 p beta^M!=0. The integer Z=p^d G is nonzero and divisible by q^m. Its full absolute bill B=p^d[p y0 H_beta(A)+c H_beta(P)] satisfies B>=|Z|>=q^m, and h=t c^2 q p^(d+1-M)=|Z|/q^m is a positive integer. Here H_beta(F)=sum_i |f_i|beta^i. No uniform primitive-height upper bound is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# L11283: cofinal balanced useful pairs at one hypothetical binary source

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11283_cofinal_useful_module_pairs/_proof|_proof]]: Author proof of cofinal balanced useful pairs at one hypothetical binary source.

***

The conclusion is conditional on one hypothetical infinite positive
integer binary path. The finite-module identities hold for arbitrary
integral finite paths with nonzero c, without binary or positivity assumptions.
The source is never replaced by a lift realizing a different prefix.

**Standing.** Author-recorded tier 0; this is a partial construction,
not a proof excluding that hypothetical path. The polynomial derivative
here is in X at beta and is distinct from an affine source derivative.

## How to verify

Read the self-contained [_proof.md](_proof.md): full module, reduction,
normal indices, and complete primitive price. The evidence covers 48 finite
paths, 13 normal orders, and the infinite 3/2 control's finite prefixes.
From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|exact evidence describes its finite domains and controls]].
The argument is author-recorded; computation does not verify an asymptotic bound.

## Roadmap

The useful value and cofinal balanced degree are proved under the stated
hypothesis. [[theory/models_computation/fixed_source_rigidity/L11284_binary_primitive_remainder_height/_index|The binary-specific primitive-height estimate remains open]].
No bound on the gaps between normal orders, no uniform shifted price,
and no map to a different native graded module is asserted.
