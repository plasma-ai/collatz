---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/joint_completion
desc: "Full integral joint interpolation retains the complete finite source and pays its coefficient lift."
tags: []
sources: []
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:35:00Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/joint_completion

***

The live construction uses all integral polynomial coefficients jointly,
including denominators that cancel between field-basis rows. It preserves
all three physical source coordinates and the original bank normalization.
The target and conditional consumer are in [[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|the full quotient sketch]].

[[theory/g1_tower/L10554_proportional_gap_finite_joint_completion/_index|L10554 proves full source containment and an explicitly paid uniform lift at a3,h6,D5]].
[[theory/g1_tower/L10555_primitive_polynomial_evaluation_kernel/_index|L10555 identifies the primitive kernel at every degree]] and
[[theory/g1_tower/L10556_normalized_geometric_grid_inverse/_index|L10556 bounds the real full-grid right inverse uniformly]].
[[theory/g1_tower/L10552_proportional_gap_degree_filtered_ideal/_index|L10552 bounds only degree-preserving O[X] combinations of the specified basis]];
the full integral module lies outside that obstruction's hypotheses.
[[theory/g1_tower/L10553_proportional_gap_fixed_multiplier_obstruction/_index|L10553 rules out universal fixed-multiplier escape]].
All claims retain author standing; the cofinal Q55 and fixed-tape targets
remain open.

## Fixed multipliers: A bounded fixed multiplier cannot supply universal escape

Let K5 be the fifteen-dimensional descent space and
W=K5 intersect ker(pi), of dimension fourteen. Multiplication by t^j on
every input window has bounded operator norm in the original weighted
input metric, uniformly in h: its power-basis matrix is a permutation with
entries one or two. It also preserves the three-source kernel. Thus a fixed
multiplier that preserved descent and changed zero pi(A) to nonzero pi(A)
would be a useful, genuinely source-compatible repair of the zero-output
kernel problem. Its admissibility must be checked before using that bound.

The exact answer is

    {c in F : c K5 subset K5}=Q,
    {c in F : c W subset K5}=Q,
    {c in F : c W subset W}=Q.

These are finite rational linear-algebra statements, proved by the explicit
matrix in evidence/util/multiplier_escape.py. For a rational basis A_i of the stated domain,
the equations on c=sum_j c_j t^j are, for e in {3,8,11,15,16},

    sum_j c_j [pi(t^(j+e) A_i)-pi(t^e)pi(t^j A_i)]=0.

Exact row reduction gives rank nineteen and nullspace spanned by 1 in
each case (add pi(c A_i)=0 for the last). The bases of K5 and W are
themselves exact kernels of the five, respectively six, displayed projection
equations, and are checked by matrix multiplication. The exact evidence reconstructs each nullspace and minor. The computation uses only t^20=2 and the fixed pi;
there is no precision truncation, order-h extrapolation or a/eta assumption.
Explicit rank19 minors have determinants 469860614144,
-315746332704768 and 143307487313920, respectively; their row indices
are retained with the generated nullspace bases.

Consequently no fixed finite list of field multipliers can escape W for
every nonzero A in W while preserving descent on its chosen A. For every
nonrational c, the set W intersect c^-1 K5 is a proper rational subspace
of W. Finitely many proper subspaces cannot cover W. Rational multipliers
preserve pi(A)=0. Bounded integral multipliers form a finite list, so the
same conclusion applies to a universal bounded-integral-multiplier repair.
This does NOT exclude multipliers whose cost grows with h, or a bounded
choice on the particular short source values A_h. Their source-dependent
admissibility and coefficient cost remain OPEN.

The obstruction also has actual source representatives, without a useful
norm guarantee. The full original source image spans F^3 over Q. Its
zero-output descended subspace projects surjectively onto W: choose the
two B coordinates to make pi(C)=0. Clearing denominators therefore
realizes every rational direction of W by an actual zero-output source
vector after an integer scaling. The finite-union argument is consequently
not an artifact of replacing the actual A image by a larger rational space.
It still says nothing about which such vectors occur in the useful ball.

