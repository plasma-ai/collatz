---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/image_selection
desc: "Exact final-image residue matching, adjacent-pencil repair and the remaining root-aware selected minimum."
created: 2026-10-29T09:40:26Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/image_selection

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]], with depths tending to infinity at all sufficiently
late pd times. The integer-source price interface is in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/_index|the original-source price argument]]. This
calculation attacks the final-image price left by [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/coupled_cores|the complete coupled-core calculation]].
It does not prove a cofinal supplier or establish an infinite ordinary
realization of the calibration. Every new deduction below has author
standing only. The lattice comparison recovers the existing
[[theory/g1_tower/L1455_growing_carry_image_index/_index|L1455 selected-minimum problem]],
and does not reopen its finished index work.

## The exact extra-prime mechanism

Use q=2/3, R_j=j(j+3)/2, z_j=2^j q^R_j and Z_m=sum_(j=0..m) z_j.
For the complete coupled core with parameter b>=2, put

    h=b+3, L=b+7, k=max{j:R_j<=L}, ell=max{j:R_j<=2L},
    (a,v,c,d)=(z_h,z_(h+1),z_(h+2),z_(h+3)),
    P=Z_k-1, Q=Z_ell-Z_k, T=Z_(h-1), U=a+v,
    u0=ad-vc=-(5/9)vc, u1=Qc-Pd, u2=Pv-Qa,
    A=u0+u1+u2, B=u0+u1 T+u2(T+U).

These are the complete coefficients of the original affine pencil; the
early prefix and every intervening deposit remain present. Direct
subtraction gives

    B-T A=u0(1-T)+u2 U.                            (1)

At any prime p outside {2, 3, 5}, u0 is a p-adic unit. If U is also a
unit, the two simultaneous divisibilities A=B=0 modulo p^s are exactly

    P = a+(a-c)(T-1)/U modulo p^s,
    Q = v+(v-d)(T-1)/U modulo p^s.                 (2)

Indeed A=0 and (1)=0 form the linear system in (P,Q) with rows
(v-d,c-a) and (Uv,-Ua). Its determinant is Uu0, a unit.
Solving the system gives (2); solving modulo every p^s proves the
equivalence at each precision. Thus the extra prime in the final
coefficient gcd is a match of TWO complete prefix residues. It need
not divide any common cofactor. When U is not a unit, (1) still applies;
modulo p, A=B=0 then requires T=1. The unit formula is not silently
extended across this exceptional case.

The final integer pair in the retained normalization is

    (A*,B*)=3^H(A,B)/2^m,
    H=R_h+R_(h+3)+3, m=R_(h+1)+h+4.

For p outside {2, 3}, its common p-adic order is exactly the minimum of
the orders of A and B. No power of two or three used for clearing
changes (2) at p=7 or 19.

At b=17, modulo 19, the data are

    (a,v,c,d)=(6, 8, 5, 10), (P,Q)=(13, 13), T=4,
    (u0,u1,u2)=(1, 11, 7), A=B=0.

Modulo19^2, A=0 but B=304=16*19, so the common19 order is exactly1.
At b=19, modulo 7, the data are

    (a,v,c,d)=(3, 6, 1, 4), (P,Q)=(0, 3), T=5,
    (u0,u1,u2)=(6, 3, 5), A=B=0.

Modulo7^2, A=21 and B=0, so the common7 order is exactly1. In both
cases u0 is nonzero. This explains the image factors which the
bounded common cofactor content could not explain.

## Prime-power lifting keeps the complete cutoffs

The modular source has exact safe antiperiods. For p=7, take
t=6*7^(s-1). The elementary lifts of 2^3=1 and q^3=-1 modulo 7 give
2^t=q^t=1 and q^(t/2)=-1 modulo 7^s. Since

    R_(j+t)-R_j=t*j+t(t+3)/2,

