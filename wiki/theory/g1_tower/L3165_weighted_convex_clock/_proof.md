---
name: theory/g1_tower/L3165_weighted_convex_clock/_proof
desc: |
  Convex assignment gives exact evaluation and Hasse divisibility, with the complete original-prefix normalization.
tags: []
sources: []
created: 2026-10-26T12:10:00Z
updated: 2026-10-26T12:10:00Z
---

# theory/g1_tower/L3165_weighted_convex_clock/_proof

***

This is an author-derived, nonperiodic interface. It supplies nonvanishing and
Taylor divisibility on every reset tape, including shallow bursts. It does not
supply small primitive coefficients, a useful lattice determinant, or escape
from common roots.

Let a tape have d_j,g_j>=1 and the original-bank coordinates

    S_(j+1)=S_j+d_j,
    T_(j+1)=T_j+g_j+d_(j+1),
    E_(j+1)=3^d_j E_j+(2^g_j-1)2^T_j,
    S_0=T_0=E_0=0.

The compatible bank rho has v2(3^S_j rho+E_j)=T_j. All basic X coefficients
3^S_j are odd; for j>=1 E_j is odd as well. No realizer is assumed.

For n>=2 choose any strictly convex integer clock W_0,...,W_(2n-2), and set

    F_W(X)=det(2^(W_(i+j)-T_(i+j))
                  (3^S_(i+j) X+E_(i+j)))_(0<=i,j<n).

The entries have valuation W_j at rho. The reverse permutation uniquely
minimizes their sum, so

    v2(F_W(rho))=n W_(n-1).                            (U1)

For the coefficient of Y^ell in F_W(rho+Y), replacing ell evaluated entries
by their X coefficients subtracts the corresponding T_j from the valuation
of that permutation term. Therefore, with T_max=T_(2n-2),

    v2([Y^ell] F_W(rho+Y))>=nW_(n-1)-ell*T_max.         (U2)

This is a Hasse coefficient, so no unpriced division by ell! occurs. Clearing
the dyadic denominator and removing the full integer coefficient gcd shifts
all these valuations by the same amount. For the primitive integer polynomial
P_W and V_W=v2(P_W(rho)), (U2) becomes

    v2([Y^ell] P_W(rho+Y))>=V_W-ell*T_max.              (U3)

In particular a finite family aligned by multiplying each P_W by
2^(Vstar-V_W) has value divisibility Vstar and first-derivative divisibility
Vstar-T_max. The same holds for all integer combinations. If samples differ,
use the largest actual original-prefix T_max among them; a restart is not a
new independent bank. The bound may be negative, in which case it gives no
additional divisibility. It is not an assertion that every derivative is
nonzero.

There is an exact cost whenever Z_j=W_j-T_j is also strictly convex.
All coefficients of each entry have valuation at least Z_j. In the leading
coefficient of F_W, the X coefficients have those valuations exactly, so
the reverse permutation is again uniquely minimal. Thus F_W has degree n
and its coefficient valuation is exactly n Z_(n-1). After full primitive
normalization,

    V_W=n[W_(n-1)-Z_(n-1)]=nT_(n-1).                 (U4)

One can always make both clocks convex on any FINITE prefix: choose
W_j=R j^2 with integer R>0 and 2R larger than every second difference of
T_j in that prefix. Equation (U4) shows that the arbitrary R is not free
precision. Its real coefficient cost remains in the primitive norm.

If an integer M>0 realizes the whole tape, (U1) makes P_W(M) nonzero and
2^V_W<=M^n||P_W||_1. For a lattice combination Q that might vanish at M,
a squarefree Q has Q(M) or Q'(M) nonzero. Equations (U2)-(U3) then give the
usual derivative-adjusted integer lower bound, with the exact original-prefix
loss T_max. A useful family of small such Q remains an open supplier. The
general volume-to-escape inference is still refuted by L3001's repeated-root
countermodel; (U3) is not a replacement for that missing arithmetic.

This construction removes periodicity from the value and first-jet interface
of an aligned polynomial attack. It does not remove it from a volume saving
or from coefficient content. On the recursive binary tape, quadratic weights
r=1,...,n+1 have full finite rank at n=3,4,5,6,8. Exact unimodular reduction
gives independent returned pairs of heights (72,72), (223,223), (485,494),
(857,917), (2082,2240); their common gcds are constant. The corresponding
common precisions are 82,192,368,624,1431 and prefix losses are
65,122,196,286,513. Every returned pair has negative derivative-adjusted
margin. These are returned vectors, not certified successive minima. A
constant gcd in these finite examples proves neither cofinal rank nor a
useful margin. The tested repair stops at a sufficiently short primitive
family at the exact price (U3)-(U4), not at a lack of a nonperiodic definition.

The controls are the original positive integer bank throughout, the
nonzero-evaluation test, the three constant-bank cyclic maps, and shallow
intermediate runs. No algebraic or positive-integer seed is obtained by taking
the limit of the compatible finite residues.

The sharper term-lattice first-jet bound, which also holds on arbitrary
tapes, is proved in [[theory/g1_tower/L3167_odd_entry_term_lattice/_index|L3167]].
The shared evidence recomputes the six tape families, including the shallow
fixture and actual integer seeds 7 and 13, rather than assuming an integer
realizer for a formal tape.
