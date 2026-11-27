---
name: theory/models_computation/L11221_recurrent_schur_finite_modules/_proof
title: "Proof: Exact recurrent and Schur module controls"
desc: "Complete finite coefficient modules, useful flags, primitive pairs and two explicit block-closure counterexamples."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Proof: Exact recurrent and Schur module controls

***

Write C(k)=k(k-1)/2 and retain

    q=2^10/3^8, r=2/3, z=2^38/3^27, rho=32/27,
    c0=-51/5, c1=(56/5)rho^5, c=2^11/3^7,
    epsilon_k=popcount(k) mod 2, E_k=sum_(i<=k) epsilon_i,
    h_k=r^E_k z^k(c0+c1 rho^k), f_k=q^C(k)h_k,
    H_j=sum_(k<j)f_k, S=sum f_k in Q_2, xi=-(35+cS)/27.

Q is a formal polynomial variable, distinct from q. The numerical dyadic-half base is q^4. With L_j=C(j)+Jj,

    R_t(lambda)=sum_j q^(tj) h_(J+t+j) lambda_j,
    mu_j=q^(-L_j)lambda_j, U=sum mu_j, V=sum mu_j H_(J+j),
    Lambda=SU-V=sum_(t>=n)q^C(J+t)R_t(lambda),
    27U xi+35U+cV=-c Lambda,

when the first n rows vanish. Every head and both original coordinates remain.

A source-exclusion contradiction is conditional on xi=M for one fixed positive ordinary
integer M (or xi=p/s for a fixed rational in the stronger conclusion).
It is not an unconditional construction of an impossible integer at every M.
A nonzero primitive pair with growing K-log2 height contradicts that same
fixed source price. Changing finite congruence lifts supplies no such argument.


## Complete feature modules


The retained checks reconstruct
the entire coefficient equations for each source. They compute a rational
nullspace, its saturated integral lattice, and an LLL basis; each saved basis
is checked by the coefficient equations and Smith diagonal entries all one.
All reported norms are **selected-witness upper bounds**, never shortest
norms or asymptotic fits. Complete source residues are evaluated at a precision
beyond the displayed K, with the omitted tails proved divisible by that
precision. Individual full denominators and pair gcds are saved.

At (n,d,J,D)=(4,6,9,14):

| Source | coefficient rank | evaluated rank | selected spanning coefficient bits | selected odd-pivot bits | best odd-pivot primitive margin |
| --- | ---: | ---: | --- | ---: | ---: |
| pure, no tape | 27 | 3 | 1,1,1 | 1 | 425 |
| one component, Thue | 17 | 3 | 8,9,9 | 9 | 248 |
| two components, no tape | 19 | 3 | 216,219,219 | 350 | -170 |
| complete actual source | 17 | 3 | 406,406,406 | 406 | -216 |
| one component, period two | 21 | 3 | 5,5,5 | 7 | 247 |

Among all selected no-tape two-component rows, allowing non-odd pivots, a
fully evaluated margin 22 occurs. The explicit all-n construction in
[L11217](../L11217_recurrent_quadratic_products/_proof.md) is stronger than this finite observation. Changing an LLL basis can change
these upper bounds markedly; they are not lower bounds on another witness,
a source image, or a polynomial lift.

For the one-component Thue source, at (5,8,13,21) and (6,9,14,31), the
initial LLL bases have no odd-count certificate, despite selected full
spanning vectors of only 10 and 16--17 coefficient bits. This is not absence
of a useful lattice vector. The exact flag intersection repair starts from

    Y_m(P)=6561^D P_m(q) 2^(E_(J+m)-E_(J+n)),  n<=m<=d,

and intersects the full coefficient lattice with successive powers of two.
The odd character at a grade is sum_m Y_m/2^s mod 2. All evaluation-zero
combinations remain in the lattice. Explicit integral transformations certify
every intersection. After LLL within the first useful grade:

| (n,d,J,D) | first useful grade | binary intersection index bits | selected useful coefficient bits | best selected primitive margin |
| --- | ---: | ---: | ---: | ---: |
| (4,6,9,14) | 0 | 0 | 9 | 248 |
| (5,8,13,21) | 3 | 5 | 10 | 305 |
| (6,9,14,31) | 3 | 4 | 16 | 384 |