The weaker repair requiring both A and t^j A to descend was also tested for
all j=1,...,19. The permitted A spaces have dimensions ten, eleven or
twelve, and the two projected A functionals have rank zero, one or two.
Every such space retains a zero-projection subspace of dimension at least
eight. For j in {5,8,12,15}, BOTH projected A coefficients vanish identically.
For example j=8 forces pi(t^16 A)=2 pi(t^8 A), while original descent gives
pi(t^16 A)=2 pi(A), pi(t^8 A)=2 pi(A), so pi(A)=0. Thus this repair does not
supply the missing nonzero A coefficient by merely imposing both descents.
The conclusion is confined to these fixed-multiplier mechanisms; it is not
a lower bound for all actual zero-output source vectors.

## Full integral module: Replace separate integral lines by the full integral polynomial module

The degree-index obstruction in the directional escape argument concerns O[X]-combinations of the
particular rational field basis E_i. It does not cover every integral
polynomial vector in its F[X]-span. Coefficients in that field basis may
have denominators which cancel in ALL polynomial coefficients together.
Using the full integral coefficient module is therefore a repair outside
the obstruction's hypotheses, with all denominators accounted for globally.

Use the exact graph and the predictable-degree basis of L10549. For D define

    M_D={f in O[X]^3 : deg f<=D,
         f_2(x_k)-c'_k f_1(x_k)-U'_k f_0(x_k)=0 for every grid node k}.

Let J_D={f(beta):f in M_D}. Work in the original physical (A,B0,B1)
coordinates. The source supplier tested is N_D=N intersect J_D, where N
is the ACTUAL full source image, and Y_D=N_D intersect {A in K5}.
No separate line saturation, lost A coordinate, ignored prime or replacement
source norm is permitted.
Here X is the auxiliary interpolation variable. Evaluation at beta
reconstructs a source triple; M remains the original bank, and the
resulting bank polynomials remain affine.

Here is the exact construction in evidence/util/joint_module.py. Predictable degree gives
the F-basis X^j E_i, 0<=j<=D-deg(E_i), for the whole degree-D field module.
Let C be its rational coefficient matrix, after taking all twenty field
multiples; let V_beta be its evaluation matrix. C has independent rows.
If H is a basis for the lattice generated by the columns of C, then

    Gamma={z in Q^n : z C integral}=H^(-transpose) Z^n

(written as row bases in the code). Thus Gamma C is the COMPLETE integral
polynomial coefficient lattice, and Gamma V_beta generates exactly J_D.
Row HNF, retaining its transformations, certifies both evaluation membership
directions and gives explicit integral polynomial witnesses. The intersection
is computed by

    (N intersect J_D)^* = N^*+J_D^*.

Every returned source vector is checked in N and J_D, and its polynomial
witness is evaluated independently at beta to recover the same physical
source vector. For the five-equation descent map D5, exact sequences give

    [Y:Y_D]=[N:N_D]/[D5(N):D5(N_D)].

This retains all primes. The away-2a part is separately the index after
explicit 2a-saturation inside the original N; it is not substituted for the
unlocalized lattice. Covolumes are reported in the inherited quotient
metric by adding log2[Y:Y_D] to log2 covol(Q). Ordinary polynomial witness
bits are reported separately, and are not claimed to be optimal.

At h=6 the graph has ten nodes. D=3 gives at most two field parameters,
so cannot evaluate onto a rank-three source space. D=4 is the first possible
full-rank degree; its whole degree space has five field parameters. This is
the first test, not a larger table of the separately saturated line method.

The test keeps integral coefficients by an exact sequence of congruence
kernels, rather than a large generic Hermite reduction. First row-reduce
the small F-coefficient matrix so its pivot coefficient columns are an
identity matrix. Integral polynomial vectors then have integer parameter
coordinates. For each remaining rational coefficient column, clear its
current denominator d and compute the integer kernel of

    d z0+sum_i v_i z_i=0.

Projecting away z0 gives the complete congruence-preimage lattice, of
index d/gcd(d,v_1,...,v_n). Each index, matrix product and final coefficient
integrality is checked exactly. Lower-triangular integer row reduction
keeps this calculation small. Evaluation uses a unimodular reduction with
both membership directions and explicit polynomial witnesses retained.

The first complete a3 tests give:

