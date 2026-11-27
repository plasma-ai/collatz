---
name: theory/g1_tower/L3167_odd_entry_term_lattice/_proof
desc: |
  Complete interpolation, rank, odd-index, sparse-generation and local escape arguments, with the short-coset gap exposed.
tags: []
sources: []
created: 2026-10-26T12:10:00Z
updated: 2026-10-26T13:09:25Z
---

# theory/g1_tower/L3167_odd_entry_term_lattice/_proof

***

The coordinates and compatible dyadic bank are those of
[[theory/g1_tower/L3165_weighted_convex_clock/_index|L3165]]. The fixed
calibration, where used, is the binary tape of
[[theory/g1_tower/L3166_binary_h1_content_norm/_index|L3166]]. Every
assertion below retains these scopes; no integer realizer is assumed.

## 2. Odd entry interpolation costs no odd index

For any reset tape retain the original coordinates S,T,E and write

    L_j(X)=3^S_j X+E_j.

Let Z_j and W_j=Z_j+T_j both be strictly convex integer clocks on
0,...,2n-2. Put m=n-1. For a permutation pi of 0,...,n-1 define

    P_pi(X)=2^(sum_i Z_(i+pi(i))-n Z_m)
                 product_i L_(i+pi(i))(X).                         (P1)

The exponent is nonnegative by discrete Jensen, since the indices have mean
m. These are integer polynomials. Let T_n be their integer coefficient
lattice in Z[X] of degree at most n. If rho is the compatible original bank,

    v2(P_pi(rho))=sum_i W_(i+pi(i))-n Z_m >= nT_m=:V.              (P2)

This uses the full compatible tape only to define rho. For a full integer
realizer M, the same identity holds at that ONE original M. No reset changes
the unknown. Every member of T_n has value divisibility at least V, even if
its value is zero.

For independently chosen h_ij in {1,3}, define

    A_h(X)=2^(-nZ_m) det(h_ij 2^Z_(i+j) L_(i+j)(X)).              (P3)

The unique reverse-permutation minimum for Z proves that A_h is integral
and has odd coefficient content. The unique reverse minimum for W proves
v2(A_h(rho))=V. These statements do not depend on symmetry of h. Let Lambda_n
be the integer span of all these A_h. Expansion gives Lambda_n subset T_n.

Take the mixed finite difference in the n distinct entries (i,pi(i)),
changing their multipliers from 1 to 3. A determinant is multilinear in its
entries. After all n differences only the pi term survives, giving

    sum_(epsilon in {0,1}^n) (-1)^(n-|epsilon|) A_(h(epsilon))
        =sgn(pi) 2^n P_pi.

Consequently

    2^n T_n subset Lambda_n subset T_n.                           (P4)

The index between the two full-rank lattices is a power of 2, at most
2^(n(n+1)). There is no odd interpolation loss. A short member of T_n is
also a determinant-family certificate after multiplication by 2^n; the
valuation and coefficient norm gain the same n bits, so its primitive
margin is unchanged. One may work directly in T_n without enumerating the
2^(n^2) multiplier choices.

For positive gaps the rational numbers u_j=E_j/3^S_j strictly increase,
because u_(j+1)-u_j=(2^g_j-1)2^T_j/3^S_(j+1)>0. Thus the L_j have distinct
rational roots. The reverse term is a scalar times L_m^n. For even n the
identity term product_i L_(2i) does not contain L_m, and their gcd is one.
For odd n>=3, swap the adjacent rows k,k+1 in the identity, where 2k=m.
The resulting term replaces L_m L_(m+2) by L_(m+1)^2; it does not contain
L_m. Therefore the reverse, identity and this adjacent-swap term have gcd
one. By (P4) the FULL odd-entry family has gcd one for every n>=2.
This is not a conclusion about a short subfamily.

## 3. Exact rank and three-primary covolume

