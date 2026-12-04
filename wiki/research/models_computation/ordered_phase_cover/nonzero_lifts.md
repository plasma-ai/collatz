---
name: research/models_computation/ordered_phase_cover/nonzero_lifts
desc: "Exact endpoint lifting, signed spatial separation, retained nonzero filters and the unresolved cost of correlated integer combinations."
tags: []
sources: []
created: 2026-10-29T04:22:44Z
updated: 2026-10-29T04:22:44Z
---

# research/models_computation/ordered_phase_cover/nonzero_lifts

***

## Exact object and consumer

Retain one complete native word a_i, r, A=sum a_i, D=2^A-3^r and
every cyclic numerator C_i. At coprime (r,A), put q_j=Aj mod r,
k_(q_j)=floor(jA/r)-sum_(i<j)a_i and P_q=2^(-k_q).
Clear the exact dyadics by s=2^(max k+1), and define

    E_(j,p)=s[Y^(q_j)](P Y^p),
    G_p=sum_(j=L)^(r-1) E_(j,p)3^(r-1-j)2^(floor(jA/r)-floor(LA/r)),
    N_W(Q)=sum_p G_p Q_p.

The padding is fixed, so N_W is one linear functional. All C_i and the
full original conductor remain in the congruence. Ordinary unit closure
D|C_0 implies D|N_W when E_W Q=0. A nonzero compression of magnitude
below D, possibly after removing only native radix factors, excludes that
source. No filtered vector is declared an ordinary unit cycle.

The [[theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers/_index|nonzero
size consumer]] removes any need to impose Green sign. A unique smallest
native-prime valuation is another sufficient nonvanishing certificate.
Its qualified Rhin bound is |N|/D<4184 B r^(143/10)/3^L for band
clearing four and B=||Q||_1. The linear cost B<=r with L=10*bit_length(r)
suffices at r>=2^25; B<=512 suffices at r>=2^15. Even B<=2^L would
suffice with L=26*bit_length(r) at r>=2^16. None of these cost/existence
conditions is proved uniformly.

## Feasibility of a prescribed endpoint

The [[theory/models_computation/ordered_phase_cover/L11010_exact_window_images/_index|exact
window image theorem]] proves that any at most r-t consecutive band rows,
t=A-r, have precisely their independent row-divisibility image. Thus one
can cancel a window and prescribe its preceding endpoint to its row gcd,
which is 1, 2 or 4. The entire mod-three invertibility premise is false
at rational 19/5, but the local rank statement survives at every odd prime.
A triangular two-adic normalization completes the integer image proof.

The nested version cancels the window and a suffix of d times, prescribing
the next endpoint to a 3-adic unit when L+d<r-t. It forces v_3(N_W)=d.
This supplies linearly many possible depths algebraically. It does not
bound the norm of the lifting vector, and sum Q=0 is an extra condition.

Exact images are checked on all 1958 permitted band profiles with
3<=r<=15 and k=r-t consecutive rows. The balanced endpoint increment
also passes modulo three in that sample, without a universal theorem.
Direct Hermite forms establish independent row divisibility on both
mandatory 306-phase words at L=40, and the dense band at L=40 and 90.
The arbitrary-height two-adic lemma alone does not imply this at every
odd prime for every wide word.

## Retained actual filters

All vectors are retained as mathematical inputs in
`evidence/assets/endpoint_filters.json`. Each source is a complete word,
or an exact minimum rotation of a retained long word. Every vector is
replayed using the source's full C_i, D, row matrix and compression.
The following endpoint values are exact, not residues alone.

| Source | Window L | Endpoint | Unrestricted lift norm | Balanced lift norm | Balanced maximum coefficient |
| --- | ---: | ---: | ---: | ---: | ---: |
| r17,A27,J={2,4,7} | 8 | 2 | 7 | 6 | 2 |
| Dense band306,A485 | 40 | 1 | 48 | 34 | 1 |
| Full wide word | 40 | 2 | 9968 | 12858 | 451 |
| Full prime word | 40 | 1 | 3488 | 3692 | 119 |
| Same dense band | 90 | 1 | 286 | 322 | 9 |

