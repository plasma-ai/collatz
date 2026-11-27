---
name: theory/g1_tower/L3739_complete_coset_transport/source_scope
desc: The complete residue transfer retains fixed-source forcing and terminal coefficients; sparse vectors, full multiplication matrices and filtered marginals have different norm scopes.
tags: []
sources: []
created: 2026-10-28T05:41:08Z
updated: 2026-10-28T05:41:08Z
---

# theory/g1_tower/L3739_complete_coset_transport/source_scope

The joint comparison keeps all residues, the fixed forcing and the
terminal row. For dyadic q define

    F_(N,q,j)(s,v)=sum_(t<N, x_t=j mod q) s^t v^((x_t-j)/q),
    0<=j<q.

Then F_N(s,u)=sum_j u^j F_(N,q,j)(s,u^q). At resolution 2q, write an
input exponent as x=2q k+r. Its contribution to the q-residue output is

    even r: j=r/2,             exponent k;
    odd r:  b_r=floor((a r+c)/(2q)),
            j=((a r+c)/2) mod q, exponent a k+b_r.

Thus the q-vector of F_N equals its source monomial plus s times this
complete transfer of the 2q-vector, minus its terminal monomial at s^N.
For odd r this evaluates the input component at v^a and multiplies it by
v^b_r. Every even and odd input is present. The odd input residues permute
the q output residues because a is odd. There is exactly one odd and one
even input residue per output; no free multiplicity contraction follows.

For q>n the source vector is precisely its n-th coordinate with spatial
exponent zero. This is a literal fixed-source boundary condition at all
such levels, not a moving finite realizer. The terminal coordinate stays
at the actual x_N. The evidence checks the full vector equality in 28 cases,
including the 128-row prefix of the same staircase integer
13719698702457, the source-3 and source-7 complete returns, and the signed
and quinary cycles. Sparse dictionaries avoid allocating a vector of
length q when q exceeds that source.

For a=3 the odd carries are 0,1,2; for a=5 they can run from 0 to 4.
That difference is not, by itself, a complementary norm estimate. The
conditional root product can use this entire coupled vector, with
its source and terminal monomials.
Deleting all but the deep residue would discard exactly the joint terms
that the root-product certificate shows can matter.

### Attempt to close through sparse forcing, and its charged repair

The fixed n-th source coordinate when q>n suggests charging only a
rank-one contribution to a normalized q-residue determinant, at cost
O(1/q). This rank-one premise is false for the determinant that
represents the original mass.

On the module with basis 1,u,...,u^(q-1) and u^q=v, let S_q(v) be
multiplication by u. For |v|=1 it is unitary. Multiplication by the source
monomial u^n is S_q(v)^n, of rank q, even when its coefficient vector has
only one occupied residue. For q=4,n=3 the operator permutes all four
columns and has determinant -v^3. In general

    (1/q)log det(I+(S_q(v)^n)* S_q(v)^n)=log 2,

not O(1/q). The evidence checks the four-column counterexample. The
underlying distinction holds for every q: multiplying by the source
requires all translates, not just its coefficient vector.

More generally, the multiplication matrix of F_N diagonalizes at the q
roots of v, and (1/q) integral_v log det(I+M_F* M_F)=M_N, with the
time-circle integral included on both sides. Replacing it with the
rank-one matrix of the residue coefficient vector instead gives the
different weight

    V_(N,q)=P_q W_N=1+sum_(r<q)|F_(N,q,r)(s,u^q)|^2.

Its logarithmic mean is L_(N,q)>=M_N. The difference is exactly
the joint coset deficit in the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/coset_transport|cumulative mass comparison]].
The two determinants differ, but there is a paid scalar repair: if h
is invariant under u -> zeta u for zeta^q=1, then exactly

    E_N(h)=integral |h|^2 V_(N,q).

Factoring the whole V_(N,q) in time and normalizing its outer inverse by
exp(L_(N,q)/2) therefore gives complete original energy exp(L_(N,q))
and zero logarithmic normalization. All cosets remain present. This is
not a factor constructed from the selected deep run alone.

At the literal source-3 complete cut N=5, choose q=4. Direct conditional
averaging gives the very short full weight

    V_(5,4)=6+s u^(-4)+s^(-1)u^4.

Put gamma=3-2sqrt(2), Lambda=3+2sqrt(2)=1/gamma. Then

    V_(5,4)=Lambda |1+gamma s u^(-4)|^2,
    h=1/(1+gamma s u^(-4)),
    h(0,u)=1, E_5(h)=Lambda<6.                              (10)

The entire multiplier norm and its infinite product tail are included by
this exact factorization; gamma^2-6gamma+1=0 verifies it algebraically.
The evidence reconstructs V from every row and checks these two coefficient
identities in Q(gamma). This is parameter-Hardy, not bidisk-origin
analyticity. It supplies the invariant baseline used by the
[[theory/g1_tower/L3740_mixed_conditional_grams/_index|full mixed correction]],
cited here only as a subsequent construction.

This repairs the finite construction after the low-rank shortcut fails.
A uniform bound for L_(N,q) along one source-dependent growing resolution
would suffice for the target. The occupied-residue bound in that
subsequent construction rules this out in the invariant class on
deepening cuts. The complete transfer and the deficit
D_(N,q)=integral log V_(N,q)-M_N remain the quantities whose coupled
correlations a mixed correction must use. Periodic time-only
multipliers are invariant at every q and keep their full energy bounds.


## Exact filter scope

For T_(a,c), the mark y=(a-2)x+c satisfies y'=a y/2 on an odd step.
If y_0=2^D m>0 with m odd, then y_j=a^j 2^(D-j)m for 0<=j<=D.
The selector q^(-1)sum_(zeta^q=1) zeta^c F(s,zeta^(a-2)u),
q=2^d, selects exactly (a-2)x+c=0 modulo q. On this run it retains
0<=j<=D-d, hence D-d+1 rows. The zero mark at a signed fixed point
is a separate case. For a=3,c=1, multiplying by u and applying the
integer covering turns the selected run into its lacunary marked graph.
Using x+1 for all a is false: at a=5,c=1,n=3 the next state is eight,
while that incorrect formula predicts nine.

The selected marginal identity does not preserve the complete mass.
At source 3,N=2, F=u^3+s u^5 has mass log((3+sqrt(5))/2), while
its residue -1 modulo four projection u^3 has mass log 2. Nor does
projection order the multiplied complete norms. At source 3,N=3,
A=u^3+s u^5 and h=1-s u^3-s^2 u^5 give E_A(h)=11 and E_F(h)=10.
Here h is a normalized bidisk polynomial. These exact finite examples
limit the projection argument; they are not an H1 counterexample.
