---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/failed_repairs
desc: "Half quotients preserve exact closure, while quotient moments, matrix roots and conductor interpolation fail at specified links."
tags: []
sources: []
created: 2026-10-27T15:58:34Z
updated: 2026-10-27T15:58:34Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/failed_repairs

***

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/_index|The source-to-target sketch]] remains open on the
zero full-carry case proved by
[[theory/g0_cycles/L2843_even_even_zero_full_carries/_index|L2843]].
The identities below are author-recorded derivations; their proposed
nonzero-count consequences are marked separately. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence/_index|exact checker]] tests the stated witnesses and finite sets.

## Exact half quotients and both closing defects


Write P=2^(a+h), Q=2^(a-h), q=2^h, A=3^t, T=2^a,
D=T-A and M=T+A. Let r,s be the positive canonical input residues
for e,f modulo 2P,2Q, and R,V their actual canonical endpoints.
Every pair of ordinary paths has unique integers k,l with

    x=r+2P k,  X=R+2A k,
    y=s+2Q l,  Y=V+2A l.                         (P1)

For literal unit forcing, sign preservation proves 0<R,V<2A:
r-2P is negative and has endpoint R-2A, whereas r has positive
endpoint R. Consequently

    k=floor(x/(2P))=floor(X/(2A)),
    l=floor(y/(2Q))=floor(Y/(2A)).                 (P2)

These identities hold on nonempty sets of actual positive and negative
unit paths; they do not depend on a hypothetical source. At general
positive forcing, (P1) still holds, but floor(X/(2A))=k+floor(R/(2A))
and the extra endpoint quotient must be kept. The forcing-187 fixture
has endpoint corrections 2 and 3, so dropping them is false.

Set S=x+qy, epsilon=S-qX-Y and delta=y-X. The exact identity is
dF=DS-T epsilon. On epsilon=0 define

    kappa=(S-r-qs)/(2T).

Then kappa is integral and (P1) gives

    qk+l=kappa,
    delta=(s-R+2Q kappa)-2M k.                    (P3)

The positive pair range is exactly 0<=k<=floor(kappa/q), with
l=kappa-qk. A source is present precisely when

    k_*=(s-R+2Q kappa)/(2M)

is an integer in that range. In that event delta=0 and epsilon=0
give X=y and Y=x. This keeps the actual antiperiodic seam. Solving
the two original source equations instead gives determinant
4(PQ-A^2)=4DM; the split has not removed either conductor.

Standing: (P1)--(P3) are exact derivations. The canonical endpoint
bound is the held unit no-addition fact, not a new exclusion result.
The last-atom problem is now the integer location of k_*, not a
positive source weight. Nothing in (P3) proves k_* nonintegral.

The exact retained path tests are:

| Paths | k,l | kappa | delta | formal closing k_* |
|---|---|---|---|---|
| unit starts 19,27; endpoints 5,107 | 0,0 | 0 | 22 | 11/499 |
| unit starts 463,927; endpoints 479,911 | 0,0 | 0 | 448 | 32/19857017363221 |
| forcing 187 starts 941,929; endpoints 905,965 | 14,14 | 28 | 24 | 838/59 |
| forcing 7 starts 3175,1615; endpoints 1613,3179 | 0,0 | 0 | 2 | 1/263357891 |

The unit wedge 2347,581 has k=l=0 but epsilon=-66. It is not put
on the exact-closure face; applying (P3) to it would be invalid.

## Quotient energy and telescoping moments

For each cyclic cut of a full source, let e^(i) be its next t
letters, E_i their sum, r_i their canonical input and R_i their
canonical endpoint. Put

    k_i=(x_i-r_i)/2^(E_i+1),
    W_2(w)=sum_i k_i^2.                           (P4)

This is an explicit weight on the same source. It uses the half
residues that the full carry array discarded. Complete cell checks
give the following rooted sums (each full word is one rooted object):

