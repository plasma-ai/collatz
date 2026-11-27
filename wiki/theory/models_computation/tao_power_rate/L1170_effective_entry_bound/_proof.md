---
name: theory/models_computation/tao_power_rate/L1170_effective_entry_bound/_proof
title: An effective two-entry depth inequality
desc: The exact transition and a degree-one specialization of Matveev give an explicit pairwise depth bound.
tags: []
sources: []
created: '2026-10-24T19:38:39Z'
updated: '2026-10-24T19:38:39Z'
---

# An effective two-entry depth inequality

***

Author-recorded application of a published theorem. Use entry columns and
heights (c_i,e_i), conductors N_i=n-2c_i+2, remaining depths
d_i=l_i-e_i, and odd cores rho_i defined by

    center_(3^N_i)(xi 2^(1-e_i))=2^d_i rho_i,
    |rho_i|<=epsilon 3^N_i 2^(-d_i).

For successive stopped entries put D_i=l_(i+1)-l_i>0 and
g_i=e_(i+1)-l_i>0. Thus D_i=d_(i+1)+g_i. Reduction at the smaller
conductor and parity give exactly

    rho_i-2^D_i rho_(i+1)=h_i 3^N_(i+1),             (1)

with h_i odd and nonzero. In particular

    |h_i|<=epsilon [3^(N_i-N_(i+1))2^(-d_i)+2^g_i].  (2)

The second term is a vertical entry gap, not a mean height inferred
deterministically from the horizontal gap.

## An explicit logarithmic-form substitution

The external premise is [[../library/matveev_2000_linear_forms/_index|Matveev (2000), Corollary 2.3]],
English translation, printed page 1219, equation (2.6), with the height
convention (2.4). The statement is checked against the print; the source
proof is not rederived or independently audited here. This application
uses the additive logarithmic form and the source's B-star option, not
an unrefereed carrier's multiplicative version.

For (1) abbreviate N=N_(i+1), D=D_i, q=|rho_(i+1)|,
h=|h_i|, B=max(D,N,3), and H=max(1,log q,log h).
If the signed summands do not cancel, |rho_i|>=h 3^N. Otherwise
|rho_i|=|2^D q-3^N h|. Put

    Lambda=D log 2-N log 3+log(q/h).

It is nonzero because rho_i is nonzero. For q/h!=1 apply the
three-logarithm form of Corollary 2.3 over Q, with
A_1=log 2, A_2=log 3, A_3=H and coefficient bound B. For q/h=1
omit the third logarithm. The rational logarithmic height of q/h is
at most log max(q,h), and its absolute logarithm is at most that
number. Thus the height and 0.16 lower-bound conditions are met.

The corollary allows replacing its coefficient parameter by the
maximum absolute coefficient. Its constant is at most 2^38 for three
logarithms and at most 2^32 for two. Since (log 2)(log 3)<1, the
deliberately loose K_0=2^40 gives

    |Lambda|>exp(-K_0 H(1+log B)).

If z=2^D q/(3^N h) is within one half of one, then
|log z|<=2|z-1|; otherwise |z-1|>=1/2. In either case, and also
in the noncancelling sign case,

    |rho_i| >= (h 3^N/2) exp(-K_0 H(1+log B)).        (3)

Combining this with the black-entry bound, h>=1 and epsilon<1 gives

    d_i <= (log_2 3)(N_i-N)
           +(K_0/log 2) H(1+log B)+1.               (4)

This is an effective depth inequality. Dividing depth by two does not
give a deterministic bound on the random elapsed time.

The elementary alternative also holds: if |rho_i|>=3^N/2 then
d_i<=(log_2 3)(N_i-N)+1; otherwise the nonzero integer h_i in (1)
forces 2^D q>=3^N/2.


## Remaining scope

The recurrence is the stopped-entry identity in
[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|L1154]],
with one primitive frequency throughout. The published logarithmic-form
theorem supplies only the displayed pairwise lower bound. H can be
proportional to the conductor; its cumulative size on a growing chain
is not bounded. The result therefore does not prove the sparse budget.
Negating xi changes no absolute bound, as required by the 3x-1 control.
The specialization concerns integer residues and entries, not an
individual positive-integer orbit; no claim of a density rate is made.
