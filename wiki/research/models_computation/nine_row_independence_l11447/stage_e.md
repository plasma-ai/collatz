---
name: research/models_computation/nine_row_independence_l11447/stage_e
title: A sharp local rank bound and shorter spacing thresholds
desc: "Local rank certificates and spacing bounds for small row supports."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# A sharp local rank bound and shorter spacing thresholds

[[research/models_computation/nine_row_independence_l11447/_index|..]]

***

This note addresses only [[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|L11447]]. The local theorem below is self-contained with finite integer certificates. The spacing application uses notes C and D, included on this research page. No Lean verification, external review or priority claim.

## 1. Results

Let p > 3 be prime, q = 8/9 in the field, and R the order of q. Throughout assume R > 2n.

**Local theorem.** On any five distinct rows and any four consecutive columns of the cutoff-two matrix, the rank is at least three. Both dimensions are sharp for this conclusion. The proof does not require the strict bit condition.

**Application.** In the spacing theorem of [[research/models_computation/nine_row_independence_l11447/stage_d|stage D]], the following sufficient thresholds replace the previous ones. They concern a relation using exactly s rows with nonzero coefficients. The threshold is the matrix row count n, not a bound on p or on a Collatz starting integer.

| s | Previous n | New n |
|---:|---:|---:|
| 5 | 165,162,097 | 3,485,606 |
| 6 | 27 digits | 414,775,490,726,937,308 |
| 7 | 87 digits | 57 digits |
| 8 | 300 digits | 198 digits |
| 9 | 1,066 digits | 709 digits |
| 10 | 4,003 digits | 2,678 digits |

For example, at n ≥ 3,485,606 a five-row dependence containing two neighbours is impossible. The new n for five rows is about 47.4 times smaller. No claim of optimality is made for these thresholds. The full assertion of L11447 would require rank n on the entire rectangle. A local lower bound of three and a restriction on possible supports leave that question open.

## 2. Coordinates and four-column geometry

The original entry at row i and column k is q^U(i−k), where U(h) = h(h−1)/2 + C_h − C₀, C_{h+1}−C_h = ε_h is binary, 1 ≤ i ≤ n and 2 ≤ k ≤ 2n. Reverse the columns and use zero-based indices j,t. Put x_t = ε_{1−2n+t}. Up to invertible row and column scaling the entries are a_{j+t} where

    a₀ = 1,     a_{l+1}/a_l = q^(l+x_l).

Indeed the removed factors are constant times a geometric progression in j+t. For two rows at distance h, the change in the ratio of their entries over d steps is q^E, with

    E = dh + sum_{l=0}^{d−1} (x_{t+j+h+l} − x_{t+j+l}),
    |E−dh| ≤ min(d,h).

The bound follows by cancellation in overlapping sums. For d ≥ 2 the exponent is positive. For d = 1 it can vanish only for neighbours at a 10 drop. Successive drops cannot occur on the same neighbouring pair. This shared-bit constraint makes any two rows independent on three consecutive columns.

Suppose a five-row, four-column counterexample to the local theorem exists. Its rank is exactly two. Any two columns here are independent. For consecutive columns the outer gap of at least four suffices. For distance d = 2 or 3 proportionality would force the four successive row gaps to contribute positive multiples of R whose sum is at most dn < 4R. Likewise every two rows are independent by the preceding paragraph, so the projections of the column plane onto any two selected rows are injective.

Divide each row by its first entry and absorb common step factors in column scalings. Each row now reads

    (1, A, AB, ABC),   A = q^(j+x),   B = q^(j+y),   C = q^(j+z),

where x,y,z are three consecutive bits starting at the appropriate shift of row j. The five A values are distinct, as are the five B values and the five C values, by the two-coordinate projections. The first three and last three columns each have rank two. Hence

    AB = α A + β,       BC = γ B + δ,

