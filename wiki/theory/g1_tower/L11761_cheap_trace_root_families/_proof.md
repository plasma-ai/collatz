---
name: theory/g1_tower/L11761_cheap_trace_root_families/_proof
desc: "Actual trace sources have saturated cheap contact families with rank-one prescribed-clock evaluation."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# theory/g1_tower/L11761_cheap_trace_root_families/_proof

***

Let k>=3, T=4^k-1, c=(T-1)/2, b=2k+21, h=c+b, and R_k=2b.
Fix a primitive alpha in F_(2^(2k)), set s_i=(-1)^Tr(alpha^i), and flip
only s_c to obtain epsilon_i. Put G=sum_(i=0)^(T-1) epsilon_i X^i.
The complete lattice K_n consists of integer pairs U=(Q,R) satisfying
QG-R divisible by X^T and grade(U)=max(deg Q,deg R+1)<=n. Every norm
includes all coefficients of BOTH Q and R. Write
E_U=(QG-R)/X^T and Delta(U,V)=(Q_U R_V-R_U Q_V)/X^T.
The clock is w=A/B, A=2^(2k+25), B=a^(2k+18), a in {3,5}.

## A lower-grade cheap space

Let 3<=C=C(k)<=k+19, C(k) tending to infinity, j=R_k-C and n=h-1.
[[theory/g1_tower/L10758_one_flip_contact_border/_index|The bordered rank proof]] applies at n: in its notation the
untouched column interval has length n-c-1=2k+19>=2k+1. Its same trace-pairing
argument gives rank(K_n)=R_k-2. The complete circulant and minor-content
proof of [[theory/g1_tower/L11745_one_flip_partner_defect/_index|the covolume estimate]] applies with h replaced by n:

    log2 covol(K_n) <= 1+(T-n)log2(2^(k-1)+1)
                         +(R_k-2)/2 log2(1+(n+1)^2).

The integer minima are at least one. Minkowski's product estimate used in
[[theory/g1_tower/L11744_cheap_trace_contact_space/_index|the many-vector bound]] therefore supplies j-1 independent
V_i in K_n, all of full log norm at most

    H0=[1+(T-n)log2(2^(k-1)+1)
          +(R_k-2)/2 log2(1+(n+1)^2)
          +(R_k-2)/2 log2(R_k-2)]/C = o(kT).

The denominator is C because (R_k-2)-(j-1)+1=C.
[[theory/g1_tower/L11743_two_window_contact_grade/_index|The minimum nonzero grade bound c-k]] implies that a
rational-function line at grade n has dimension at most 3k+21. The proof
is to take a coprime polynomial generator, retain any X-power required for
contact, and count its polynomial multiples. Since j-1>=3k+22, these V_i
have polynomial rank two.

## Planting the actual prescribed root

Put D=BX-A. Divide both components of one nonzero V_i by their maximal
common power of D to obtain U. Each division is integral by Gauss's lemma.
Because D(0)!=0 it preserves the X^T contact, and the grade decreases.
On complete coefficient vectors, the shift is an isometry, so

    ||D Z||_2 >= (B-A)||Z||_2.

Here B-A>1 for both clocks and k>=3. Consequently ||U||<=2^H0 and
U(w)!=0. The family

    U, U+D V_1, ..., U+D V_(j-1)

lies in K_h and every member evaluates to U(w). To check independence,
evaluate any rational relation first. The coefficient of U must vanish;
divide the remaining relation by D and use independence of the V_i.
Its polynomial span contains every D V_i, so it has polynomial rank two.
Each member has norm <=(1+A+B)2^H0, with log norm o(kT).
Removing full integer coefficient content preserves these properties.
No member has D as a common component factor, since its evaluation is
nonzero, but every cross residual is divisible by D.

The common primitive residual F has degree <=C by the predictable-degree
module argument in L11744: a reduced polynomial basis has grade sum
T+1+deg F, so its grade-h piece has dimension R_k-deg F and contains the
j-dimensional span. Thus the root is planted even inside the small residual
degree allowance.

## Saturating the integer span

Let W be the rational span of the family and L=K_h intersect W. This is a
saturated rank-j sublattice of the ambient integer coefficient lattice,
because K_h is an integer kernel. Its evaluated image still has rank one.

If a rank-j lattice contains j independent vectors of length <=M, it has
a basis of length <=(j+1)M/2. For a proof, form the successive rational
spans of these vectors and their saturated intersections with the lattice.
Each successive quotient is infinite cyclic. A generator has coefficient
1/m, m>=1, on the new original vector. Subtract integer multiples of the
earlier original vectors to center all their coefficients in [-1/2,1/2].
The i-th resulting basis vector has length <=M/m+(i-1)M/2.
The generators form a basis because they generate each successive quotient.

At least one basis member evaluates nontrivially. Add it to any basis member
with zero evaluation. These unimodular shears at most double the bound.
Every resulting basis member is primitive in the ambient integer lattice,
because L is saturated, and every evaluation is nonzero. The complete bound
is now (j+1)(1+A+B)2^H0, still of logarithm o(kT). The basis is independent
modulo every prime. Polynomial rank two is unchanged.

This proves a cofinal counterexample to a UNIVERSAL assertion about cheap
families on the actual trace source. It does not refute existence of a
different cheap separating family, an assertion about the whole norm ball,
or a specified extremal selection. In particular a reduced-basis prefix is
not a certified sequence of successive minima.
