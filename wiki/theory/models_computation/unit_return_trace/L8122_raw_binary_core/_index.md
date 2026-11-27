---
name: theory/models_computation/unit_return_trace/L8122_raw_binary_core
title: "The raw binary recurrent core and the anchored return series"
desc: "All raw power traces factor through the cyclic lattice quotient; an anchored insertion recovers the exact return height."
id: "L8122"
statement: "Let m>=3 be odd, Q_i positive even, gcd(m,prod Q_i)=1, and D=prod Q_i-m^r nonzero. The raw binary map C on B=prod{0,...,Q_i+m-2} has exactly abs(D)+1 periodic states, with trace(C^j)=1+gcd(2^j-1,abs(D)). For D>0, C^n(Q) reaches b=Q-1 if and only if x=L^(-1)1 is integral; its first hit time is bitlength(max x_i). Still assuming D>0, for J(e_b)=e_Q and J zero on the other basis vectors, sum trace(C^n J) z^n is z^bitlength(max x_i)/(1-z) for an integral x and zero otherwise."
status: "proved"
depends_on: ["L8120"]
tier: 0
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# The raw binary recurrent core and the anchored return series

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8122_raw_binary_core/_proof|_proof]]: All raw power traces factor through the cyclic lattice quotient; an anchored insertion recovers the exact return height.

[[theory/models_computation/unit_return_trace/L8122_raw_binary_core/evidence/_index|evidence/]]: Exact construction checks and retained inputs for the stated clauses.

***

The raw map retains the integer transient states before stabilization. Nevertheless its unweighted power traces see only the recurrent core. The anchored insertion retains the actual maximum height, but its value is the integrality condition to be excluded; the identity itself supplies no dyadic exclusion.

The threshold-10 and both production-five controls reach their return boundary. Both negative-cycle controls are retained with negative \(L^{-1}\mathbf1\) and their reverse legal executions. Dropping coprimality is false: \(Q=(6,2),m=3\) has six periodic states instead of four.

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120]] supplies the cyclic lattice presentation and the positive-conductor least-action argument used only in the anchored return implication.

## How to verify

Read _proof.md. The [executable evidence](evidence/_index.md) gives the exact finite scope and runs from an ordinary clone.

## Roadmap

The stated construction or obstruction is complete at author-recorded standing. It does not exclude nonterminal Collatz cycles. The [[research/models_computation/unit_return_trace/_index|research argument]] gives the consumer, controls and remaining gap.
