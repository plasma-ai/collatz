---
name: research/models_computation/guarded_mod8_termination/joint_configurations/rees_interfaces
desc: "A reset crossing and the exact endpoint-support interface for general Rees components."
tags: []
sources: []
created: 2026-10-24T23:53:22Z
updated: 2026-10-25T01:23:25Z
---

# research/models_computation/guarded_mod8_termination/joint_configurations/rees_interfaces

### 6.1 Reset-pair crossing: proved and tested

Let

    R_0=[[1,1],[0,0]],  R_1=[[0,0],[1,1]].

These satisfy R_e R_f=R_e. For a canonical word, every nonempty prefix
therefore has product R_1. Consider the one-crossing block matrices

    M_e=[[R_e,C_e],[0,P_e]],

with arbitrary natural C_e and P_e the S3 action. The crossing block of
M_w is exactly

    C_1 P_(w[2:]) + sum_(j=2..n) R_1 C_(e_j) P_(w[j+1:]).    (RESET)

The first term is bounded. In the sum, write
P_(suffix)=P_(prefix through j)^{-1}P_(full word). All matrices in that
factorization are permutations. It is a nonnegative decorated-letter
count expansion with the same terminal group as the full numeral.
Thus the L1222 comparison applies when a positive-degree term is
actually relevant. This proves the named first reset-to-S3 crossing test.
The code checks the entire 2-by-3 crossing matrix for all 255 canonical
words through length 8, with nonconstant, non-diagonal natural C_0,C_1.

### 6.2 Why the general cocycle is different

In Rees coordinates (i,g,lambda), multiplication has the form

    (i,g,lambda)(j,h,mu)=(i,g p_(lambda,j) h,mu).

Right multiplication by an ordinary letter b consequently acts as

    (i,g,lambda) -> (i,g a_(lambda,b),lambda.b).

Even after entry into the minimal ideal, a_(lambda,b) can depend on the
current reset state lambda. It is not a fixed unitary digit generator.
Encoding lambda into a finite state gives a finite transducer, generally
with noninvertible transitions. The L1221 group lemma, which assumes two unitaries,
does not automatically apply to it. Decorating by bounded windows alone
does not establish the endpoint law of the actual arithmetic progression.

The missing general inputs are a suitable endpoint law for this
state-dependent cocycle, and a nonnegative component expansion with actual
boundary indices matched. Both remain open in general here. This is the
precise failure of the assertion that GL applies unchanged.

For any recurrent diagonal state, a positive return word W raised to
the order of its finite group reader still returns that state and reads
the identity. This holds also for one selected path in a nondeterministic
natural block. The hard general interface is whether its change to the
full Rees cocycle endpoint preserves the actual arithmetic support and
its positive limiting atom probabilities. L1223 and L1224 prove this
closure for the adjacent-11 phase.
[[theory/models_computation/guarded_mod8/L1228_last_bit_reset_guarded_comparison/_index|L1228 extends the comparison to joint last-bit cocycles with uniform fiber contraction]].
[[theory/models_computation/guarded_mod8/L1229_nonnegative_minimal_ideal_factorization/_index|L1229 constructs the nonnegative factors for arbitrary unkillable 0/1 monoids]],
while [[research/models_computation/guarded_mod8_termination/reset_configurations/_index|the reset-column account treats two specified nonlocal lifts and states the remaining actual-support gap]].
The general arithmetic endpoint and boundary closure is still open.