All ten have 0<|N_W|<D even before radix reduction. The balanced
40-time dense vector has coefficients in {-1,0,1}, sum zero and norm
34, giving an actual restricted-class nonzero filter. The balanced
90-time endpoint-one vector is outside that class and exceeds norm r;
neither observation is a lower bound for other vectors.

A homogeneous full-column embedding with the sum row also gives a dense
90-time vector of norm 294, maximum coefficient eight and endpoint -20.
It is within the linear budget and its compression is nonzero. Prescribing
endpoint one is a stronger request than obtaining any endpoint unit.
Corresponding balanced norms at r17, dense L40, wide and prime are
6,42,7804,1698, all with strict original-D certificates.

Nested endpoint-unit tests give the following norms. They are found
values, never claimed minima.

| Source | L | Cancelled suffix lengths | Norms |
| --- | ---: | --- | --- |
| r17 | 8 | 0,1,2,4 | 6,6,10,17 |
| Dense306 | 40 | 0,1,4,12 | 22,28,28,42 |
| Wide word | 40 | 0,1,4,12 | 117559,185247,385513,2464933 |
| Prime word | 40 | 0,1,4,12 | 11566,16166,35601,140445 |
| Dense306 | 90 | 0,4 | 227,298 |

Every vector passes the specified valuation and full-D size tests. The
last one cancels 94 consecutive cyclic times with norm below 306.
These are rational profiles. Their success does not prove existence
for a hypothetical ordinary source or a bound independent of height.

Discovery embeds the integer variables and heavily weighted constraint
coordinates in an integer lattice. Only rows with exactly zero residual
coordinates are accepted. For a prescribed endpoint g, an auxiliary
coordinate t has constraint E_endpoint Q-g t=0; only t=1 or -1
is accepted and the sign is normalized. Approximate optimization and
lattice reduction are discovery tools; neither supplies a minimum norm
or an infeasibility certificate. The replay uses only the retained Q.

## Why rank alone cannot supply cost

[[theory/models_computation/ordered_phase_cover/L11011_bounded_entry_lift_costs/_index|The
critical summation cascade]] has entries in {1,2,4}, exactly independent
row-gcd images and smallest endpoint two, yet every endpoint-unit lift
has norm at least 2*3^(L-1). Extra slack columns produce many short
zero-endpoint vectors without making a unit-endpoint vector cheaper.
This is a precise failure of an inference from lattice index or counts
alone. It is not a realized twisted phase matrix.

The [[theory/models_computation/ordered_phase_cover/L11012_signed_spatial_separation/_index|actual
balanced band equations]] have more structure. With a common J and
sum Q=0, every negative coefficient in spatial row q is at least
r-max J columns to the right of every positive coefficient. A path of
literal amplification steps has at most three edges. The first tests
have longest paths one at r17 and two at dense306 and the random band
profiles. Thus the long critical cascade cannot be embedded by simply
selecting actual rows and columns.

The missing step is a bound on the cost of integer combinations in these
same correlated rows. Row operations may alter the separation; purely
nonnegative subset-sum rows can impose additional constraints. Bounded
depth of the original-row graph alone is not an elimination theorem.
This is a first-tested repair within the ordered-cover construction,
with the precise unproved input visible.

The single-layer sign statement fails on both mandatory wide words:
at q=179,p=1 the balanced coefficient is -4063232 and -131064,
respectively, even though p<=q. Their complete several-level data must
remain; the band distinction cannot be extrapolated by forgetting heights.

## Restricted collisions and valuation ladders

[[theory/models_computation/ordered_phase_cover/L11013_short_collision_fibers/_index|Fixed-cardinality
counting]] produces a nonzero balanced signed vector of norm at most
512 cancelling the logarithmic window at r>=2^15. Under original
ordinary closure every such vector has compression zero. This necessary
condition is not a contradiction: one still needs a nonzero member of
the same restricted class, or a valid ordinary descent from the entire
zero family. The exact r17 test keeps (window,cardinality,compression)
jointly for all 131072 subsets and finds no zero restricted collision.

