---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/transport
desc: "Complete source transport and the two integral scalar kernels, with their exact precision and content costs."
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/transport

These are author-recorded arguments for the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/_index|selected original-value interface]], with finite exact checks
and no independent review or proof of L527. Start from one positive integer
x0 for the shortcut map T(x)=(3x+1)/2 on odd x and x/2 on even x, and set
C=x0+1. The source records every even letter: E and O are the counts of
previous even and odd letters, respectively. No shallow reset is omitted.
All norms below are coefficient l1 norms.

Let F(z,u)=sum_even u^E z^O be the complete literal source and F(z)=F(z,2),
with F(2/3)=-C. A deposited block B=u^E(1+...+u^(r-1))z^O has the full
binomial update (F+B)^j=sum binom(j,k)F^k B^(j-k). Substitution Y -> Y-B
preserves formal contact but changes the source to C-B(2/3,2). The change
has binary order E+O. A root shifted off C therefore loses that precision;
a root of multiplicity m can give exactly m(E+O), not a free new source value.
Insertion into a complete word also rescales its suffix: F=A+T becomes
A+B+u^r T. A cut on the same word is instead F=A+u^E z^O G.

The exact same-source numerical pullback at a complete prefix is

    b C_tail=c C+a, b=2^t, c=3^O,
    R(X)=b^D p((cX+a)/b), R(C)=b^D p(C_tail).

For primitive p and full coefficient content g of R, g divides (bc)^D:
substitute (bY-a)/c and clear c^D to get (bc)^D p(Y). Thus pure ternary
transport creates no six-free content. Its primitive gain is exactly

    Dt+v2(p(C_tail))-log2||R||_1+log2 odd(g).

Binary content is debited from precision and cancels from this difference.
If p(C_tail) is a ternary unit, g has no factor three, since a/b equals
C_tail modulo3^O. In general

    v3(g)=min_k {kO+v3(p^[k](a/b))}.

For a primitive affine matrix, its degree-D symmetric-power Smith factors
are 1,bc,...,(bc)^D. Neither that index nor root preservation selects a
short nonroot image. A root at the tail is a root at the same original C.

Define K_(n,N) by integral Q0,...,Q4 with deg Q0<=n-1, deg Qj<=n-2 for
j>=1 and P(z,F)=O(z^N), P=sum QjY^j. Its original image is
J=3^(n-1)P(2/3,-X). An unchanged polynomial in K_(n0,N1) embeds into
K_(n1,N1) with image multiplied by 3^(n1-n0). K_(n0,N0) need not satisfy
the new rows. The finite adjacent complete-window tests retain actual
losses; extra nonunit binary precision is computed separately from contact.

For a weighted-precision repair with z-degree enlarged to N, the entire
integer-valued image is the canonical congruence lattice

    Lambda_N(rho)={J in Z[X]_(<=D): J(rho)=0 mod2^N}, rho=-F(2/3).

Indeed write f_k=[z^k]J(-F) and
r_k=2^(-k-1)sum_(i<=k)2^i3^(k-i)f_i for k<N. The source congruence makes
all r_k integral. P(z,Y)=J(-Y)+(3z-2)sum r_kz^k has full contact N and
P(2/3,-X)=J(X). With uniform 3^N clearing, its three-saturation is the same
lattice. Its determinant is2^N and, at an ordinary C, the entire root ideal
(X-C)Z[X]_(<=D-1) persists. Full rank and precision therefore do not exclude C.
For J=(X-C)^d the canonical lift uses full degree N and has one strict
coefficient sign. The last coefficient lies between
(C+c0)^d 3^(N-1)/2^N and 3^(N-1)(C+S_(N-1))^d/2^N, with
S_j=sum_(l<=j)c_l(2/3)^l. The [[theory/g1_tower/L11053_distinct_odd_source_price/_index|distinct-state source price]] gives lift logarithm
(log2(3)-1)N+O_C(log N). This is one captured lift, not a lower bound for
all low-degree alternatives.

Two different exact scalar kernels must be retained. Put h(z)=3z-2.
The ENTIRE zero-polynomial image kernel is

    ker(J:K_(n,N)->Z[X])=h K_(n-1,N).

Every Qj vanishes at2/3 precisely when the primitive h divides it over Z[z].
Division lowers degree and preserves formal order N. N stays fixed; the
lower space is not the adjacent normal window with a smaller contact order.
At full row ranks this quotient has rank five, with no section-height bound.

For the ACTUAL root set, put H_C=(F+C)/h. Its coefficients are integral
by the source prefix congruences. Synthetic division gives

    P=(Y+C)S+hR,
    P(z,F)=h(H_C S(z,F)+R),

where deg_Y S<=3 and deg_z S_j,deg R<=n-2. Therefore J(C)=0 is integrally
equivalent to the complete contact system

    [z^k] H_C sum_(j=0..3) S_j F^j=0, n-1<=k<N,
    R=-[H_C sum S_jF^j]_(<n-1).

The coefficient maps are
S_j=sum_(l=j+1..4)(-C)^(l-j-1)Q_l and
Q_j=S_(j-1)+C S_j, with S_4=0. Their l1 costs are at most
1+C+C^2+C^3 and1+C, respectively. These are fixed-C constants; no
changing local source is being made free.

The literal orbit gives an additional exact description. After the full even
block at odd count k, with E cumulative evens and ensuing y=x+1,

    [z^k]H_C=-2^(E-1)y.

Within a maximal odd run beginning at depth d and bank m, the entries are
-2^(E+d-s-1)3^s m for0<=s<d. Thus the binary valuations fall by exactly one
through the run, and the complete next even block resets the segment. All
coefficients are negative, but sign alone also holds for nonliteral controls.

These identities concern the FULL SCALAR kernel. They do not lift for free to
a bounded-degree formal u-module. The actual exit x0=8, C=9 starts with three
evens: F(0,u)=1+u+u^2. The constant coefficient of (F(z,u)+9)/(3z-2) would be
-(10+u+u^2)/2, not integral over Z[u], although its u=2 value is -8. Formal
containment, specialization index and the chosen lift norm remain paid.

The exact finite scope is120 source transports,20 Smith cases,9 complete block
cases before and after u=2,18 original-image cases,75 universal lifts,48
canonical root/jet cases,12 adjacent-window comparisons and9 entire integral
kernel comparisons. The latter use fixed actual sources C=3,8,28 at n=5,8,12,
N=2n-2, and compare full HNF lattices in both directions. The source-seven
root, signed ternary cycle and quinary cycle retain their roots. None of the
formal-word residues is asserted to realize an infinite ordinary H1 orbit.

The automatic transport proposal fails at exact source preservation; the
full-degree repair fails to select outside the permanent root ideal; the
low-degree repair leaves an explicit selected border in the H_C F^j system.
A quantitative fraction-free elimination or metric bound exploiting the
complete literal run/reset identities is the next needed tool. No such
cofinal bound is proved. The H1-restricted complete supplier remains
target-equivalent by consumer and vacuity, with no strictly weaker K.

**Current verification record.** The proofs above and the full finite
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/evidence/_index|transport and kernel checks]] have author standing.
Exact HNF comparisons verify both inclusions in the stated finite lattices;
they are not a proof of a cofinal height estimate or an independent review.
