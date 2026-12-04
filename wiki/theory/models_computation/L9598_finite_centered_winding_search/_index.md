---
name: theory/models_computation/L9598_finite_centered_winding_search
title: "L9598: finite exact search for direct centered windings"
desc: "Ordinary source valuations and the complete height bound give a finite complete decision procedure for dyadic centered partners of all repeated displays, without guaranteeing a partner."
id: L9598
statement: "Suppose w is the full word of a nonterminal positive integer 3x+1 shortcut cycle, of type (p,k) and complete maximum M. All strictly lower native same-type partners of repeated displays w^r whose initial phase is Y=1+2^m(X-1) or Y=1+(X-1)/2^m at a source phase X, m>=1, can be decided by finitely many trials: expansion requires 2^m(X-1)<M-1 and contraction requires m<=v2(X-1). Follow each ordinary trial below M until exit or repetition. Retain precisely a return to Y with least period q, odd count l, and lp=kq. Then r=lcm(p,q)/p<=M-1 supplies a same-type display v with S(v)=aS(w^r)+(1-a)(2^(pr)-3^(kr)), where a is the chosen dyadic scale. Every retained unit output is nonterminal. This procedure is complete for that direct family but does not assert nonemptiness. At native offset 45853, source word 0110011111101000 and target word 11010000111100011111011011010010 give a genuine least-period increase from 16 to 32 and maximum decrease 927362 to 839090; all one-source-period dyadic centered descending partners at every source cut and every m>=1 are absent."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:45:00Z
updated: 2026-10-28T16:05:50Z
---

# L9598: finite exact search for direct centered windings

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9598_finite_centered_winding_search/_proof|_proof]]: Source valuations bound all initial scales; fewer than M ordinary labels decide every direct orbit, and an exact period-doubling certificate separates one traversal from all windings.

***

**Standing.** Author-recorded decision theorem and exact native-offset
witness, with the complete [proof](_proof.md). The finite trial set
can be empty or contain no accepted output. Neither the theorem nor
the witness supplies an arbitrary unit-source descent.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/winding_search|winding and scale analysis]]
gives the complete one-period exclusion certificate and the larger
6-smooth scale repair. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/affine_states|state recurrence]]
explains why odd count can change in one traversal and close only
after the second. Eventual-state schemes are outside the direct
initial-phase family quantified here.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/evidence/main.py

The evidence reconstructs both full native cycles, their least periods,
the entire larger divisor, and every admissible one-period trial.
The infinite-family completeness is proved by the finite-label argument,
not by imposing a search cutoff on r.

## Roadmap

- [x] Complete initial-scale and winding bounds for the direct unit-source family.
- [x] Native period-doubling witness and complete one-period dyadic exclusion.
- [ ] Prove source-forced nonemptiness or construct a broader successful family.