Now assume g_j=1 and strictly increasing depths d_j. Then S is strictly
increasing and strictly convex, and E_j is a 3-adic unit for j>=1. Put

    b_0=0,       b_k=k S_(k-1) for k>=1.

For every Q in T_n,

    3^b_k divides [X^k]Q,       0<=k<=n.                         (P5)

To prove this term by term, choose the k marked entries contributing their
X coefficients. Their row indices and column indices are each distinct,
so their total index is at least k(k-1). Convexity and monotonicity of S
give sum S_(i+pi(i))>=kS_(k-1). An unmarked entry with index zero makes the
term vanish and cannot violate this bound. Equality forces exactly the
first k rows and columns, paired in reverse order; strict convexity makes
all their indices k-1.

The lower bound is sharp as a full lattice statement. For 1<=k<=n choose
pi_k to reverse the first k indices and fix the rest. The coefficient in
column k has valuation exactly b_k; coefficients in columns ell>k have
valuation strictly greater than b_ell, because pi_k is not the required
first-ell reversal. For row zero choose the n-cycle
pi_0=(1,2,...,n-1,0). Its constant coefficient is a unit. For n>=3 it is
not the first-ell reversal for any ell>=1: its first value would force
ell=2, whereas its second value is 2, not 0.

After dividing column k by 3^b_k, these n+1 rows are lower triangular modulo
3 with nonzero diagonal. They are independent over Q. Combined with (P5),
this proves, for every n>=3,

    rank T_n=n+1,
    v3(det T_n)=B_n:=sum_(k=1)^n k S_(k-1).                      (P6)

Here det means the positive coefficient-lattice covolume. The proof is
independent of the chosen convex Z: all its term scalings are 3-adic units.
This is an exact lattice index, not the coefficient content of an individual
Hankel determinant. It also proves the same odd-primary index for Lambda_n.

## 4. Every other odd prime: a finite base and an all-order induction

For any odd prime p other than 3, forget the dyadic row scalars and let V_n
be the span over F_p of the degree-n homogeneous permutation products.
Appending a fixed last row and column, or swapping the last two, shows

    L_(2n) V_n + L_(2n-1)^2 V_(n-1) subset V_(n+1).              (P7)

Adjacent linear forms are relatively prime over F_p, because

    L_(j+1)-3^d_j L_j=2^T_j

and the homogeneous determinant of L_j,L_(j+1) is 3^S_j 2^T_j, a unit at p.
If V_n and V_(n-1) are the full spaces, the two spaces on the left of (P7)
have dimensions n+1 and n and intersection
L_(2n)L_(2n-1)^2 Sym^(n-2), of dimension n-1. Their sum has dimension n+2,
the full next space. Thus fullness at two consecutive orders propagates
to every later order. This argument does not assume strict convexity of S.

For the recursively constructed binary H1 tape of L3166, the first
depths are 5,9,14,17,21,26,29,34,38. Exact Hermite reduction of the complete
term lattices with Z_j=j(j-1)/2 gives

    det T_4=2^288 3^164,
    det T_5=2^643 3^389.                                        (P8)

The shared executable evidence recomputes every input term and verifies the
unimodular matrix at each Hermite step. Its retained asset contains the two base HNF matrices, and the checker recomputes them. These are finite computational bases for (P7), not growth fits.
Changing Z rescales each generator by a power of 2, so it cannot change an
odd-primary localization. Equations (P6)-(P8) prove on this entire infinite
nonperiodic tape, for every n>=4 and every admissible Z,

    det T_n=2^(a_n(Z)) 3^B_n,          a_n(Z)>=0.                 (P9)

In particular there is NO prime >=5 in this lattice's covolume at any later
order. No formula for a_n(Z) is asserted. On this tape B_n=n^4/2+O(n^3).
The large known three-primary index is a cost of the lattice. It is not a
new favorable content saving of that size in a single polynomial.

## 5. A cofinal sparse family that retains the exact odd index