| h,D | full-source index | descended index | A two-loss | witness max coefficient bits |
| --- | --- | --- | ---: | ---: |
| 6,4 | 2^75 3^40 | 2^56 3^40 | 3 | 5398 |
| 6,5 | 1 | 1 | 0 | 3934 |

In the first row the exact inherited quotient mean rises from 52.321023
to 54.491905; after explicit 2a-saturation it is again 52.321023.
In the second row N is already contained in J_5 with NO saturation and
NO source loss. Thus the full original source lattice, including its
original A image at every prime, has integral joint degree-five polynomial
witnesses. Their existence and returned coefficient bounds are exact
finite statements. Their large displayed sizes are upper bounds for these
witnesses, not lower bounds for every completion.

This repairs the finite failure of the separate-line basis, whose away-2a
descended log index exceeded twenty-two thousand at this same order.
It does not prove a cofinal source-index bound, coefficient bound, useful
primitive margin or Q55. In particular finite equality N subset J_5 is
not extrapolated to increasing h. The control test and the coefficient
repair below keep those obligations separate.

## Primitive kernel: The evaluation kernel is a primitive linear-factor module

There is an exact new coefficient-lift repair, valid for every odd a in
the retained chart and every degree D:

    ker(ev_beta : M_D -> F^3)=(2X-a) M_(D-1), beta=a/2.

Proof. If an O-coefficient polynomial vanishes at a/2, each of its twenty
integer coordinate polynomials is divisible in Z[X] by the primitive
linear polynomial 2X-a. This is the elementary primitive-polynomial Gauss
lemma; it requires only gcd(2,a)=1, not that O be a unique-factorization
domain. Write f=(2X-a)g with g in O[X]^3. At a graph node x_k, the
nonzero scalar 2x_k-a cancels from its homogeneous graph condition,
so g belongs to M_(D-1). The nodes never equal beta by the independent
2 and a valuations. The converse follows by multiplication. No local
prime is inverted in this argument.

In the ordinary Euclidean polynomial-coefficient norm,

    (a-2)||g|| <= ||(2X-a)g|| <= (a+2)||g||, a>=3.

Expand the square and bound the adjacent-coefficient inner product by
||g||^2. The same calculation applies to all sixty coefficient strings.
On a rank-r sublattice, the covolume ratio lies between (a-2)^r and
(a+2)^r. Thus this kernel introduces O(r), rather than an unpriced
quadratic-exponent, logarithmic volume distortion. If r=O(h), this is O(h).

For a basis b_i of that exact integral kernel put
kappa_poly=(1/2)sum_i ||b_i||. Every source value in J_D has an integer
polynomial preimage of norm at most

    sqrt(norm_of_minimum_real_preimage^2 + kappa_poly^2).

Choose an integer preimage, express its difference from the orthogonal
minimum real preimage in the kernel basis, and round each coefficient.
The minimum real preimage is orthogonal to the kernel. This is a genuine
integer-completion statement, unlike dividing an ordinary norm by an
unaccounted denominator. It still requires a useful bound for the real
preimage and the kernel basis, and the metric here is polynomial coefficient
norm, NOT the original input quotient norm. Neither may silently replace
the other when asserting Q55.

The first finite kernel test computes M_3 and M_4 at a3,h6, forms
(2X-a)M_3, checks its integer coordinates in M_4 and its exact zero
evaluation, and checks primitiveness by the column-lattice index. It then
reduces that actual kernel in coefficient norm and records an exact
covering bound. It passes with ranks forty and one hundred and primitive
index one. The reduced kernel basis log lengths are 190.229322 to
190.788410, giving log2(kappa_poly)<=195.110339. The lower-degree module,
the kernel and the upper-degree module have log covolumes 7498.110889,
7574.746864 and 9341.015257, respectively. The coefficient-metric
evaluation quotient has log covolume 1766.268393. These are exact rational
Gram calculations before the displayed logarithms. They are not the
original weighted source covolume, and are not substituted for it.