with the same coefficients in all five rows. All four coefficients are nonzero by pair independence of the columns. Thus B = α+β/A and C = γ+δ/B. For any fixed ratio B/A or C/B, a nonzero quadratic equation limits its occurrence to two rows. The same holds for C/A, since C = γ+δ A/(α A+β) and the quadratic obtained by setting C = λ A has nonzero leading coefficient λα for λ ≠ 0.

## 3. Reduction to six paths

Write r = B/A = q^(y−x), s = C/B = q^(z−y) in this section only. Each of r, s, rs has three possible values, with at most two occurrences of any value. Put

    b = B/α,    D = β/α²,    F = δ/α²,    L = γ/α.

The two equations become

    b²−b = D r,         s b²−L b = F.                              (1)

Here D,F,L are shared by all rows. If two rows have equal r, their distinct b values sum to 1. For equal s the sum is L/s. A repeated pair (r,s) forces L = s.

Enumerate the 792 multisets of five triples from eight binary triples. Filter by the three multiplicity bounds. Twelve multisets remain. Six have two repeated pairs with different s, which is impossible. The other six each omit one vertex from the following cyclic list of exponent pairs (log_q r, log_q s), where these logs just name the exponents −1, 0, 1.

    (0,1), (−1,1), (−1,0), (1,0), (1,−1), (0,−1).

Removing one vertex leaves a path of five. Adjacent vertices share r or s. Both certificate programs check the finite pattern reduction. They deliberately allow unrelated row bits once the pair-independence step has been established.

## 4. Integer certificates for the local theorem

Start at one end of a path with b₀ = Z. Each next b is 1 minus the preceding one for an r match, or L/s minus the preceding one for an s match. Thus all five b values are affine in Z,L. Eliminate D,F using the first row of (1). Take the remaining quadratic constraints and also multiply each by Z and by L. After clearing denominators supported on 2 and 3, the coefficient matrix has ten columns indexed by monomials of degree at most three. A solution mod p gives a nonzero kernel vector since the constant monomial is 1. Thus p divides every ten-row determinant.

The first program, hex.py, forms the polynomials explicitly, removes redundant rows, and uses fraction-free elimination on all maximal minors. The second, check_hex.py, traverses the paths from another endpoint convention, evaluates the two quantities (b²−b)/r and sb²−Lb, interpolates their differences, and uses Euclidean row operations to compute the index. Both give the following gcds away from 2 and 3.

| Omitted vertex, zero-based in the displayed list | Gcd |
|---|---:|
| 0, 1, 4, 5 | 140617 |
| 2, 3 | 2390489 = 17 × 140617 |

At p = 17 the order is 2. At the prime p = 140617 the order is **868**, so simply discarding this prime as small would be invalid. Here we return to the original power constraints.

**First exclusion.** Row reduction modulo 140617 determines Z and L uniquely for each path, with L = 649 and respective Z values 123744, 16874, 124392, 16226, 140592, 26 in omitted-vertex order, starting at the vertex after the omission. In every case at least one b_i/b₀ lies outside the 868 powers of q. Yet b_i/b₀ = B_i/B₀ must be such a power.

**Independent exclusion.** Among five rows some two share r. Their b values sum to 1 and have ratio u in the group generated by q. They are distinct and nonzero, so u ≠ ±1. Loop over these u and the three possible r values. Then b = 1/(1+u) fixes D = (b²−b)/r. Among the 868 values in the coset b⟨q⟩, count those satisfying the first equation of (1) for any of the three r choices. The maximum is four. Five distinct b values are required. This finishes the local theorem without assuming the polynomial systems themselves have no solutions.

### Sharpness

Unspecified chronological bits are zero. Row numbers below are zero-based after normalization. The first columns in reversed order correspond to original k starting at 2n and decreasing.

| n | p | R | Rows | Bit blocks beginning at those rows | Local rank |
|---:|---:|---:|---|---|---|
| 12 | 43 | 42 | 0, 3, 8, 11 | 011, 101, 010, 001 | 2 on four columns |
| 14 | 37 | 36 | 0, 3, 5, 11, 13 | 01, 10, 00, 11, 10 | 2 on three columns |

