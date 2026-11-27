---
name: theory/g1_tower/L3832_sparse_source_rephasing/_proof
desc: Finite irrational rotations bound the greedy copy count, and exact common-divisor bookkeeping gives both transport prices.
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:51:15Z
---

# theory/g1_tower/L3832_sparse_source_rephasing/_proof

Fix q in {3,5} and put alpha=log2(q). Since 2 and q are
multiplicatively independent, alpha is irrational. The greedy algorithm
always has an admissible positive summand (a power of two), and strictly
decreases an integer remainder. It terminates and its displayed equality
is exact.

Fix 0<eta<1. Pigeonhole approximation provides positive b and an integer
a such that 0<|b alpha-a|<eta. Put delta=|b alpha-a|. The residues of
kb alpha for 0<=k<=floor(1/delta) are a finite delta-net of the circle,
in either orientation. In particular their cyclic gaps are at most
delta. There is a finite phase cap M_eta such that, for every sufficiently
large real x, some b' between zero and M_eta and some r>=0 satisfy

    x-eta < r+b'alpha <= x.                          (1)

Choose a phase whose residue immediately precedes that of x, and then
the integer part r; x>alpha M_eta+1 ensures r>=0.

For sufficiently large A, floor(sqrt(A))>=M_eta. At any remainder R
above the fixed height in (1), the greedy summand is at least
2^(-eta)R. Thus each subtraction multiplies the remainder by at most
theta=1-2^(-eta)<1. The number of subtractions above that fixed height
is at most

    alpha A/log2(1/theta)+O_eta(1).

Below it, ordinary powers of two finish in O_eta(1) steps. Divide by A,
let A tend to infinity, and then eta tend to zero. The resulting bound
proves v_A/A tends to zero. This argument is independent of B.

Now take the positive identity on the [claim card](_index.md), with all
coordinates nonzero, and write its zero relation as
(q^A B,X_1,...,X_k,-L). Let g be its gcd. Each new copy is
2^r_t q^b_t B. The new gcd g' divides g because the old source is the
sum of the copies. At every prime outside {2,q}, each copy has exactly
the valuation of B, just as the old source did. Hence

    out_q(g')=out_q(g).

All old nonsource coordinates retain their primitive outside factors.
Every new source copy has primitive outside part
out_q(B)/out_q(g). The endpoint remains the largest absolute coordinate,
so H'=H(g/g'). If W and W' denote the complete primitive outside
products, then

    W'=W*(out_q(B)/out_q(g))^(v_A-1).

Taking logarithms gives the exact price. Positivity ensures that no
proper subsum of the zero relation vanishes. For fixed B the possible
loss is at most (v_A-1)log2(out_q(B))=o(A). No assertion of a small
price uniform over varying B is made.

Finally, the sum of the source copies is exactly q^A B. Their minimum
q-valuation is v_q(B)+min b_t. Subtraction gives the exact charge

    Gamma_source=A-min b_t>=A-floor(sqrt(A)).

Its ratio to v_A tends to infinity. Combining all source copies back
into one coordinate restores the original high phase and pays precisely
this charge. A small change in Phi therefore does not bound this second
functional. The source coefficient, its sign, each dyadic start, each
assigned phase, and every copy index have all remained explicit.
