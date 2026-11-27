---
name: research/g0_cycles/nonaffine_words/source_admission/fold_tests
desc: "Signed-mass obstruction, variable forcing and precise circuit and cyclotomic counterexamples."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/source_admission/fold_tests

***

These are author-recorded tests of the fold link in the
[[research/g0_cycles/nonaffine_words/source_admission/_index|ordinary source-admission sketch]].
They do not classify arbitrary non-affine transformations.

## Alternating signed mass

Let K=rt,A=rR with r even. For a literal cyclic source x_i and positive
exponent word e_i define

    H_(i,j)=sum_(a<jt)e_(i+a)-jR,
    W_i=sum_(j<r)(-1)^j 2^H_(i,j),
    N_i=sum_(j<r)(-1)^j 2^H_(i,j)x_(i+jt).

The source rows give 3N_i+dW_i=2^e_i N_(i+1). Advancing one block
cyclically permutes the terms and reverses the alternating sign, so

    W_(i+t)=-2^(-H_(i,1))W_i,
    N_(i+t)=-2^(-H_(i,1))N_i.

A zero W makes N/W undefined. If every W is nonzero, the proposed
barycentre has division factors F_i=2^e_i W_(i+1)/W_i, with
product_(i<t) F_i=-2^R. Positive powers of two cannot have that product.
Thus this signed fold cannot supply a positive t-cycle even if its
absolute odd masses agree. Taking absolute values at a seam changes the
forcing sign and does not remove the obstruction.

All 304 even-divisor cases of the retained 164-source bank are checked:
183 have a zero mass, and 121 have the negative return multiplier. A
separately defined operation at zero mass is outside this statement.

## Variable mass and the missing normalizer

Use positive weights instead. Put lo_i=min_j H_(i,j), and

    M_i=sum_j 2^(H_(i,j)-lo_i),
    Y_i=sum_j 2^(H_(i,j)-lo_i)x_(i+jt),
    g_i=e_i+lo_(i+1)-lo_i.

Shifting the weights gives lo_(i+1)>=lo_i+1-e_i; hence g_i>=1.
The source rows give 3Y_i+dM_i=2^g_i Y_(i+1). Cyclic block rotation
makes Y,M,g t-periodic, with t-step clock R. Thus the construction
really produces an integer variable-forcing cycle.

Turning these rows into unit-forcing rows is unproved on ordinary
sources. Their closing numerator is weighted by M_i, not C(g).
Numerical carry merging does not prove membership in the fixed (t,R)
word language or target determinant cancellation. Dividing by M_i
recovers the particular barycentre governed by
[[theory/g0_cycles/L2829_cyclic_barycentric_desubstitution/_index|L2829's constant-odd-mass condition]].
No proof shows that every successful g must satisfy the stronger full
relaxation D_h|d; the observed condition on finite samples is not a
necessity theorem.

The necessity in L2829 is specific to its cyclic clock weights. For
example the supplied native d=13 period-15 source
(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5) has endpoints 131 and 1853 in its
convex hull. Its supplied period-5 target (557,421,319,485,367), with
word (2,2,1,2,1), equals

    y_j=lambda_j*131+(1-lambda_j)*1853,
    lambda=(216/287,716/861,767/861,228/287,743/861).

These are positive weights and all target rows are literal. They select
no target, because the target was supplied, but they prevent extending
a particular weight obstruction to all state-dependent linear formulas.

## Circuit count is not a strict fold rank

The circuit count here is the number of positions with exponent greater
than one. The primitive source

    w=(1,1,1,1,10,1,1,1,1,1,1,1,1,1,1), d=2428309

has minimum 14316139>3d. Its r=3 constant-odd-mass fold has mass O=73,
target (1,1,1,1,4), unit conductor 13 and native anchor 39413323.
Both cycles are integer cycles at forcing d and each has one circuit.
The original odd period drops from 15 to 5, but the circuit count does
not drop. A circuit-first argument needs a different strict step.

## Cyclotomic cancellation does not force a trace

Cut the native-13 word above into three five-letter blocks. Their clocks
are 7,6,11. After clearing dyadic factors, the actual weighted carry
coefficients are (2072,844,319), using weights (8,4,1). Their cubic norm is

    2072^2+844^2+319^2-2072*844-844*319-319*2072
      =2428309=13*186793.

The nontrivial cubic component cancels. The trace is 3235, which is 11
modulo 2^8-3^5=13. Thus that component gives no trace admission. Dropping
the unequal-clock weights would change the source equation.

A ramified exception to component coprimality also matters. With
(t,R,r)=(3,5,5), D_h=5 and Phi_5(32,27)=3841105 share the prime 5.
The extra source cancellation at that prime still need not normalize the
fold. Enumerate all 1000 nonconstant words
(1,1,a_0)...(1,1,a_4), with positive a_j of sum 15. Thirty have source
conductor prime to 5 and folded target conductor 5. One is

    w=(1,1,1,1,1,1,1,1,3,1,1,2,1,1,8),
    d=768221, O=45, f=(1,1,3), target anchor=14596199/5.

Here v5(D(w))=2 and v5(C(w))=3, so the source has excess cancellation
at the shared prime. Full local source cancellation does not remove the
normalizer. Ordinary admission at the other primes is absent; this
example refutes that local repair, not ordinary coverage.

## Pair selection and backward grafts

The source of
[[theory/g0_cycles/L11645_large_exponent_pair_escape/_index|L11645's large-exponent escapes]]
has 90 ordered signed pairs whose least cancelling exponent is at most
10000. All seeds have gcd 186793 with d=2428309. Their actual target
periods are 1 for 42 seeds, 5 for 16, and 15 for 32; 58 lower the
original rank. At r=1556, positive pairs (3,7) and (8,12) both have
segment type (4,7), reduced residue 5 modulo 13 and 972 matching source
steps. The first reaches period 15 and maximum 346127429; the second
reaches period 5 and maximum 121975829. Those tested local features
cannot select a useful target, but this does not refute a function of
the complete source. Empirical basin counts are not a distributional
identity or a uniform selection theorem.

The inverse graft V_d(x)=4x+d has T_d(V_d(x))=T_d(x) whenever both
states are positive odd integers. For multiplier 5 the corresponding
map is V_d(x)=16x+3d. A new ancestor merges into the same basin and
therefore has the same eventual primitive cycle. Exact smaller-ancestor
controls are 91->23 with common successor 17 on 3x-1; 83->5 with
common successor 13 on 5x+1; 587->99 with common successor 61 at
forcing 191; and 615954425->153381529 with common successor 14455403
at forcing 2428309. The last eventual cycle still has period 15 and
maximum 2188171493. A smaller ancestor is not a smaller periodic target.

All numerical statements on this page are replayed by the
[[research/g0_cycles/nonaffine_words/source_admission/evidence/_index|source-admission evidence]],
except the short explicitly exposed target-conditioned barycentre,
which is direct rational arithmetic. Positivity, native forcing and
original primitive rank remain separate from symbolic membership.