Both windows are strict and their full matrices have rank n. In the second example the five rows permit only eight different fourth-column extensions since some of their bits overlap. All eight give rank three. The examples refute reducing either dimension of the local theorem.

## 5. Rank-three intervals need only 117 columns

This section and the next use the three-row theorem of [[research/models_computation/nine_row_independence_l11447/stage_c|stage C]]. On any nine consecutive columns every three rows are independent. The proof of that input is separate from Sections 2–4.

Suppose the selected s ≥ 5 rows have column rank three on 117 consecutive columns. Project onto any five of them. This retains the rank and is injective on the full column span by [[research/models_computation/nine_row_independence_l11447/stage_c|stage C]]. Write W for the projected three-dimensional space. Every nonzero vector in W has at most two zero coordinates.

A step is multiplication up to a common factor by a diagonal matrix A with entries q^(j+x_j) on these five rows, using the current shifted bits. There are at most 31 letters A modulo scalar multiplication. A current column belongs to

    P_A = W ∩ A⁻¹W.

Every eigenvalue of A has at most two positions, since the exponents lie between 0 and n and j is distinct. Thus W contains no eigenvector of A. In particular P_A cannot have dimension three. A letter that occurs either determines its starting projective point (dimension one), or has dimension two. Call the latter exceptional.

**At most four exceptional letters.** For such a letter P_A and A P_A are planes in W. Choose a nonzero vector Av in their intersection with v in P_A. The vectors v, Av, A²v belong to W. They form a basis, since dependence would produce a nonzero invariant subspace inside W and therefore an eigenvector of the split diagonal operator. Hence v has every coordinate nonzero and the five diagonal entries a_i of A are distinct, since projections onto any three rows have rank three.

For another exceptional B the same description of W holds with a starting vector w and entries b_i. Write w, Bw, B²w in the first basis using polynomials P₀,P₁,P₂ of degree at most two. Then

    w_i b_i^h = v_i P_h(a_i)    for h = 0,1,2.

The polynomial P₀P₂−P₁² has degree at most four and five distinct roots, hence vanishes identically. Write P₁/P₀ = M/N in lowest terms. The identity implies P₀ = J N², P₁ = J MN, P₂ = J M² with polynomial J. Consequently M,N have degree at most one and their ratio is nonconstant. Thus b_i is a fractional linear function of a_i. For distinct projective letters the equation b_i = λ a_i holds on at most two coordinates, since otherwise the fractional linear function would be multiplication by λ.

In terms of raw bit masks, each difference −1,0,1 between two exceptional masks occurs at most twice. Checking the 32 five-bit masks gives maximum pairwise compatible family size four. This tiny enumeration is in hex.py. The two constant masks represent the same projective letter, and choosing either representative does not weaken the bound.

**Counting.** Suppose the 116 step starts all have distinct projective columns. With e exceptional letters there are at most O = 31−e ordinary occurrences. Split exceptional occurrences into at most O+1 runs. Call two successive steps good if the corresponding three columns are independent. Two consecutive pairs cannot both be bad, since their common two columns are independent and the four columns would have rank two, contrary to Section 2–4.

A good pair of exceptional letters can occur only once. Indeed project onto four of the five coordinates. The resulting rank-three space has a fixed relation with all four coefficients nonzero. A good pair determines the three columns up to individual column factors and the diagonal of their starting entries. The left null line of that normalized triple determines the starting entries up to common scaling by dividing by the fixed relation, as in [[research/models_computation/nine_row_independence_l11447/stage_c|stage C]]. Projection is injective, so the full starting projective point is determined.

There are therefore at most e² good pairs within runs. A run with g good pairs has length at most 2g+2. The total number of steps is at most

    O + 2e² + 2(O+1) ≤ 3(31−e) + 2e² + 2 ≤ 115.