There is no need to enumerate permutations in order to continue this test.
Use the complete term lattices through n=5. For n>=6 and the least clock
Z_j=j(j-1)/2, form a sublattice R_n from:

- 2^(n(n-1)/2) L_(2n-2) times a basis of R_(n-1);
- 2^(n(n-2)) L_(2n-3)^2 times a basis of R_(n-2);
- the n+1 triangular witness terms from section 3;
- the n-1 terms reversing both blocks of a cut at k, 1<=k<n.

Every generator is an actual member of T_n. The first two families give
(P7); the triangular witnesses give equality at 3. Hence R_n is full rank
and has exactly the same odd covolume 3^B_n at all n>=4. The last group is
included as a concrete first test of cheaper two-primary generation, not as
an unproved generation theorem. There are only 4n-1 supplied rows at each
new order, and Hermite reduction retains n+1. Its two-primary index may
exceed that of T_n. The test compares the two by freshly recomputing the
complete lattices at n=6,7; no cached success output is an input.
The measured extra two-primary exponents are 15 and 34 at these two orders,
so this sparse family is already a proper sublattice there. Its useful finite
margins do not require equality with the full term lattice.

## 6. The exact first-jet assignment bound

For every Q in T_n a sharper bound than V-T_(2n-2) is available. Let m=n-1,
and for s in 0,...,2m put k=|s-m|. If k>0 put epsilon=sign(s-m). Define

    J=min_s { Z_s+(m-k)W_m+k W_(m-epsilon)-n Z_m },              (P10)