The n=5 levels are (s,index)=(1,0),(2,2),(3,5); the n=6 levels are
(1,0),(2,1),(3,4). The last is the first with a nonzero odd character.
These are real useful witnesses after all prices, not predictions from a
rank. No fitted growth law or larger census is claimed. The tests do not decide
whether the tape or interaction is asymptotically harder. They justify
retaining the tape-only flag metric as an unrefuted construction problem.


## Dense-block counterexample


The cumulative-count identity on a dyadic block is correct. Its proposed
consequence that dense columns inside one block split into at most two
separable coefficient blocks is false. At J=0 and t,j=0,1,2, all t+j lie
inside a length-eight aligned block, but after removing Q^(tj) the matrix is

    [1, r,   r^2]
    [r, r^2, r^2]
    [r^2,r^2,r^3],

whose determinant is -r^4(r-1)^2=-16/729. Its rank is three. The missing
input is separability of E_(t+j), and the counterexample disproves it.
A block identity in t alone applies to columns aligned at multiples of
2^L; dense columns introduce t+j carries. Sparse aligned columns pay the
known enlarged support/degree bill.


## Coupled Schur modules and recursion counterexample


The exact proof was tested at 65 odd k from 1 through 129: full primitive
content one, bit height 10k+77, positive gap (P5), and gcd(F_k,G_k)=1 all
hold. At (n,d,J,D)=(4,6,9,14), all 17 basis relations in the complete
retained actual-source module reconstruct exactly from the Schur system;
(P7), (P9) and (P10) hold with their full original source pairs unchanged.
This replay checks the implementation, not the universal proof's quantifier.

To test acquisition rather than only lift known tuples, form the entire
coefficient kernel of the **two reduced Schur rows** on free columns
1,3,4,5,6, with all free polynomials capped in degree. Saturate this integer
free lattice, certify its rank and Smith diagonals, LLL it in the free
coefficient metric, and then lift. The lift denominator is checked to divide
(P11); the resulting entire polynomial content and each complete source
pair denominator/gcd are retained.

| free degree cap | free-kernel rank | selected free coefficient bits, minimum | selected integral-lift coefficient bits, minimum | maximum lifted degree | best selected complete margin |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 1 | 4782 | 4788 | 10 | -4552 |
| 10 | 7 | 806 | 812 | 12 | -599 |
| 14 | 19 | 381 | 399 | 16 | -223 |

None of these finite tests is advertised as a larger source range than the
retained paired-image calibrations; the new content is the exact coupled
lift and its limitations.

The number of selected odd-pivot witnesses is respectively 1,7,16. These
are actual complete-source certificates, but none pays the required
original price. All numbers are upper bounds from selected vectors, not
minimum norms. The free degree cap 14 is not the old whole-tuple degree
cap 14: the lifted degrees reach 16. The new module and its price must not
be silently identified with the old one.

A tempting recursive step would assert that the reduced matrix has the
same form as a monomial q-Hankel kernel after row and column rescaling.
This is **false**. In the same actual n=4 case, take reduced rows 1,3 and
free columns 1,3. Their multiplicative cross-ratio, after cancelling its
entire polynomial gcd, has numerator degree 14 and denominator degree 12,
with 13 nonzero terms in each. A monomial kernel times arbitrary nonzero
row/column factors has a monomial cross-ratio. Those factors cancel from
the cross-ratio, so they cannot repair this counterexample.

This refutes unchanged-form recursion only. It does not forbid Schur
complements with polynomial entries, nonlinear relations, further exact
cancellations, or an individually refunded useful image. One cannot
multiply (P9)--(P12) over n/2 blocks until the corresponding hypotheses
have been proved for those new matrices. Their useful binary flag must
also be transported explicitly.


All exact inputs are the recurrent_*.json assets under
wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/assets/.
The coefficient bases are checked for their equations, full rank
and integral saturation; no LLL search is required to replay a claimed norm.
The full-flag checker retains the evaluation-zero submodule and recomputes
its first useful grade. The Schur statements and labels P4--P12 refer to
[L11220's proof](../L11220_coupled_polynomial_schur_lift/_proof.md).
Every pair is rebuilt from both original coordinates and divided by its entire
individual gcd. Exact source residues certify the finite nonzero valuations.
The finite calculations prove these displayed instances and counterexamples,
not the missing cofinal useful-height estimate.
