---
name: theory/models_computation/sparse_transport/L5155_shifted_head_transport
title: "L5155: a shifted sparse head with every valuation tail"
desc: "A literal 22-letter predecessor gives an injective core reassignment and a bounded occupation correction on its complete congruence domain."
tags: []
sources: []
id: L5155
statement: "Use X,Q,L,D and pi from L5150 and put H(j,v)=2^j v-1. Set A=2^22, M=3^14, K=339257 and c=M+16K. On E_W={(r,v) in D:2^(r+22)v=c mod M}, let s=v3(2^(r+18)v-K)-14 and P(r,v)=(4+s,(2^(r+18)v-K)/3^(14+s)). Then s>=0, P maps E_W injectively into D, H(Px)+1<(A/M)(H(x)+1), and Q^5(P(r,v))=(r+1,v). There are explicit finite signed vectors k_x with delta_x-delta_Px=(I-L)k_x and ||k_x||_1<=8. Thus every nonnegative g in ell1 supported on E_W satisfies g-P_*g=(I-L)K_g, ||K_g||_1<=8||g||_1 and sup_N ||w_N(g)-w_N(P_*g)||_2<=16||g||_1, where w_N(g)=sum_(t<N)L^t g. A target (h,u) has a preimage exactly when h>=4 and Z=K+3^(h+10)u gives r=v2(Z)-18>=2 and (r,Z/2^(r+18)) in D; this is its unique preimage."
status: proved
tier: 0
lean: Collatz.L5155.claim
depends_on: [L5150]
created: 2026-10-26T16:40:00Z
updated: 2026-11-23T16:45:28Z
---

# L5155: a shifted sparse head with every valuation tail

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5155_shifted_head_transport/_proof|_proof]]: A fixed legal inverse word, its neighboring-burst merger, and its complete positive pushforward.

***

**Dependency role.**
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]]
supplies the burst quotient X, Q, L, D and pi used to state and close the
head. The [proof](_proof.md) derives from those definitions the
neighboring-state merger and the burst facts it uses, and gives its complete
domain, incoming formula and correction, including arbitrary evolved positive
source weights.

The proof is author-recorded. The declaration named in the `lean:` field,
`Collatz.L5155.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the card is author-recorded (tier 0). The Lean
proof uses the burst quotient, the mergers and the pushforward contraction of
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]].
No independent review is claimed.
The map acts on its stated congruence domain, not on every core state.
It preserves each source weight rather than assigning a new weight at its image.

## Roadmap

The head and its transport inequality are proved. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/head_grammar|head grammar]]
explains the failure of ungated reuse and the missing global coverage.

## Verification

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py

The shared evidence replays the literal head, prescribed valuation tails,
incoming reconstruction, finite chains and signed correction vectors.
