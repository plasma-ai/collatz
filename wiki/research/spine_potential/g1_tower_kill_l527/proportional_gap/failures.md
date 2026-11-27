---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/failures
desc: Exact failed shortcuts and finite norm tests delimiting the live rectangular odd-coset construction.
tags: []
sources: []
created: 2026-10-26T23:01:58Z
updated: 2026-10-29T07:33:44Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/failures

***

## Failure points and repairs

| Proposed step | Standing and exact missing input | What remains outside the obstruction |
| --- | --- | --- |
| Unique least assignment in the first tail packet | False: at orders two and three its first two weight columns have ratio 16, and the determinant vanishes. | L3652 replaces assignment uniqueness by a periodic kernel cancellation calculation. |
| Twenty source modes force every auxiliary family to pay the same cost | Unproved: linear independence proves rank only in the displayed exponential source presentation. | Source-sensitive rectangular polynomial combinations. |
| Square-grid sufficient constants yield a positive margin | False at multiplier three: the displayed sufficient cubic constant is negative. | Better actual content or different polynomial families; a negative lower bound is no asymptotic barrier. |
| A change of basis among the same columns improves the primitive polynomial | False: for rational invertible C, det(YC)=det(Y)det(C), so primitive normalization is unchanged up to sign. | Enlarge the column span and combine distinct minors. |
| The full leading Vandermonde always divides every coefficient | False at p=50857=3^10-2^13, already at order two. | A partial source-dependent divisor, or the full integer minor module. |
| A small coefficient-lattice volume gives a short nonvanishing vector | False for the explicit lattice P(1)=0 mod 2^K. | Bound the actual odd evaluation coset, with its source-dependent position. |
| Column translation is a fixed linear operator on monic minor coefficients | False: a six-row witness over F_1009 has rank three before translation and joined rank five. | Use source-augmented relations or the full integer module, without this closure assumption. |
| Homogeneous-kernel compression alone supplies a useful linear polynomial | Its algebra is valid; tested margins through order twelve are negative. No cofinal impossibility is proved. | Preserve the larger minor lattice and its odd character. |

## Exact arithmetic witnesses

At $p=50857$ the order-two leading coefficient is divisible by $p$,
but the primitive constant coefficient is $1107\pmod p$; the full
coefficient content has $p$-order zero. At orders $2,3,4,5,6$, the
pairs (content order, leading-coefficient order) are
$(0,1),(1,3),(2,6),(2,10),(3,15)$. Modulo this prime $\nu=1$,
so the one-row displacement places every row in the span of the
initial row, the constant row, and $(8^{-j})_j$, of dimension at
most three. It need not have dimension one: rows $0,1,4$ and
columns $0,10,20$ at $M=0$ have determinant $39803\pmod p$.

For the shift counterexample use column sets
$(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)$ at order two. The monic
coefficient rows modulo $1009$ before and after adding one to every
column index are

$$
C=\begin{pmatrix}
715&989&1\\59&416&1\\739&855&1\\551&910&1\\243&274&1\\876&658&1
\end{pmatrix},\quad
D=\begin{pmatrix}
551&910&1\\243&274&1\\725&39&1\\876&658&1\\316&523&1\\85&455&1
\end{pmatrix}.
$$

All denominators here are units modulo $1009$.
$\operatorname{rank}C=3$ and $\operatorname{rank}[C\mid D]=5$;
no common coefficient-space operator can give this translation.