we obtain z_(j+t)=-z_j modulo 7^s. Therefore z and Z are periodic
modulo 7^s with period 12*7^(s-1); their sum over that period is zero.

For p=19, take t=9*19^(s-1), which is odd. The elementary lifts of
2^9=-1 and q^9=1 modulo 19 give 2^t=-1 and q^t=1 modulo 19^s. The
same exponent difference is now a multiple of t, so again
z_(j+t)=-z_j. A period for z and Z is 18*19^(s-1), with zero period
sum. These lifting facts follow directly by binomial expansion of
(1+pw)^(p^(s-1)), and its negative, modulo p^s.

Consequently divisibility of the whole image by p^s is decided by the
three residues h,k,ell modulo the displayed period. This is NOT
periodicity in b alone: k and ell are the actual square-root cutoffs.
Discarding them would discard the complete original head.

The exact first lift test finds 7^2 at b=1556, 7^3 at b=6120, and
19^2 at b=46389. The finite search through b=100000 finds no 7^4,
19^3 or 19^4; those nonfindings have only the stated finite scope.
Neither the antiperiod nor these occurrences supplies a rate for the
WHOLE coefficient gcd. In particular no O(log b) valuation bound, no
independence assertion and no quadratic lower bound for its logarithm
is inferred. The old single-pencil requirement remains

    log2 g_b >= (log2(3)-1)b^2/2 + a useful surplus,

up to its recorded O(b) term. The local residue mechanism does not
close that inequality.

## Repair: combine adjacent complete pencils before pricing

Let p_i(X)=a_i X+b_i be the complete primitive coupled pencils. Both
coefficients are odd, and the held exact source orders are

    e_i=R_(i+5)+3i+20,  v2(p_i(xi))=e_i,
    xi=-sum_(j>=0)z_j in Q_2.

For a finite interval b<=i<=b+w, w>=1, use the SAME target precision
E=e_(b+w) and the full integer lattice

    Lambda=span_Z {2^(E-e_i)(a_i,b_i): b<=i<=b+w}.  (3)

Integer combinations retain divisibility by 2^E. Their coefficient
norm may be much smaller than that of an individual input. All input
scale factors are included in (3), and complete coefficient content
is divided only after a vector has been selected.

There is an exact all-order binary-index calculation. For i<j,

    det(p_i,p_j)=a_i p_j(xi)-a_j p_i(xi)

has binary order e_i, since a_i,a_j are odd and e_i<e_j. The scaled
minor in (3) therefore has order 2E-e_j. Every minor is divisible by
2^E, and a minor using the last row has EXACT order E. Thus

    det Lambda=2^E delta,  delta a positive odd integer.             (4)

The odd factor is the gcd of the fully scaled minors after removing
this common power of two. No bound for delta is automatic.

The exact finite test keeps all coefficients, constructs the full
rank-two integer HNF and performs unimodular planar reduction. It
then divides each output's complete content, debits its binary part,
and checks its value at a literal source residue to enough bits that
every reported exact valuation is witnessed by a nonzero residue.
There are 24 declared windows, with starts2, 8, 17, 30, 50, 70 and widths
1, 2, 4, 8. All six width-two windows give two independent primitive
pencils with positive gain, although every individual coupled pencil
in the retained tested range loses its price.

At b=70,w=2, E=3316 and delta=15. Both primitive output norms have
1659 bits; their exact source orders are 3316 and 3317. Thus every
positive integer source realizing the needed single prefix obeys
C>2^1657: one of two independent affine forms is nonzero at C, both
have norm below 2^1659, and both have at least 3316 bits. This is one
finite-prefix bound. It neither gives one ordinary infinite realizer
nor rules out all such realizers asymptotically.

The 99 consecutive width-two index checks also retain b=94, where
delta=6561. Thus the small odd factors in the six selected windows
must not be read as a bound delta<=15. An all-order bound on delta,
or on the reduced second direction, is not established by this test.

## The repair reaches the existing selected-minimum gap