The D5 continuation has lower and upper module ranks one hundred and
one hundred sixty, with primitive kernel index one. Its kernel basis
log lengths are 97.846574 to 98.455119, so
log2(kappa_poly)<=104.098975. The lower-module, kernel and upper-module
log covolumes are 9341.015257, 9512.353626 and 10420.393147;
the evaluation quotient in coefficient norm has log covolume 908.039521.

There is also a finite UNIFORM coefficient completion, substantially
cheaper than the returned 3934-bit witnesses. Write H for the matrix of
an integral coefficient basis of M5 and E for its physical evaluation
matrix. The exact minimum-real-lift matrix gives the squared source
operator Gram

    T=(E^T (H H^T)^(-1) E)^(-1).

The normal equations and evaluation identity are checked exactly.
The largest eigenvalue is at most trace(T); its square-root bound has
log2 11.263352. In particular the exact rational inequalities
trace(T)<2^24 and kappa_poly^2<2^210 give, for EVERY v in the original
a3,h6 source N, an integral f in M5 with f(beta)=v and

    ||f|| <= sqrt(2^24 ||v||^2+2^210).

The full N containment from the full integral module construction is essential to this integer statement.
The coefficient and physical-source norms are the fixed power-basis
Euclidean norms. This is one finite order with a rigorously bounded
operator, not an asymptotic coefficient estimate. A final exact trace
comparison to the ORIGINAL source quotient is recorded with the result.

Specifically let S=R L be the physical evaluation of the original rank55
source basis. The exact trace

    trace(G_Q^(-1) S S^T)

bounds the squared quotient-to-physical-source operator norm. Its square
root has log2 775.874791; the retained exact rational certificate checks
the conservative bound 2^777. Combining it with the two exact coefficient
bounds above gives, for EVERY q in the ORIGINAL a3,h6 quotient Q, an
integral degree-five graph polynomial with the SAME physical source and

    ||f|| <= 2^789 ||q||_Q + 2^105.

Every factor, kernel and source image in this finite statement is paid.
The exact rational squared constants, rather than just rounded logs, are
reconstructed and checked by evidence/util/polynomial_kernel.py. This demonstrates a bounded
joint completion in the original source normalization at the tested order;
it supplies no cofinal upper bound for a useful nonzero q or for lambda55.

## Real inverse: A uniform real interpolation right inverse at degree equal to the grid size

The archimedean part of a higher-degree completion has a direct bound.
Let r=h-floor(h/6), let q=t^26/a, beta=a/2, and set

    P_r(X)=product_(k=1-r,...,r)(X-q^(-k)),
    H_r(X)=P_r(X)/P_r(beta).

For every physical source triple v in F^3, H_r(X)v belongs to the FIELD
graph module, has degree 2r, and evaluates at beta to v. It vanishes
at every node, so this assertion keeps the full A correction and does
not need to approximate either theta function. No integer coefficients
are claimed for this normalized product.

Put u=2^(13/10)/a<1. At every embedding sigma of F, |sigma(q)|=u,
and the polynomial coefficient one-norm is bounded by

    sum_j |sigma(H_r,j)|
       <= product_(k=1-r,...,r) (1+u^(-k))/|beta-u^(-k)|.

Every denominator is nonzero. Equality u^(-k)=beta would imply
a^[10(k-1)]=2^[13k-10]; odd-prime valuations force k=1, contradicting
the two-valuation. For positive k the factors are 1+O(u^k); their
tail product converges. For k=-j<0 the factor is

    beta^(-1) (1+u^j)/(1-u^j/beta).

After extracting beta^(-(r-1)), that product also converges. The k=0
factor and finitely many central positive factors are fixed nonzero
constants depending only on a. Consequently there is a constant C_a,
independent of r, such that

    ||H_r||_(ordinary field/polynomial coefficient one-norm)
       <= C_a beta^(-(r-1)).

To pass from embeddings to power-basis coefficients, use the inverse
twenty-point Fourier matrix of the conjugates of t. The factors t^-e
are bounded, and summing the polynomial coefficients first costs only
a fixed field constant, not a degree-dependent loss. Multiplying by v
costs another fixed field-norm constant. Thus the minimum REAL polynomial
preimage at degree 2r has norm at most
C'_a beta^(-(r-1))||v||. This closes the real interpolation cost at that
degree, with no positive quadratic logarithmic rate.