The volume countermodel, including its odd coset, is proved in
[[theory/g1_tower/L3653_proportional_gap_odd_coset/_proof|L3653's volume limitation]].

## Finite repairs and their limits

Finite optimality of the period-ten grid is false. At order four the
contiguous-column margin is $218-223=-5$, while the step-ten margin
is $2091-2256=-165$. At order twelve the respective margins are
$-319$ and $-4910$. These do not decide a universal asymptotic
optimization over grids.

One extra column with all its maximal minors gives negative worst
reduced-basis margins $-48,-156,-330,-506,-1051$ at orders
$3,4,5,6,8$ for the step-ten grid. The polynomial gcd is one;
lack of a common-root test is not the finite obstruction. Fractional
gauges $\det(\nu^{tij}(M+u_{i+10j}))$, with full quadratic-field
norm when needed, give normalized margins
$-4959,-3171,-1471,-3267,-3839$ at order eight for
$t=-1,1/2,1,3/2,2$. These are finite failures, not cofinal barriers.

For an explicit linear compression, normalize the homogeneous matrix
to $A_{ij}=\nu^{ij}$ and use coefficient columns of
$z^t\prod_{i=0}^{n-1}(z-\nu^i)$ in its kernel. Taking $n-1$ such
columns and one original column gives a polynomial of degree at most
one. Testing original columns $0,n-1,n,2n-1$ gives best margins
$-2236,-6475,-26051,-66610,-135835,-241349$ at
$n=3,4,6,8,10,12$. The compression is exact but supplies no useful
norm bound at these orders.

The larger sampled minor module behaves differently. Take the $n+1$
consecutive windows in $\{0,\ldots,2n-1\}$ and $8n$ subsets
from a uniform deterministic sample with seed $1000+n$, removing
duplicates. Align by the proved minimum $T_J$, compute integer HNF,
then an LLL basis, and divide complete contents. Direct packet
valuation and bank evaluation identify odd-coset members:

| n | Generators | K | First-packet extra | Next-packet gap | Selected primitive V | H=bit_length(norm) | V-H |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 30 | 12066 | 1 | 12 | 12063 | 5739 | 6324 |
| 6 | 54 | 39384 | 3 | 13 | 39385 | 18513 | 20872 |
| 8 | 73 | 91594 | 4 | 14 | 91597 | 43941 | 47656 |
| 10 | 91 | 176722 | 7 | 15 | 176728 | 88081 | 88647 |
| 12 | 109 | 302792 | 7 | 16 | 302799 | 151986 | 150813 |

The entire sampled lattice is a sublattice of the full minor lattice.
These rows establish finite witnesses only, and the displayed orders
are not the cofinal multiples of twenty in L3654. The constructive
evidence rebuilds the generators and checks the lattice transformations;
it does not accept stored success output as evidence. Exact LLL
vectors can vary with the installed reduction implementation; the
checked mathematical properties are membership, primitive content,
nonzero bank value, and positive certified margin.

## Controls and next link

The kernel certificate covers every odd multiplier class modulo $256$,
including three and five. Both signs are kept in the normalization;
changing sign preserves contents and norms after $M\mapsto-M$.
The constant-depth $3x-1$ and $5x+1$ cyclic charts are checked with
their actual integer states and vanish at their cyclic banks. A result
for the specified increasing depths would not exclude those cycles.

The live task is a source-dependent bound for the minimum norm in the
specific odd coset. The exact valuation theorem removes a nonvanishing
obligation, but not this norm obligation. The positive finite tests
justify continuing that construction; neither a volume argument nor
an assumed low-dimensional shift closure repairs it by itself.


## Centered and module obstructions

| Proposed step | Exact failure point | Remaining repair |
| --- | --- | --- |
| Taylor profile and lattice index determine the odd-coset minimum | False by L3655's two lattice families, even at pure power-of-two index. | Use the source-dependent orientation of the actual module. |
| The Taylor envelope always depends only on the evaluation precision | False for profile (0,4,0) at zero versus two. | Use maximum jet precision or prove the needed profile monotonicity. |
| One centered least packet supplies the full extra valuation | False at n=12,s=-36, where that packet has order 617 and the raw determinant has order 616. | Use L3656's integer nonvanishing with the proved tropical lower bound. |
| Smaller formal degree over Q[a] preserves dyadic approximation | False for the displayed linear remainders of valuation zero. | Restrict row operations by dyadic integrality and track the evaluation character. |
| The retained centered norm and content estimates supply a positive rate | False for their displayed coefficient: L3658 proves it below -3/2 everywhere. | Extra content or structured combinations; the actual primitive margin is not bounded above. |

The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/source_module|finite repairs and live source-module construction]]
include all derivative orders, partial homogeneous borders, two-spacing
grids, and reductions across centers. Their exact domains and limits
matter: negative finite tests do not prove a cofinal obstruction.