The ambient lattice for an ACTUAL fixed integer C is

    Gamma_E(C)={(a,b) in Z^2: aC+b=0 modulo 2^E}
              =Z(1,-C)+Z(0, 2^E).                  (5)

For any nonroot (a,b) in this lattice,

    2^E <= |aC+b| <= max(1,C)(|a|+|b|).           (6)

For E sufficiently large, its shortest Euclidean vector is
plus or minus(1,-C). To prove this, every root vector is an integer
multiple of that primitive vector, while any nonroot vector has
Euclidean norm at least2^E/sqrt(C^2+1), by Cauchy-Schwarz. This
exceeds sqrt(C^2+1) once 2^E>C^2+1. Rank two, exact index2^E and
a very short vector therefore coexist with a long nonroot direction.

The exact finite controls use C=8, 9, 63, 25 and E=40, 80, 160, 320.
All preserve the root and satisfy (6). Equation(5) is an ambient
control, never a claim that a literal degree-restricted image equals
the entire congruence lattice. The actual source63 minor identity
in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/coupled_cores|the complete coupled-core calculation]] remains a literal control as well.

For comparison, write lambda1 for the shortest Euclidean length of
the actual lattice (3), whose determinant is (4). A reduced basis
u,v satisfies

    ||u||_2=lambda1,
    ||v||_2 <= (2/sqrt(3))*2^E delta/lambda1.

Indeed reduction gives |<u,v>|<=||u||_2^2/2 and ||v||_2>=||u||_2,
so the sine of their angle is at least sqrt(3)/2. At least one
basis vector is nonzero at C. Consequently a sufficient cofinal
shape estimate is

    lambda1/delta -> infinity along selected orders.              (7)

The integer consumer would then give
C >= sqrt(3/8)*lambda1/delta, a contradiction to fixed C.
This is the same arithmetic difficulty isolated by L1455; changing
the generators has not discharged it. On (5), lambda1 stays equal
to sqrt(C^2+1) while delta=1. No inference from a small odd index
to(7) is permitted.

For unrestricted formal tapes, a pair-only assertion can demand
irrationality and need not have the strength of L527. The complete
root-aware supplier QUANTIFIED ONLY OVER ACTUAL INTEGER H1 ORBITS
is target-equivalent: its consumer contradicts such an orbit, and
L527 makes the premise empty. No independently confirmed strict weakening
or K claim is asserted.

## Post-mortem and next mathematical obligation

The extra primes are genuine final-image residue matches, with
explicit lift formulas; they are not additional cofactor divisors.
The one-prime repair still lacks the required growth rate. Combining
complete adjacent pencils is a successful FINITE repair of their
individual negative prices. Its exact ambient control and the L1455
comparison locate the remaining failure: it must estimate a selected
nonroot direction, rather than another determinant or index alone.

No new full-H1 shape estimate is obtained. The continuing whole-target
operation is to use the literal run/reset structure in a quantitative
bound on the original evaluation class in the full contact image,
retaining its integral lift and complete coefficient height. The
formal zero-image kernel and the actual-root kernel remain distinct
as in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/transport|the two complete scalar kernels]]. This is the existing hard link,
not a newly solved reformulation. A larger lattice census is not
the next mathematical step; a bound exploiting more literal source
structure is required. The primitive native and weighted-contact alternatives retain their
separate exact price and acquisition gaps.

All algebra here preserves the signed-three and quinary root controls.
No sign-free congruence fact is claimed to distinguish them. The
original seed-seven check Delta(M)=9(M-7)/4096 still vanishes at 7.
Finite prefixes, the formal xi and changing finite positive realizers
never replace the one positive integer required by L527.

**Current verification record.** These deductions are author-recorded.
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/evidence/_index|The exact evidence]] regenerates the
declared finite inputs and checks the complete integer images and controls.
No independent review, cofinal selected-price bound or proof of L527 is claimed.
