---
name: theory/g0_cycles/L10605_sparse_cycle_word_bound/_proof
desc: "Conditional on the stated effective logarithm measure, positive unit cycle words are fewer than full determinant residues for K at least 2000; this does not bound the zero fibre."
tags: []
sources: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:11:44Z
---

# theory/g0_cycles/L10605_sparse_cycle_word_bound/_proof

***

Let alpha=log2(3), lambda=A/K and
f(lambda)=lambda log2(lambda)-(lambda-1)log2(lambda-1). Multiplying the
literal cycle rows and taking logarithms gives

    0<lambda-alpha<1/(3003 ln 2)<481/1000000.

The strict upper bound uses ln(1+t)<t and every source value at least
1001. The elementary entropy estimate for binomial coefficients gives

    N<=binomial(A,K)<=2^(K f(lambda)).

For example the middle inequality follows from N=(K/A)binomial(A,K),
and the last follows by bounding the Kth term in the binomial expansion
of (K/A+(A-K)/A)^A. Also f'(lambda)=log2(lambda/(lambda-1))>0.
The assumed measure at (p,q)=(A,K) gives

    A-K alpha>1/(360 K^(133/10)),
    D=3^K(2^(A-K alpha)-1)>3^K ln2/(360 K^(133/10)).

The rational atanh series

    ln q=2 sum_(j>=0) z^(2j+1)/(2j+1), z=(q-1)/(q+1),

has positive tail at most
2 z^(2n+1)/((2n+1)(1-z^2)) for q>=1; inversion handles q<1.
At n=110 the resulting rational bounds prove

    alpha+481/1000000<1585444/1000000,
    alpha-f(1585444/1000000)>393/5000.

Combining the displayed bounds proves the claim. If l2 is the lower
rational enclosure of ln2, the exact comparison

    (360/l2)^10 * 2000^133 < 2^1572

proves the threshold. The logarithmic derivative is negative thereafter,
since 393/5000>133/(10*2000*l2). No floating-point comparison is used.
The finite check of every ordinary start from 1 through 1000 reaching
one independently supplies the stated small minimum floor.

The effective measure is consumed from L328 at its stated warrant:
its derivation uses Rhin's published proposition, whose proof is not
re-proved here. This theorem is explicit about that premise and does not
extend it to multiplier five without a corresponding logarithm input.

Having fewer words than residues prevents surjectivity and a particular
cardinality pigeonhole argument. It does not bound a specified fibre by
one. No exclusion of a zero-sum identity, correlated pairing, or an
argument conditioned on the original source zero follows from N<D.
