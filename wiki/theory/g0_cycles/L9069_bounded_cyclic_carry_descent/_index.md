---
name: theory/g0_cycles/L9069_bounded_cyclic_carry_descent
desc: "A closed bounded integer carry constructs a strict same-cell target from a complete binary source."
tags: []
sources: []
id: L9069
statement: |
  Let w=(e_i) be a primitive positive binary exponent word, cut
        at its actual minimum, with D>0, G=gcd(N,D), delta=D/G and
        native odd integer phases X_i=delta*x_i. Choose c_0 divisible by4,
        0<c_0<2X_0. Put p_i=c_i mod2 and require positive integer carries,
        c_i not congruent2 modulo4, satisfying
        2^e_i c_(i+1)=3c_i+delta*p_i and c_K=c_0.
        Then f_i=e_i+p_i-p_(i+1) defines a positive-exponent target with
        the same K,A, native phases Y_i=(2X_i-c_i)/2^(1-p_i), and smaller
        primitive rank(A-K,b,min x). It satisfies G|N(f), with exact gcd G
        iff gcd(Y_0,delta)=1. In particular any accepted nonzero carry on
        an ordinary unit source supplies a strict ordinary target.
  Every positive odd integral same-cell target for 3Y+delta whose prefix
  division deficits are bits p_i in{0,1}, p_0=p_K=0, and whose native
  value at this cut is smaller than X_0,
        gives such a carry. This is a finite decision, not an existence theorem.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:02:47Z
---

# theory/g0_cycles/L9069_bounded_cyclic_carry_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9069_bounded_cyclic_carry_descent/_proof|_proof]]: A closed bounded integer carry constructs a strict same-cell target from a complete binary source.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
contains the argument at this standing. Exact computations are author evidence,
not independent verification or a proof of the arbitrary ordinary-source supplier.

**Conventions and scope.** An exponent word has positive integer entries. Its affine map is F_w(x)=(3^K x+N)/2^A and D=2^A-3^K. Positive ordinary closure means D>0 and D divides N. Powers repeat whole words.

**Significance.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|The complete-source sketch]] explains
how this restricted result or obstruction bears on least-source descent and
which ordinary hypotheses remain unproved.

**How to verify.** Read the argument and run the full command in the
[[research/g0_cycles/recursive_denominator_targets/complete_source_carries/evidence/_index|shared exact evidence account]]. It states the
finite domains, required inputs and limits of the computation.

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|remaining binary and nonbinary ordinary selection gaps]]
are separate open questions.
