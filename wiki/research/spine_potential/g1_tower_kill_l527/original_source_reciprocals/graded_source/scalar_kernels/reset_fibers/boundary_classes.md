---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/boundary_classes
desc: "Integral degree-boundary projection supplies an exact value character, while balanced digits decide finite whole-image norm minima."
tags: []
sources: []
created: 2026-10-29T17:35:00Z
updated: 2026-10-29T17:35:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/boundary_classes

Use the full triangular module K_(d,s,N) and its original-image map
from the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/literal_transport|literal transport calculation]]. The purpose is to choose
a nonzero-value class *before* pricing a completed coefficient vector.
A new direction in the polynomial image alone does not guarantee this.

## The complete degree boundary

Let A be the entire N-row contact matrix for source degrees0 through d,
and let B consist of the columns z^i G^(d+1), 0<=i<=s+d+1.
Put V_old=sum_(j=0..d)(s+j+1) and t=s+d+2. Define

    K_old=ker_Z A,    K_new=ker_Z [A B],
    Lambda={v in Z^t: Bv belongs to A Z^V_old}.

Projection onto the new top coefficient row gives the exact sequence

    0 -> K_old -> K_new -> Lambda -> 0.                    (1)

Indeed a projected kernel vector has an integral old-head completion
by definition, and such a completion conversely gives a vector in
K_new. Zero projection means precisely the entire old kernel. Integer
HNF of the projection of the *whole* K_new, retaining its unimodular
transformation, produces a basis of Lambda with integral lifts; the
zero projected rows give K_old. Clearing separate rational null vectors
would not warrant this integral exactness.

When A has full row rank,

    [Z^t:Lambda]
      =[Z^N:A Z^V_old]/[Z^N:A Z^V_old+B Z^t].              (2)

The map v -> Bv onto (A Z^V_old+B Z^t)/A Z^V_old has kernel Lambda,
which proves (2). This index prices admissibility of a boundary row,
not the height of its completed old coefficients.

For an actual source C, let nu_old be the minimum binary order of the
nonzero values of the old full image. Define

    chi(v)=J_lift(v)(C) modulo 2^nu_old.                    (3)

This character is independent of the integral completion: two completions
differ by K_old. A nonzero character guarantees a nonzero actual value
for every completion. If the new value ideal has binary order nu_new,
then the image of chi has order2^(nu_old-nu_new). This follows either
from the two value ideals or from the gcd of the values of a lifted
basis of Lambda together with the old image values. In particular a
strict value-order drop supplies a basis row realizing nu_new.

For a formal tape, the same finite character is computed using a
compatible unchanged-source residue of enough binary precision.
Nonzero character then asserts two-adic nonvanishing only, not the
existence of a positive integer with that infinite itinerary.

Correcting a completion by the full old kernel preserves its top row
and chi. Exact HNF, unimodular LLL and rational nearest-plane reduction
give explicit completions; their norms are upper bounds only. Five
complete tests, with D=d+1 as the new degree, give:

| Source | d | s | N | log2 boundary index | nu_old | nu_new | Value quotient bits |
|---|---:|---:|---:|---:|---:|---:|---:|
| C63 | 4 | 4 | 29 | 11 | 39 | 34 | 5 |
| C63 | 6 | 6 | 54 | 38 | 71 | 71 | 0 |
| Unit reset | 6 | 6 | 54 | 3 | 67 | 67 | 0 |
| Half clock | 4 | 4 | 29 | 1 | 40 | 39 | 1 |
| C28 | 6 | 6 | 62 | 55 | 81 | 77 | 4 |

Each displayed boundary index is a pure power of two. The entire old
kernel, every contact equation and the column-lattice identity (2) are
checked. The N54 controls have no new value class despite their boundary
extensions.

At C63,d=4,s=4,N=29, the boundary monomial S_5=z^2 has a retained
completion whose full coefficient norm has20 bits. Its primitive image is

    -318583 -113018 X -5423868 X^2 -1447294 X^3
              +57767 X^4 +8748 X^5.                        (4)

