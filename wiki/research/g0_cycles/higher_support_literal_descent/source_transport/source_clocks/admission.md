---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/admission
desc: "Full-determinant arithmetic, repeated-factor overlap, actual-arc admission, and affine reach without a return selector."
created: 2026-10-28T18:42:29Z
updated: 2026-10-28T18:42:29Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/admission

***

These author-recorded deductions qualify the
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/_index|closed-clock proof sketch]].
Use C(w)=sum_i m^(K-1-i)2^s_i and D(w)=2^A-m^K. The literal cycle has
phases bC(rot_i w)/D(w). Composition proves the rows and seam; odd
numerators and denominators make every stated exponent the exact valuation.
The [[theory/g0_cycles/L10592_closed_source_clock/_index|normalized-height equivalence]]
retains the complete determinant in LZ=b(2^h-1), and for unit forcing
ordinary admission is D|sum_i3^(K-1-i)2^s_i(2^h_i-1).

## Repetition retains prime powers

For a word u of counts(k,a), put delta=2^a-3^k and
E_d=((2^a)^d-(3^k)^d)/delta. Concatenation gives

    C(u^d)=E_d C(u),       D(u^d)=E_d delta.

Thus a repeated target has the same reduced conductor as u. Modulo delta,
E_d=d*3^(k(d-1)); since3 is a unit modulo delta,

    gcd(abs(delta),E_d)=gcd(abs(delta),d).

The factors are not generally coprime. At(k,a,d)=(3,5,5), delta=5,
E_d=3841105,D=19205525, and both factors contain5. If E_d|C(w), the
remaining exact admission test is delta|C(w)/E_d even in this ramified
case. At d=2 they are coprime because delta is odd.

For retained counts(15,24), E_3=186793 and delta=13. Every repeated
(5,8) target cancels186793 automatically, without forcing cancellation
of13. The primitive target of L10593 is a distinct kind of cancellation.

If w=B_0B_1 has balanced halves of counts(k,a), then

    C(w)=(2^a+3^k) C(B_0)+2^a(C(B_1)-C(B_0)).

Under ordinary whole-word admission, the first half is ordinary exactly
when D(w) divides C(B_1)-C(B_0). The carry is injective among words of
fixed counts: successively subtract the initial power of3 and use the
2-adic valuation to recover each next prefix sum. Also
abs(C(B_1)-C(B_0))<=2^(a-k)(3^k-2^k), since each carry lies between0
and that upper bound. If this bound is strictly below D(w)>0, a half
can be ordinary only when the halves agree. The size hypothesis remains
part of this conditional result. No unbounded logarithmic lower bound
or universal half-exclusion theorem is imported here.

## A smaller determinant need not divide the original determinant

The whole-determinant restriction is false for literal smaller targets.
The existing L2561 example has source word(1,3,2,1,1,2,5,1,1,4,7),
D=268258309, forcing59, source root1 and primitive period11, maximum139.
Its ordinary target111115 has D_target=295=5*59 and phases
(133,229,373,589,913,1399). The target prime5 is absent from the source
determinant and cancels in the target carry. Period falls to6, so original
lexicographic rank drops despite the larger maximum. Exact rows are
replayed here. For two fixed words under variable integer forcing, the
correct uniform integrality-transfer condition is containment of their
unit-forcing reduced conductors, not their entire determinants.

For an actual proper source arc u from x_i to x_j, counts(k,a), composition
gives an unrestricted exact repair:

    2^a x_j=3^k x_i+b C(u),
    y=b C(u)/D_u=x_i+2^a(x_j-x_i)/D_u.

On an ordinary source, y is integral exactly when D_u divides x_j-x_i.
For source conductor q, its target conductor divides q exactly when
D_u divides q(x_j-x_i). This uses odd D_u and integer qx_i, without
assuming D_u|D_source. Every target row is supplied by the arc word.
The finite replay covers310 proper arcs: all phases and proper lengths
of the retained word and the seven ordinary controls. Only words12
and21 in the positive 3x-1 cycle through17 give positive nonconstant
ordinary returns among these tests. They reconstruct the cycle through5.
The retained word has none. A positive-unit source-dependent contracting
arc satisfying this divisibility and nontriviality is still unknown.

## Quotient recovery and its actual-return repair

For sixteen explicit primitive words w at twice counts(k,a) with
E_2|C(w), let lambda_i=C(rot_i w)/E_2. Compare every lambda_i modulo
delta with C(u) for every positive word u of counts(k,a). Thirteen
inputs have a match. The three failures are

    1111125114       delta269,
    111121132135     delta1319,
    11112143113122   delta1909.

For the first, the actual phases have numerators
(179,403,739,1243,1999,3133,2417,235,487,865) over269; their residues
are(179,134,201,167,116,174,265,235,218,58). None occurs among the
66 carry residues of the70 shorter positive words. These rational
counterexamples refute recovery from E_2-cancellation alone, including
all phases; they do not refute recovery from an ordinary unit source.

A signed four-phase repair succeeds. On the first source,
-2x_0+3x_1+x_2-x_3=347/269 is already on the literal lower five-cycle
(347,655,1117,905,373)/269, word11232. The bounded repair tries every
four-phase support with nonzero coefficients of absolute value<=3 and
sum1, then the first exact repeat within2K edges below the original
maximum. It finds15,47,66 target classes respectively for the three
failures. On the original retained word all152880 coefficient tuples
fail the p-cancellation filter. This limits that bounded family only.
Band composition and the clock construction are tested repairs beyond it.

## Arithmetic reach supplies no useful cycle

Suppose a rational3x+b cycle has both exponent1 and exponent2. Write its
phases as n_i/q in lowest terms and put g=gcd_i(n_i-n_0). All n_i,q
are odd. Reducing an exponent1 row modulo g gives n_0=-bq; an exponent2
row gives n_0=bq. Hence g|2bq. Any common divisor of g and q divides
n_0, contradicting reducedness; thus gcd(g,q)=1 and g|2b. For unit
forcing all phase differences are even, so g=2.

The integer affine mass-one span of the source phases is therefore
(n_0+g Z)/q. At b=1 it contains every odd numerator overq and every
odd integer. This is exact arithmetic reach, not a useful-return theorem.
It requires no positivity or rank control on the coefficient vector.

There is even an explicit four-phase law. For an exponent1 row set
A=3x_i-2x_(i+1)=-b; for an exponent2 row set
B=4x_(j+1)-3x_j=b. Both coefficient sums are1, so

    (r+1)B-rA=(2r+1)b

has coefficient sum1 and at most four actual phases. On the first
retained band it supplies the ordinary integer3 and cancels every
conductor factor, but3 goes to5 and then1. Nontrivial periodicity fails.
For multiplier5 and offset controls the phase lattice need not be all
odd integers: tested gaps include4 for multiplier5 and offset281 and118
at the offset59 endpoint. None of these lattice identities forces the
full-determinant nonrotation clock branch required by L526.
