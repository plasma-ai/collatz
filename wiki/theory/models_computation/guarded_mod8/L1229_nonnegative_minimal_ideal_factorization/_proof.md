---
name: theory/models_computation/guarded_mod8/L1229_nonnegative_minimal_ideal_factorization/_proof
desc: "The minimal ideal of a finite strongly connected unkillable 0/1 matrix monoid has canonical nonnegative Rees factors. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:13:28Z
---

# theory/models_computation/guarded_mod8/L1229_nonnegative_minimal_ideal_factorization/_proof

Let M be the finite matrix monoid of an unkillable strongly connected
component, closed under ordinary products and with all entries in {0,1}.
The zero matrix is not in M. Let K be its minimal nonempty two-sided
ideal. It exists uniquely because the product of two nonempty ideals is
contained in their intersection. Let r be the smallest matrix rank in M.
The rank-r elements form an ideal, so every member of K has rank r.
Take an idempotent E in K, obtained from sufficiently high powers of any
member. In particular r>=1.

First factor E without any semigroup theorem. In its directed graph,
two distinct loop vertices cannot be joined: that would make an entry of
E^2 at least two. A nontrivial directed cycle is impossible for the same
reason, since E^k=E gives loops on all its vertices. Every nonzero entry
E_ij has a path of arbitrary length and hence passes through a loop
vertex; uniqueness in E^2 makes that loop unique. The number of loops is
trace(E)=rank(E)=r. Taking C to be the columns and R to be the rows at
these loop indices gives 0/1 matrices satisfying

    E=CR, RC=I_r.

For every A in M put g_A=RAC. It is a pivot submatrix of EAE, hence 0/1.
It is invertible because EAE has rank r. These matrices form a finite
monoid: g_A g_B=R A E B C. A finite monoid of invertible matrices is a
group. Both each member and its inverse have nonnegative integer entries,
so every member is a permutation matrix. Call this group H. It is
transitive on the r loop indices: strong connectivity gives a word from
each chosen loop vertex to any other, and its corner matrix has the
corresponding entry 1.

Every A in K is X E Y for X,Y in M, because M E M=K. Define

    C_A=A C g_A^-1, R_A=g_A^-1 R A.

Using A=X C R Y and g_A=(R X C)(R Y C) gives, directly,

    A=C_A g_A R_A, R C_A=I_r, R_A C=I_r.

Both C_A and R_A are 0/1: AC is a selected-column submatrix of AE,
RA a selected-row submatrix of EA, and multiplication by g_A^-1 only
permutes columns or rows. The three factors are uniquely recovered by
these formulas. Let I be the finite set of C_A and Lambda the set of R_A.
For every pair their sandwich product R_lambda C_i belongs to H, as is
seen by substituting the X,Y formulas. All triples occur: C_i R, C g R,
and C R_lambda are elements of K, obtained by multiplying a representative
by E and a corner-group inverse. Their product is C_i g R_lambda.

This constructs the Rees multiplication, not merely an abstract
isomorphism, and every boundary factor is nonnegative. For a digit matrix
D_b set

    gamma(lambda,b)=R_lambda D_b C in H,
    R_(lambda.b)=gamma(lambda,b)^-1 R_lambda D_b.

Then

    (C_i g R_lambda) D_b
       = C_i [g gamma(lambda,b)] R_(lambda.b).

This proves the deterministic right Lambda-reader and its group cocycle.
It does NOT make that reader local, independent of arithmetic, or
uniformly distributed. A word representing any fixed member of K is a
reset-to-K word. Under fair bits its first occurrence has a geometric
tail; words such as 0^n may still avoid it for arbitrary n.