The exact first test normalizes P_r over F, checks evaluation one and all
2r zeros, and measures the complete rational field coefficient one-norm.
No floating theta value is used. Log2 of that norm plus (r-1)log2(beta) is:

| a | r=2 | r=5 | r=10 |
| --- | ---: | ---: | ---: |
| 3 | 13.883183 | 24.854164 | 32.153062 |
| 5 | 5.245944 | 7.182738 | 7.433043 |

The finite numbers do not estimate the limiting constant; the convergent
product proves the uniform statement. At a3 the central grid point near
beta and the slowly converging product can give a large fixed constant.

The precise remaining integral costs at degree 2r are (i) the index of
N intersect J_(2r) inside the ORIGINAL N, and (ii) an affordable basis/
covering bound for (2X-a)M_(2r-1), with any source basis measured in the
ORIGINAL weighted quotient norm when Q55 is asserted. The real right
inverse divides by P_r(beta); its entire arithmetic denominator is left
to these integral membership and completion questions. It is not omitted
from a claimed integer construction. These costs are OPEN cofinally.

## Controls and metric: Controls, source metric and the remaining implication

The a5,h6,D4 control has full index 2^75*5^40*49 and descended index
2^56*5^40*49, with A two-loss three. Its exact quotient mean is
76.703760 before intersection, 79.512702 after, and 76.805845 after
explicit 2a-saturation; its found polynomial coefficient witnesses cost
9236 bits. Thus the a3 away-index equality is not silently generalized
even to this control. The real-inverse and primitive-kernel arguments
do hold for a5, but the original value-height surplus remains negative
as established in the directional escape argument. The integer chart 2^d M=eta mod3 is retained.

Changing eta negates the projected constant coefficient and leaves the
source module and these tests unchanged. This gives no exclusion of
the bounded-depth 3x-1 cycles: they are not this increasing-depth tape,
and the prior real-root control is unchanged. The corresponding 5x+1
constant-depth cycle is likewise outside this family.

For clarity the exact source metric is retained as follows. If Z is the
integer matrix of a basis of N_D in the original physical-source basis L,
and K_D is a saturated basis of the kernel of Z D5, then K_D Z=U_D R,
where R is the fixed saturated rank55 source descent basis. The induced
Gram matrix is exactly

    G_(Q,D)=U_D G_Q U_D^T.

When [N:N_D]=1, Z is unimodular, U_D is unimodular, and this is the
SAME lattice Q in different coordinates. In general its covolume is
covol(Q)*[Y:Y_D]. This proves the mean-log comparisons reported above
without replacing the original norm by polynomial coefficient norm.
Neither the small index nor the real interpolation inverse bounds
lambda55(Q); the position and size of a useful original-source basis
remain part of the completion problem.

Integrality in the closing argument remains that of the directional escape argument: source
outputs have fixed dyadic precision at the same original bank rho; a
single fixed positive integer M must equal that bank at every prefix.
Only a nonzero integer output with a fully paid unbounded value-height
margin would contradict it. No finite interpolation identity supplies
that cofinal margin by itself.


## Remaining link and next test

The finite joint construction repairs the lost source image of separate
line saturation. Its exact kernel permits bounded integer rounding, and
the normalized full-grid polynomial removes the real interpolation cost
at degree2r. Neither fact bounds the successive minima of the original Q.

**[GAP JOINT]** Choose a cofinal degree schedule and prove a sufficiently
small full index[N:N intersect J_D], an affordable kernel covering bound,
and useful source directions in the original weighted Q metric. These are
three separate obligations. In particular N subset J5 at h6 is not a
cofinal containment theorem, and a coefficient estimate in polynomial space
is not Q55. The first exact continuation can compare the full coefficient
modules at increasing h and degree near the smallest full-rank evaluation,
retaining both prime factors2a and every other prime. The proved primitive
kernel and explicit real inverse give separately checkable pieces.

The one-vector directional and local-prime suppliers are open as stated in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/directional_escape|the output escape argument]]. No missing
external theorem has been identified as necessary for this continuation.
The retained source reconstruction, degree, multiplier, kernel and real
inverse tests are run by [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|the exact evidence entry point]].
