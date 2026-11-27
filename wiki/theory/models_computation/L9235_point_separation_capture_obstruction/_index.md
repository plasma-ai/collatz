---
name: theory/models_computation/L9235_point_separation_capture_obstruction
title: "Single-center separation does not force window capture"
desc: "A positive-dimensional generic-center obstruction separates a pointwise height bound from actual capture occurrence."
tags: []
sources: []
id: "L9235"
statement: "Let d>0 solve 2^(-d)+2^(-3d)=1, and use the literal o,u,p map and inverse-head counts below. There is a set of even 2-adic theta of Hausdorff dimension at least d such that v2(m-theta)<m for all sufficiently large positive even integers m, yet for infinitely many positive even h every prefix of binary count at most h+2 of Z_theta(h)=-1-3^(h-theta-1) has no inverse loop from T(-1) to -1 with b_G=b_T and a_G>a_T. At those h no reduced paying -3 head exists after any such prefix of binary count at most floor((h-12)/3). With L_theta=-3^(-theta-3) and A_h(theta)=(exp(2^(h+3)L_theta)-1)/2^(h+3), the exact recurrence A_(h+1)=A_h+2^(h+2)A_h^2 and v2(A_h-L_theta)=h+2 also hold; A_0=1 and ordinary-integer orbit realizability are not asserted."
status: "proved"
depends_on: ["L9233", "L9234"]
tier: 0
created: 2026-10-28T03:46:30Z
updated: 2026-10-28T03:46:30Z
---

# Single-center separation does not force window capture

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9235_point_separation_capture_obstruction/_proof|_proof]]: A separated-run count obstruction, its Cantor coding and centers avoiding point exceptions while entering bad windows.

***

The words and counts use [[theory/models_computation/L9234_fixed_tail_capture_normal_form/_index|the exact literal consumer and its fixed-tail normal form]].
The proof uses [[theory/models_computation/L9233_exact_cofactor_centers/_index|the exponent similarity and cofactor precision calculation]]
for the generic centers, without imposing the arithmetic normalization of the
specific integer recurrence.

An inverse loop is tested on a formal dyadic shadow. A paying full head means
the ratio criterion for the unchanged \(q=12\) original, subject to its guard
budget; excluding the formal head also excludes the literal instance.

The distinguished set consists of tails beginning `uo`, using only `o,u`,
with no adjacent `uu`. Every such finite prefix has no positive-excess loop.
Its periodic rational examples include \(-4\) and \(-20/11\). These are
controls on the shadow language, not positive integer counterexamples.

This proposition does not refute the specific eta estimate or convergence.
It refutes the generic implication from point separation and the two displayed
cofactor identities to eventual loop capture in the limiting precision window.

**Standing.** Author-recorded proof, tier 0. No independent verification or formal proof is claimed.

## How to verify

Read [_proof.md](_proof.md). The
[[research/cofactor_approximation/evidence/_index|shared evidence page]] specifies the finite checks
and their limits. From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/evidence/main.py
```

## Roadmap

The stated proposition is proved at author-recorded standing. The
[[research/cofactor_approximation/_index|conditional convergence sketch]] keeps its approximation,
actual-cofactor transport and universal occurrence obligations separate.
