---
name: theory/g1_tower/L12073_local_toll_one_loss_increment/_refutation
desc: "Author refutation of L12073."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12073_local_toll_one_loss_increment/_refutation

***

Write a=log2(3), fix one ordinary positive odd source M, and keep every
step of the word:

    2^(r_(j+1)+1) m_(j+1) = 3^r_j m_j + 1,
    F_j=3^S_j M+T_j=2^N_j m_j,
    S_j=sum_(i<j)r_i,  N_j=sum_(1<=i<=j)(r_i+1).

For a fixed epsilon in (0,1/a), define

    R_j=N_j-log2 M-epsilon log2 F_j,
    ell_j=log2(3+r_j+r_(j+1)).

The distinct word-dependent U-TO bound is

    R_j <= C(epsilon) sum_(i<j) ell_i + c(epsilon).       (U-TO-log)

This is a pointwise estimate, not a word-dependent definition of a scalar
supremum c(j,epsilon). Its implication to the tending-run exclusion is
proved in the parent fixed-window research argument: epsilon=1/4 suffices there.
The full L527 conclusion still needs the complete-word supplier.

**Exact increment (proved).** Put
eta_j=log2(1+1/(3^r_j m_j))>0. Then

    R_(j+1)-R_j=r_(j+1)+1-epsilon(a r_j+eta_j).           (1)

This follows from `F_(j+1)=F_j(3^r_j+1/m_j)`.

**Pointwise logarithmic increment (false).** There is no fixed C such
that every actual finite TO extension satisfies

    R_(j+1)-R_j <= C ell_j.                             (2)

For any d>=4 take a finite word with a step d to d, or d+1 to d+2.
It has a positive integer realizer: the final oddness condition specifies
one odd class M modulo 2^(N+1), and backwards subtraction gives all
intermediate positive odd banks. The coupled clock is exact. On a d to d
step, (1) is at least

    d+1-epsilon log2(3^d+1)=(1-epsilon a)d+O(1),

whereas ell=log2(3+2d). Hence the ratio tends to infinity.
This also respects `3r_next<5r+2`. It makes no global-pd or infinite-H1
claim about the finite realizer.

The portable `induction.py` probe verifies complete two-reset ladder prefixes for
d=4,8,...,1024, always using one M through both resets. At epsilon=1/4,
the d+1 to d+2 increment has the certified lower bound
`d+3-2(d+1)/5`: the integer check `(3^(d+1)+1)^5<2^(8(d+1))`
justifies it. At d=16 its ratio to ell exceeds 2.324; at d=1024 it
exceeds 56.069. These certify finite failures of the corresponding
constants. The written asymptotic argument refutes every fixed C.

This does **not** refute an induction for the supremum c(j,epsilon): a
particular chain can begin far below that supremum. It refutes charging
each extension solely its local logarithm without retained credit.