## Weighted descent, index and transport qualifications

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/weighted_repairs|weighted repair account]]
gives the exact scope of the negative unweighted price, the centered
single-congruence counterexamples, and the combined-source interpolation
formula. Negative sufficient prices do not bound every input or image.
[[theory/g1_tower/L3668_proportional_gap_weighted_escape/_index|The diagonal lattice countermodel]]
shows that a large bad-lattice index and an ordinary O(h)-height connection
do not imply the needed basis deficit. The
[[theory/g1_tower/L3669_proportional_gap_source_connection/_index|exact source connection]]
also proves that transport of one input preserves its primitive affine
polynomial. These failures leave ordinary reduction after saturation as the
live step; finite Gram separation and all-order local source arithmetic
supply its first tests, not its cofinal conclusion.

## Complete-index and projective qualifications

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/source_index|source-ideal analysis]]
proves a useful complete index upper bound, with full local
multiplicities. Its Wronskian norm counterexamples refute only the
claim that every individual Wronskian's prime support is contained
in the full-source collision product. They leave the common-supplier
upper certificate intact.

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/projective_image|odd-saturated image]]
has exact integral odd lifts and full primitive content cancellation.
The old ternary bad lattice has the same odd saturation, so its
fixed-modulus counting argument cannot be retained. An independent
pair replaces it. Bounded dyadic excess alone does not control its
second minimum: $2\langle(1,-M),(0,2^{K-1})\rangle$ is an exact
integer-root countermodel with index $2^{K+1}$ and bounded paid pair
margin. The actual source requires an ordinary estimate, equivalent
in this formulation to its compatible bank's irrationality.

The odd-place norm proof does not transfer directly to two, where
$q$ is not a unit. A quadratic monomial weight cancels the transform
but is not multiplicative, defeating that root-factor proof. Neither
failure rules out another dyadic source argument.

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/real_slope|real-tail certificate]]
does not provide a universal input slope bound: adding null-lattice
vectors makes the input arbitrarily large without changing its output.
Minimum representatives are the specific unproved repair. The
product-formula lower bound applies only when $A=0,C\ne0$ in the
field, not to every projected-null input.

## Joint completion and directional qualifications

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/directional_escape|The raw output and direction tests]]
show that its A-content has positive quadratic logarithmic rate, that a
content-only strip spends the entire precision budget, and that separate
Bohr inequalities differ from the true square-sum lift condition. Reducing
an output pencil or a few full-dual basis vectors does not enumerate all
short dual-cone vectors. Local-prime escape survives finite first tests.

[[theory/g1_tower/L10552_proportional_gap_degree_filtered_ideal/_index|The degree-filtered residual-ideal obstruction]]
forces degree increases for bounded-index generators inside the specified
O[X]-basis. The full integral polynomial module is outside its hypotheses:
field-basis denominators may cancel jointly in all coefficients.
[[theory/g1_tower/L10554_proportional_gap_finite_joint_completion/_index|The exact degree-five finite repair]]
restores all source coordinates without localization. It does not prove a
cofinal source-index, covering or original quotient-shape estimate.

[[theory/g1_tower/L10553_proportional_gap_fixed_multiplier_obstruction/_index|No finite fixed multiplier pool escapes every zero-projection descent value]].
That statement does not cover a bounded pool only for particular short
source values, or multipliers whose cost grows with the order.

## Fixed-input completion and scalar-preserving repair

[[theory/g1_tower/L10564_proportional_gap_formal_scalar_image/_index|The actual scalar-deformation counterspace]]
refutes nonzero-input-to-nonzero-output inference: at h6, degree14 has
63 rational dimensions of nonzero evaluated inputs with zero scalar outputs.
Formal image saturation and finite Padé normality supply no integral price.

[[theory/g1_tower/L10565_proportional_gap_integral_evaluation_fibers/_index|The intrinsic fixed-input lower bound]]
shows that each of the two held h12 input lines needs coefficient maximum
at least 2^993 at degree four. This bound is on input lines, not scalar lines.
[[theory/g1_tower/L10566_proportional_gap_scalar_preserving_lifts/_index|The scalar-preserving repair]]
changes the inputs and produces 555/554-bit polynomial lifts with the same
primitive scalar directions up to sign. Their full new prices are recorded
in [[research/spine_potential/g1_tower_kill_l527/proportional_gap/scalar_fibers|the repaired sketch]].
The remaining joint cofinal degree-height-two-output supplier is unknown;
these finite failures do not close it.