This contradicts 116 steps. The repeated projective column lifts to all the selected rows, at a positive lag at most 115. The diagonal change on the entire support is then scalar.

## 6. Applying this to every fixed support size

We retain [[research/models_computation/nine_row_independence_l11447/stage_d|stage D]]'s conclusion. For a relation with exactly s ≥ 5 nonzero row coefficients and 2n−1 ≥ T_{s−1}, there is a partition of the s positions into groups of at least four and one integer 7 ≤ d ≤ D_{s−1}. For every gap h between positions in the same group, some positive integer b satisfies

    |d h − b R| ≤ min(d,h).

Thus h ≥ R/(D_{s−1}+1). The thresholds are given exactly below. [[research/models_computation/nine_row_independence_l11447/stage_d|stage D]] handles s = 4 separately.

Use T₂ = 4, T₃ = 117, D₃ = 115, H₂ = 2, H₃ = 450. For k = 4,…,s−1 put

    a_k = 2^min(s,2k−2) − 1
    N_k = a_k^(k−1) product_{r=2}^{k−2} H_r
    T_k = (N_k+1) T_{k−1},     D_k = T_k − k.

Where H_k is needed, set

    G = T_k − k
    K_k = a_k^(k−1) product_{r=2}^{k−1} H_r
    H_k = min(G^k, max(max(0,9−k)^k, K_k G^(k−2))).

The sufficient n is ceil((T_{s−1}+1)/2). For s = 5 one gets N₄ = 59,582, T₄ = 6,971,211 and D₄ = 6,971,207. All five rows must lie in the same group.

### Basis counts

Here are the details behind the updated recurrence. Choose the least k ≥ 3 for which there is a T_k-column interval of rank at most k on the support. One exists by dependence and the length hypothesis. Its rank is exactly k. For every smaller r ≥ 2 every T_r-column subinterval has rank at least r+1, using the local theorem at r = 2. Section 5 handles k = 3.

We use the coordinate selection of [[research/models_computation/nine_row_independence_l11447/stage_d|stage D]], Section 2. For a rank-k space in which every three coordinate functionals are independent and more than k coordinates are available, choose k anchor coordinates and at most k−2 further ones joining the anchors that occur together in expressions for non-anchor coordinates. Projection is injective. Two column bases that agree up to column scalings and a diagonal change on the chosen coordinates force that diagonal to extend to an automorphism of the space. Its entries are constant on each connected class of anchors and their dependent coordinates. There are at most k−2 classes because at least one expression uses at least three anchors. At least k+1 coordinates are retained.

For k ≥ 4 partition the chosen interval into N_k+1 blocks of length T_{k−1}, each of rank k. In each shortest rank-k stretch inside a block both endpoints are essential. The first three columns are independent. Record the first two step patterns on the retained coordinates, at cost a_k². Beginning at the second column, use the second and third columns as pivots and then take the first successive column outside the growing span until the final endpoint. This yields k−1 pivots in addition to the first column. These descriptions are projective, with the entries of the initial column scaled individually to one.

At current rank r, suppose the next pivot is g steps beyond the previous pivot. There are at least r+g−1 columns in the prefix of rank r, so g ≤ G_r = T_r−r. The bound H_r counts possible **points just before the exit**, given the earlier scaled pivots. One further step costs at most a_k and gives the new pivot. For clarity, only the projective point before the exit is required. The exact delay need not be known if different delays give the same point. Common time-dependent factors in each step drop out. The same argument holds in reverse with inverse step multipliers.