A disjoint family of pair differences with distinct valuations at one
prime has distinct compression subset sums. A mixed-prime version is
also rigorous: order the rungs so each new one has v_2 smaller than all
earlier rungs or v_3 smaller than all earlier rungs. In any nonempty
signed combination, its last selected rung is the unique minimum at
the corresponding prime, so the combination is nonzero. The retained
mixed families have 8,32,32,25 rungs on r17, dense306, wide and prime.
Their first up-to-18-rung compression subset sums are independently
enumerated and injective. None meets the coarse window-count criterion.

Correct distinct valuation counts for all exact G differences are:

| Source | Distinct v_2 | Distinct v_3 |
| --- | ---: | ---: |
| r17 | 9 | 8 |
| Dense306 | 27 | 19 |
| Wide word | 31 | 14 |
| Prime word | 24 | 11 |
| Random band128 | 22 | 15 |
| Random band256 | 30 | 22 |
| Random band512 | 31 | 22 |

Four is not a valid common denominator at arbitrary heights. Integer
right-shifting four clips positive coefficients with level plus seam
greater than two. It loses 85759 of 93636 entries in the wide word and
90172 in the prime word. The exact clearings are 2^23 and 2^18;
valuation counts based on clipped coefficients are invalid. The retained
checker uses exact powers and tests every full column congruence.
Successful signed filters from selected valuation ladders on the three
random profiles are retained, but their windows are 2*bit_length(r),
not the required factor-ten windows.

## Fiber structure and the inverse-concentration limitation

Under ordinary closure, on a family of l1 diameter at most r, equality
of window values forces equality of compression by the strict size
bound. On the full binary cube there are at most (4r+1)^L compression
subset sums. L11013 proves directly that this puts all G_p in a possibly
nonproper progression with coefficient bounds one and rank at most
L log_2(4r+1). A larger dissociated subset of the actual G_p would
contradict this, but its existence is unproved.

The fixed-exponent hypothesis in Nguyen and Vu, Theorem 2.1, p.6 of
the [author manuscript](https://people.math.osu.edu/nguyen.1261/cikk/optimalILO-final.pdf),
Advances in Mathematics 226 (2011), 5298--5319,
[DOI](https://doi.org/10.1016/j.aim.2011.01.005), is not a uniform
variable-exponent theorem. It assumes concentration at least n^(-C)
for fixed C, with constants depending on C. Here the putative exponent
grows like L, so substitution does not supply the needed uniform bound.
The statement was read, not its whole proof; it is not a proof premise.
The [[../library/nguyen_vu_2011_optimal_inverse_littlewood_offord/_index|source
record]] is a prospective connection, not grounding for an exclusion.

Marginal counts lose relevant correlation. At r17 there are 118914
compression subset sums and 124504 window sums, yet the joint fiber has
a nonzero signed collision. On the first 18 columns of each 306-phase
profile both marginal counts are 262144. None passes the sufficient
test of more compression sums than window sums. This does not prove
fiber constancy or refute more precise joint arguments.

## Full remaining scope

The target remains every nonterminal positive ordinary 3x+1 cycle.
Smaller periods, arbitrary heights, nonidentity actual order, noncoprime
coordinates and an ordinary unit-cycle descent remain open. The coupled
noncoprime identities give residues modulo D, not an already bounded
scalar compression; a residue has no intrinsic v_3 since adding D
changes it. Valuation nonvanishing cannot replace that missing input.

All native controls remain intact. Exact image and valuation algebra
alone are map-independent. Positive 3x+1 enters the band construction,
the original ordinary input, D>0 and its size estimate. The published
Rhin premise remains claims checked, proof not verified. Full Collatz
implies the cycle target, while the converse still requires divergence
exclusion; the source and implication are specified in the complete
sketch. No different recognized open-problem implication is known.
