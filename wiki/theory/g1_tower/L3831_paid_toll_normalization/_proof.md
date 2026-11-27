---
name: theory/g1_tower/L3831_paid_toll_normalization/_proof
desc: An invariant on the first raw phase and a geometric estimate pay for every normalization cascade without repeated coefficient charges.
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:51:15Z
---

# theory/g1_tower/L3831_paid_toll_normalization/_proof

Use the [claim card's](_index.md) notation. The exponents N_i,p_i are
nonnegative integers; the internal hypotheses concern 0<=i<j-1. Each
block retains its exact sum and its complete consecutive index set.
Put q(I)=v3(sum_(i in I)T_i). Start with singleton blocks; any merge
reduces the number of blocks, so at most j-1 merges occur. Continue
until there is no nondecreasing adjacent pair. A stack, rechecking the
preceding boundary after every merge, is one such implementation.

The invariant for every produced block [r,s] is

    q([r,s]) >= p_r.                                 (1)

For a singleton this follows from v3(A_r)>=0. For a permitted merge
of left and right blocks, v3(L+R)>=min(v3(L),v3(R))=v3(L)>=p_r.
This includes extra cancellation when the phases tie. The algorithm's
termination criterion gives strict phase decrease for the final blocks.

Since N_i strictly increases and A_i is odd, the earliest term of a
block is its unique least dyadic valuation. Thus its sum has exact
2-valuation N_r, and can be written

    sum_(i=r..s)T_i=2^N_r 3^q C

with C a positive integer prime to six. For each i in the block,
divide its contribution by 2^N_r 3^q product_(h=r..s)A_h. Equation (1)
and the stipulated increments give the bound

    2^(N_i-N_r) 3^(p_i-q) / product_(h!=i)A_h
    <= product_(h=r..i-1)
         [2^(G_h+d_(h+1))*3^(-d_(h+1)-o_(h+1))/A_h]
    <= product_(h=r..i-1) [2*(2/3)^d_(h+1)]
    <= rho^(i-r),     rho=2*(2/3)^D<1.               (2)

The omitted factors with h>i are at least one. The lower bound
A_h>=2^(G_h-1) is exactly what pays for each intervening gap. Summing
(2) gives

    C <= product_(i=r..s)A_i /(1-rho).

The blocks are disjoint, so multiplying their estimates charges every
original A_i once. Since D>=2 gives rho<=8/9, the claimed 9^m bound
follows. No bound on the number of cancellations in a tie was needed.

For clarity about the domain, the same absolute-value proof applies
when all tolls have the same negative sign. With ternary powers replaced
by powers of five, rho=2*(2/5)^D and D>=1 gives a constant at most five.
Neither extension supplies the positive-orbit H1 contradiction: that
application uses positivity of the entire source relation and the
multiplier-three growth coefficient.
