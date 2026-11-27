---
name: theory/models_computation/fixed_source_rigidity/L11319_absolute_fourier_envelope
title: "L11319: An exponential floor for the absolute Fourier envelope"
desc: "Complete-period Fourier mass bounds prevent the specified absolute interval envelope from reaching an orbit footprint."
tags: []
sources: []
id: "L11319"
statement: "For coprime p>q>=2 with q even, set c=p-q, a_i=-c p^(-i-1)q^i modulo q^n, f_n(h)=product_(i<n)|cos(pi h a_i/q^n)| and L_n=q^(-n)sum_h f_n(h). With m_q=cot(pi/(2q))/q and M_q=csc(pi/(2q))/q, m_q^n<=L_n<=M_q^n. The second moment is 2^(-n), and for q>2 the fourth moment is (3/8)^n. For integers 1<=X<q^n, the absolute interval envelope E(X,n) defined in the proof is at least (2m_q)^n-(2/q)^n; 2m_q>1 for q>=4."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T00:45:26Z"
updated: 2026-10-30T00:52:49Z
---

# L11319: An exponential floor for the absolute Fourier envelope

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11319_absolute_fourier_envelope/_proof|_proof]]: Complete author argument for an exponential floor for the absolute fourier envelope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is claimed.

For coprime p>q>=2 with q even, set c=p-q, a_i=-c p^(-i-1)q^i modulo q^n, f_n(h)=product_(i<n)|cos(pi h a_i/q^n)| and L_n=q^(-n)sum_h f_n(h). With m_q=cot(pi/(2q))/q and M_q=csc(pi/(2q))/q, m_q^n<=L_n<=M_q^n. The second moment is 2^(-n), and for q>2 the fourth moment is (3/8)^n. For integers 1<=X<q^n, the absolute interval envelope E(X,n) defined in the proof is at least (2m_q)^n-(2/q)^n; 2m_q>1 for q>=4.

Read [_proof.md](_proof.md) for the complete argument and its hypotheses.


## Roadmap

The stated result is complete at author-recorded scope. The
[[research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/_index|fixed-source functional sketch]]
distinguishes it from the unresolved useful-height and native-intersection
problems. No source-uniform shift, time or term-count height bound follows.

The [[research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence/_index|finite evidence]]
checks the listed identities and controls; it does not replace the all-orders
proof. From the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence/main.py