| t,a,d | Full words | Full words with every half k_i=0 | Half words | sum W_2 |
|---|---:|---:|---:|---:|
| 3,5,1 | 0 | 0 | 0 | 0 |
| 3,5,59 | 36 | 0 | 0 | 12720 |
| 4,7,1 | 0 | 0 | 0 | 0 |
| 4,7,11 | 8 | 8 | 0 | 0 |

In the forcing-11 orbit

    w=(1,1,2,2,1,1,3,3),
    x=(13,25,43,35,29,49,79,31),
    E=(6,6,6,7,8,8,8,7),

every half quotient and every half endpoint correction is zero.
The full word is primitive and its height is nonconstant; the half
cell is empty. Thus neither nonzero quotient energy nor the combination
of full zero carries, half zero quotients and the half endpoint bounds
distinguishes the desired source from this changed-forcing obstruction.
The forcing-59 sources also show that full zero carries do not, by
themselves, force half zero quotients. Neither statement is advertised
as a literal-unit source counterexample.

The literal-unit nonzero assertion W_2>0 on scoped sources remains
unproved. No counterexample in its source domain is known here, and
the empty unit census does not support it. The inhabited unit pair
19,27 already has zero quotient energy at its selected half cut, so
ordinary sum closure alone does not give a nonzero term either.

A signed-moment repair collapses exactly. For every function f on
the source values, (P1) at all cyclic cuts gives

    sum_i [f(r_i+2^(E_i+1)k_i)-f(R_i+2A k_i)]
       =sum_i [f(x_i)-f(x_(i+t))]=0.              (P5)

In particular the linear, quadratic and higher-power moment
identities have no source-nonzero contribution: the endpoint list
is the half-shifted input list. The checker verifies powers 1 through
4 on every full control, but the displayed proof is for every f.
This is a limitation of these explicit weights and telescoping sums,
not of all functions of the half residues, and not of every weighted
enumeration. A count with target terms would need another identity.

## Arithmetic square roots and translation

Use the literal word matrix

    C_d(w)=[[3^n,d rho(w)],[0,2^K]].

For a full word (n,K)=(2t,2a), its unique upper triangular square
root with positive diagonal entries A,T is

    B_w=[[A,b],[0,T]],  b=d rho(w)/M.             (P6)

An actual ordinary source x has b=Dx, so this root is an integer
matrix with positive integer fixed point x. The tempting next link
was to decode B_w as a legal t-letter half word.

That membership is incompatible with full-word primitivity. At fixed
n,K the map w -> rho(w) is injective: for n>1, the valuation of
rho(w)-3^(n-1) is the first letter, division recovers the shorter
numerator, and the last letter is recovered from K. If B_w=C_d(v),
then C_d(w)=C_d(vv), and injectivity forces w=vv. This gives the
exact failure point of the direct root construction: it would keep
the source fixed point, whereas a shorter ordinary target must be
on a different deterministic cycle. No source-nonzero identity has
been obtained from taking the square root.

Integer matrix entries alone do not supply the missing word. At the
displayed roots of the required literal-unit rational controls:

| Control | b | Fixed point b/D | First exact decoding failure |
|---|---:|---|---|
| W1016 | 439967 | 439967/6487 | prefix (2,1,2,1,2,1,4), then exponent 2 leaves only one unit of total for two letters |
| W2337 | 1732642603357 | 1732642603357/43295774645 | after 22 letters the remaining numerator is 29 rather than 1 |

The root matrix is integral at every cyclic cut of both controls.
Their fixed points are not ordinary, so neither refutes a claim
using the full unit source. They do refute the proposed inference
from integer matrix entries, even at every cut, to legal word
membership. The positive unit source must not be replaced by that
weaker matrix condition. The retained L1077 control has a
nonintegral root here; its separate successful padded construction
is not this operation. L1078's different failed padding is likewise
not reclassified.

The natural repair is integer translation of the root. Conjugating
B_w by the integer translation matrix with rows (1,j) and (0,1)
replaces b by b+Dj and its fixed point by x+j.
For an actual unit source x in Z, all translations with positive
fixed point therefore give exactly

    { [[A,Dz],[0,T]] : z is a positive integer }.