The original norm is7369278 and its value order is37, strictly below
nu_old=39. Thus this constructor does not turn a one-coefficient top
row into a comparably small whole lift. A half-clock monomial top row
has a retained19-bit completion, and a C28 new-class completion has
72 bits. These witnesses prove existence, not optimality; better
completions are not excluded by their sizes.

## Exact norm minima in a scalar value lattice

The whole odd-saturated C63 image at D=5,s=4,N=29 is exactly

    L_34(63)={J in Z[X]: deg J<=5, J(63)=0 modulo 2^34}.    (5)

This follows from inclusion and equal index. A scalar evaluation
congruence has index2^34 because the constant coefficient gives a
surjective evaluation map modulo2^34; the complete image has this
same index. This conclusion uses the full image, not selected LLL rows.

For any integer C>=2 and degree cap D, an l1-minimal representation
v=sum_(i=0..D) a_i C^i can be chosen with |a_i|<=C/2 for i<D.
When a lower digit is outside that range, replace it by a_i-C or
a_i+C and carry one unit to a_(i+1). Its absolute value drops by at
least1, while the next digit's increases by at most1. Processing
digits from low to high therefore never increases the total norm.
For odd C the balanced lower digits are unique. For even C retain
both signs at a tie. Hence the exact fixed-value minimum is

    m_D(v)=min_(a congruent v mod C, |a|<=C/2)
                  (|a|+m_(D-1)((v-a)/C)),
    m_0(v)=|v|.                                            (6)

To minimize over all nonzero values in L_nu(C), start with an actual
candidate of norm B. Any better polynomial has value u 2^nu with

    1<=|u|<=floor(B C^D/2^nu).                              (7)

Negative values have the same minimum. Thus (6) on this finite range
decides the whole minimum, provided the resulting balanced polynomials
belong to the complete image. Equality with L_nu(C) ensures membership.
For a selected new value class, omit multiples of2^(nu_old-nu).

At C63,D=5,nu=34, the value2^34 has exact minimum norm124, attained by

    (16,17,-28,-26,20,17).

This B makes the bound (7) equal to7. For u=1,...,7 the respective
exact minima are124,136,118,126,174,218,160. Therefore the minimum
norm in the entire image, excluding the actual-root subspace, is118:

    J_*(X)=-15-11X-20X^2-16X^3-4X^4+52X^5,
    J_*(63)=3*2^34.                                        (8)

It is primitive and lies in a new value class. Both the124-norm and
118-norm polynomials also lie in the raw integral image: their retained
complete lifts have clearing multiplier1. Odd saturation hides no
denominator for either witness. This is a norm minimum, not a maximum
over the degree-normalized gain of all values. The conservative gain
of (8), using bit length to bound the logarithmic norm, is27/5, below
the fixed-integer ceiling log2(63).

Five more complete images equal their scalar evaluation lattices and
have the following exact minima outside the actual-root subspace:

| C | D | s | N | nu | Minimum original l1 norm |
|---|---:|---:|---:|---:|---:|
| 63 | 6 | 6 | 45 | 59 | 9220010 |
| 63 | 7 | 7 | 55 | 72 | 1198880428 |
| 28 | 7 | 6 | 62 | 77 | 11199624108149 |
| 28 | 6 | 6 | 45 | 53 | 18691434 |
| 28 | 7 | 7 | 55 | 65 | 2734283289 |

In these five cases (7) equals1, so the balanced first-value section
is already globally minimizing. Every coefficient cap and contact row
is retained. Dividing primitive content is a further operation whose
binary precision loss is recorded separately.

**Consequence and limit.** The boundary character constructs a genuine
nonzero-value guard. The scalar-lattice optimization proves exact finite
norm statements. Neither yields a cofinal H1 price below the integer
consumer bound. The coefficient cost of even a small chosen image is
addressed by the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/fiber_prices|full fiber calculation]], which retains all
integral completions rather than a single constructed one.

These are author-recorded deductions. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/evidence/_index|exact evidence]] reconstructs the declared full domains and
replays the selected integral lifts independently of lattice-basis choices.