- **Direct bound.** Choose r coordinates determining the current span. On them the ratios from the last pivot to the point before the exit are, apart from a common multiplier, powers with exponents (g−1)j plus a bit sum from 0 to g−1, or their negatives in reverse. Subtract the smallest sum. At a given g there are at most g^r−(g−1)^r possibilities, totaling G_r^r. This also holds on any smaller set of coordinates when only ratios on that set are requested.
- **Rank two.** Here g ≤ 2. For a wait in the plane, any two possible successor vectors still in the plane have coordinatewise ratios in a common multiple of {1,q,1/q}. At least four coordinates are available, so a ratio repeats. Any two coordinates determine the plane because a wait means it contains three consecutive columns. The successors are projectively equal. Thus H₂ = 2 suffices.
- **Rank three.** If the known span fails the three-coordinate independence test, the prefix has at most eight columns by [[research/models_computation/nine_row_independence_l11447/stage_c|stage C]]. Then g ≤ 6 gives at most 216 points. Otherwise project to four coordinates, keeping at least five available for the local theorem. At the end of the prefix the last triple is independent or the previous triple is independent by the four-column theorem. If the prefix has length three, it is itself independent. Each independent triple costs at most 15² descriptions on the four coordinates and determines the full projective point by the fixed relation there. If the last triple is dependent, its last point is the unique projective successor in the plane of the preceding pair by the rank-two argument. This gives H₃ = 450. In every use of this count there are at least five available coordinates.
- **Rank r ≥ 4.** If the known rank-r space fails three-coordinate independence, the prefix has at most eight columns. The direct bound then uses g ≤ 9−r. Otherwise apply the coordinate selection again to this space. Read its consecutive prefix backwards starting at the point we want to encode. A normalized basis in reverse costs at most K_r descriptions. The first step costs a_r and the remaining pivots at ranks u = 2,…,r−1 cost a_r H_u each. The bounds at smaller ranks apply recursively since the projection is injective on the prefix span and hence preserves the rank of every subinterval. Reversal and diagonal scaling also preserve those ranks. At each nested selection at least r+1 coordinates are retained for the rank-r basis, and the counts for lower ranks use no more than the available coordinates. This recursion strictly decreases rank.

  For the same reverse description, any two possible starting points of the reversed basis differ by a diagonal automorphism constant on the connected coordinate classes just described. There are at most r−2 classes. To resolve the remaining relative scalings, record the endpoint ratios on one representative of each class using the direct bound from the already known forward pivot. This costs at most G_r^(r−2), including the lag tag. The ratios on these representatives fix the full projective point because the diagonal change then has equal entries across all classes. The short-prefix and reverse alternatives are selected by the known space's coordinate independence, hence a maximum suffices. Taking the better of this and the direct bound proves the H_r formula.

Multiplication gives N_k descriptions. Two disjoint blocks agree in their normalized basis descriptions. The diagonal change between their starting columns therefore preserves the rank-k space, at a lag no larger than T_k−k. As in [[research/models_computation/nine_row_independence_l11447/stage_d|stage D]], projecting onto each diagonal value by polynomial interpolation splits the relation locally. Each group has at least four rows by [[research/models_computation/nine_row_independence_l11447/stage_c|stage C]]. The gap formula of Section 2 then gives the claimed spacing, with positive multiples of R, since the lag is not one. The sum of exponents over successive gaps in a group of at least four is at least 3R and at most dn, giving d ≥ 7. As before, the split is local to the interval. No global split of the dependence is presumed.

## 7. Reproduction and limits

From a working directory that holds the retained programs and inputs use Python 3.10+ with assertions enabled. All code uses the standard library.

    python -B hex.py
    python -B check_hex.py
    python -B local_rank.py
    python -B thresholds.py

The first two programs provide the arithmetic certificates. The third checks the two sharpness examples, 12,544 local five-by-four cases and the exceptional-letter dimensions on 112 example spaces. These samples supplement the proof. The last prints the old and new thresholds using integer arithmetic. The included earlier notes give their own replay commands, including cycles3.py and check3.py for the nine-column input.

The local theorem makes no sampling assumption. Its finite steps use exact arithmetic. The more ambitious spacing result depends on the mathematical argument about normalized bases. Running the numerical recurrence does not formally certify that argument. None of these results excludes every dense dependence or resolves L11447.