Membership in the t,a unit word semigroup is then precisely
D z=rho(v). The number of successful translations is the ordinary
half-word count itself, independent of x. This is an exact
parametrization, not a reason that the count is nonzero. Unrestricted
translation has erased the source information. A restricted,
source-dependent set of translations would need a new existence
argument; none is inferred from this algebra.

Standing: the root formula, injectivity, primitive-word obstruction
to the direct operation, and translation parametrization are proved
here. The translated-root target count is open at its nonzero
evaluation, with exactly the original ordinary target obligation.

## Interpolation within a conductor class

The first test uses a balanced cut, E=J=a. It does not assert that
every scoped source has such a cut. Put B=rho(e), C=rho(f). Exact
full unit closure at this cut is equivalent to

    M | B-C,       D | B+C.                      (P7)

Indeed rho(ef)=AB+TC, reduction modulo M and D gives these two
conditions, and gcd(D,M)=1. Since B,C are odd, their common M
condition puts them in the same residue class modulo 2M. If their
midpoint (B+C)/2 were the numerator of a legal half word, the D
condition would supply a half target. This would be a target
existence argument distinct from the impossible same-matrix root.

The proposed interval-filling input is false on literal-unit word
data, even when the missing midpoint is odd and is in the same
2M class. The smallest failing cell in the complete test through
t=10 is t=6,a=11, M=2777:

    rho(2,1,3,2,1,2)=2639,
    rho(6,1,1,1,1,1)=13747,
    midpoint=8193.

The endpoint numerators differ by 4M, but 8193 is not any legal
six-letter numerator of total eleven. Its unique decode begins
(1,1,7); after those letters only two exponent units remain for
three positive letters. This is a literal-unit word counterexample
to interval filling, not an ordinary-source counterexample.

The larger controls give failures of the same repair with
their original word arithmetic intact:

| Control and cut | B,C | Missing midpoint | Exact failure |
|---|---|---:|---|
| W1016, cut 5 | 690437,192097 | 441267 | prefix (4,2,3), then residual numerator minus 3^6 is -384 |
| W2337, cut 20 | 1366442301859,440113772663 | 903278037261 | prefix (2,1,2,1,4,2,6), then residual numerator minus 3^15 is -12702426 |

Each pair differs by 4M. The midpoint belongs to their exact 2M
class but fails word membership. D does not divide either midpoint;
these are the known one-sided ordinary-U controls, not full sources.

At forcing 11, cut 3 of the full eight-cycle has e=(2,1,1,3),
f=(3,1,1,2), B=103 and C=179. The reduced M class has modulus 38.
Its midpoint 141 is absent from the half-word set: decoding gives
prefix (1,4) and then zero tail. Nevertheless 11*141/47=33 is a
positive odd integer, the midpoint of the actual source values
35 and 31. Thus even after repairing the midpoint's arithmetic
integrality, a changed-forcing ordinary full source need not fill
the hole. This is why retaining literal unit forcing and full M
remains essential.

The finite census is exact on all 18 cells with 2<=t<=10 and
3^t<2^a<4^t, using all 119518 half words. It finds holes starting
at (6,11). In (10,16) the 5005 half words occupy 4928 classes;
77 classes collide, 55 of those have holes, and 77 class positions
inside their convex hulls are missing. These numbers test filling,
not a null model. There are no distinct pairs meeting both
congruences (P7) in the tested cells. That empty intersection gives
no proof that ordinary-source alignment prevents holes in general.

Standing: unconstrained M-class filling is false with the exact
counterexamples above. A literal-unit repair retaining D alignment,
word legality, the same primitive full source and any requisite
midpoint parity is open. Even such a balanced-cut repair would not
cover the source profiles without a zero-height cut. No coverage
or K claim is made.


The interpolation counterexample is filed as
[[theory/g0_cycles/L2845_half_numerator_conductor_filling/_index|L2845]].
Its missing ordinary-source condition is explicit, and no failure here
is a refutation of the scoped unit supplier.