where the k=0 term is interpreted as Z_m+mW_m-nZ_m. Then

    v2(Q'(rho))>=J.                                           (P11)

Fix the differentiated entry (i,j), with s=i+j. The remaining row and
column sets have a unique reverse matching minimizing the strictly convex
W cost. It has m-k indices m and k indices m-epsilon. Adding the marked
entry's coefficient cost Z_s proves (P10). Minimizing over all marked
entries gives the bound, which is also the exact minimum over all marked
permutation terms before their possible cancellation. The bound survives
all integer combinations. There is no assumption about concavity of higher
jet costs and no assertion that the derivative value is nonzero.

At n=7 on the binary tape, J=573 while the former bound is 462. Exact marked
assignment enumeration checks (P10) on irregular gaps, the H1 shallow-burst
tape and the actual seed-seven bank at n=2,...,6. The first-jet statement
does not exclude shallow bursts from the universal tape domain.

## 7. Root escape in the short part, using reduction modulo 3

For the affine-reduction assertion assume the unit gaps and strictly
increasing depths of section 3. Let nonzero Q in T_n have full integer
content C, put P=Q/C, a=v2(C),
c=v3(C), and H=log2||P||_1. From (P5), if

    c<b_2=2S_1,                                               (P12)

then P modulo 3 is a NONZERO affine polynomial. The coefficients of degree
at least two vanish modulo 3, and primitive content ensures not both of the
first two coefficients vanish. Therefore for every integer M at least one
of P(M),P'(M) is nonzero modulo 3. This gives local first-jet escape without
requiring P to be squarefree over Q. If M>0 realizes the full tape, then

    log2 M >= (J-a-H-log2 n)/n.                               (P13)

Taking s=m in (P10) shows J<=(n-1)T_m<=V, so either nonzero
value has at least the stated J-a divisibility. The factor n prices
the derivative's ordinary coefficient norm. Its absence
from a displayed finite raw jet margin must not be mistaken for its absence
from this integer bound.

There is a stronger value-only form. Let finitely many primitive P_i from
T_n have no common root among 0,1,2 modulo 3. At least one P_i(M) is nonzero
for every integer M. Each has precision at least V_i=V-v2(content Q_i), so

    log2 M >= min_i (V_i-log2||P_i||_1)/n.                    (P14)

No derivative loss occurs. Two independent nonzero affine reductions suffice;
one nonzero constant reduction already suffices. This is a verified root
check at all integers, not a generic assertion that a squarefree polynomial
cannot vanish at M.

**Open supply assertion (L3168).** Prove on cofinal orders that
the concrete R_n contains a finite primitive family covering all three
residue classes as above, with

    min_i (V_i-log2||P_i||_1)/n -> +infinity.                  (PCS)

Alternatively prove the first-jet version (P12)-(P13) cofinally. Either would
exclude every integer realizer of this particular nonperiodic H1 tape.
Neither is proved. The root-escape condition is now an explicit congruence
condition on the short vectors; it is not inferred from rank, covolume or
the gcd of the whole family. For a whole L527 proof, arbitrary-H1 selection still requires
an orbit-selected version covering arbitrary residual integer H1 tapes,
including shallow bursts. The fixed-tape PCS assertion is not claimed to
be strictly weaker than L527 or equivalent to it.

## 8. First tests, exact scope, and the deciding failure

Every displayed finite H below is a bit-length upper bound on log2||P||_1,
so the resulting displayed margins are conservative. The complete
term-lattice test at n=3,...,7 has full rank and first returned
primitive pairs with constant polynomial gcd. More specifically, a prefix
of at most two returned vectors covers all three residues modulo 3. At
n=3,5,6 one returned polynomial already reduces to a nonzero constant. At
n=7 the first two have (H,V)=(410,798),(411,799), with residue roots {2} and
the empty set. These are exact finite certificates under (P14), not a proof
of (PCS), and the returned vectors are not certified successive minima.

The recursive sparse family has the same tested property through n=14.
At n=14 its first two primitive vectors have degree 9, H=2813,2814,
V=5660,5660, and residue roots {0},{2}. The conservative common raw margin
is 2846 bits before division by n. The two-primary covolume exponent is
29543 and the exact three-primary exponent is 21372. This confirms that
the sparse replacement retains useful finite certificates. It is not an
asymptotic height estimate and does not transfer the calibration to every
H1 tape. None of these finite lower bounds improves the logical fact that
a finite compatible positive residue is not an infinite integer realizer.

The false shortcut was tested on the actual constant-bank cycles for
(multiplier,offset,depth,gap)=(3,+1,1,1),(3,-1,2,1),(5,+1,2,3).
At orders 3,4,5 the FULL term families have gcd one, yet every genuinely
short returned polynomial vanishes at the actual bank M=1. The short
family's gcd has degree one. Thus full-family gcd one plus a short-vector
existence theorem cannot provide root escape. The direct determinant
tests retain the integer valuation ceilings in all three controls, and
the original seed-seven fixture still gives Delta=9(M-7)/4096.

The repair following this failure is precisely the short modulo-3 condition
in section 7, and its first test is the finite residue coverage just reported.
The repair is not refuted by the controls: a short control polynomial cannot
cover the residue of its actual integer root. The strictly increasing depth
assumption is used only where stated in the 3-adic column argument; it is
not silently imposed on arbitrary H1 tapes.

The remaining gap cannot be supplied by ordinary geometry of numbers alone.
Volume controls a product of successive minima, and permits the small
vectors to lie in one residue-kernel sublattice. The original repeated-root
countermodel and the actual cyclic tests pinpoint the missing assertion.
The positive finite margins suggest a concrete next attack: a bound for
the shortest vector in each needed mod-3 coset of the ACTUAL recursive
lattice, or a dual-lattice obstruction showing that failure forces an
excluded original-bank condition. No such bound is established here.

The algebraic full-rank and odd-index route has therefore reached a precise
new endpoint. It does not stop at the old lack of a nonperiodic determinant
definition or at an unknown all-prime covolume. It stops at quantitative
coset access in the short part, with the same-bank value bounds already
available. The independent U, arithmetic-content and carry routes retain
their distinct gaps; none is declared closed by this construction.
