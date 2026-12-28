---
name: research/models_computation/nine_row_independence_l11447/stage_i
title: Eventual independence through eight rows
desc: "An eight-row independence argument at an explicit large cutoff."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# Eventual independence through eight rows

[[research/models_computation/nine_row_independence_l11447/_index|..]]

***

Proposed computer-assisted proof for part of [[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|L11447]]. This is a self-checked argument. Two programs reproduce the exceptional search. No independent mathematical review, Lean verification or priority claim.

## Result and scope

Keep the matrix and conventions of C–H. We assume a prime p > 3, q = 8/9 modulo p and R = ordₚ(q) > 2n. Up to reversal and invertible scalings, the selected rows have entries y_{t+h_i} with y_{u+1}/y_u = q^(u+x_u) from one binary tape, t from 0 to 2n−2 and selected offsets from 0 through H ≤ n−1. We do not need the strict bit condition.

Define

    B₂ = 2,  B₃ = 450,  B_k = 255^(k−1) ∏_{r=2}^{k−1} B_r   (4 ≤ k ≤ 7),
    M = B₃ + B₄ + B₅ + B₆ + B₇,
    T₈ = (8! · 9^(8M))^M.

**Claim. For n ≥ T₈ every eight selected rows are independent.** Consequently any nonzero row relation must have at least nine terms in that range. M alone has 99 digits. T₈ is a sufficient bound of no practical use for an exhaustive scan. The argument leaves the smaller sizes and larger supports open.

The search enumerates rational point configurations. It relies on the state and overlap arguments of F, the algebraic lift of G and the local four-row result of H. The new test uses a power of 17/10 instead of the squared Frobenius norm, retains the effect of different row weights and puts a common cap on simultaneous large contributions.

## 1. Reduction and cutoff

For an exact eight-term relation, H §7 supplies the needed grid with its larger state bound. Here are the details allowing the smaller M above. The cutoff exceeds H's T₇ and the local U₄ = (4! · 9^(4·1575))^(1575²). H §6 therefore excludes any four-row relation on W = 1584 successive columns. Smaller supports are covered by C on nine columns.

Each interval of length at least W has a span with only scalar invertible diagonal automorphisms. Indeed such an automorphism with multiple eigenvalues splits the space into coordinate classes. Polynomial interpolation gives the projections, so the original relation vanishes separately on each class. At least one class has at most four rows. For intervals of length at least nine, C likewise forces every class to have at least four rows. In the nonscalar case there must be two classes of size four, both of rank exactly three by C and the restricted relations. Their direct sum has rank six. This last distinction keeps the other pivot counts small.

Use the greedy basis count of F §3, recording the normalized basis on all eight coordinates. At growing rank two retain B₂ from E's five-row four-column theorem and F's plane argument. At rank three with all coordinate triples independent, apply E to the full eight rows before projecting to four coordinates as explained in G §1. This gives 450 choices. At rank r from three to six use the reverse description of the prefix when all triples are independent and its diagonal stabilizer is scalar. Otherwise it is shorter than nine columns, except for the rank-six split just described, when it is shorter than W. This test depends on the current normalized space. In the short case F's count on r determining coordinates is at most (9−r)^r or, for rank six, (W−6)^6. Both fit within B_r. Specifically, a gap g from the last pivot to the exit has at most g^r−(g−1)^r possible normalized bit-count vectors for the point immediately before the exit. Sum through g ≤ 9−r or W−r. One additional letter chooses the next column. The recurrence follows as in F. Nested suffix spans give at most M projective states on starts with at least W columns remaining.

Thus F §2 applies through time 2n−1−W. The final rounding error above D/2 is bounded by D(2M+W)/(2n−1−W) < 1/2. See state8.py for integer comparisons. A fallback is to use H §7 directly, replacing M by its M* for s = 8 and taking the maximum with U₆ and 6(M*)².

By F and G there is a projective return of length d ≤ M, a divisor D of d, and integers

    0 = a₀ < ⋯ < a₇ = A < D/2,     mℓ = D,     f ≥ 0,
    μ_i = μ₀ − f a_i/ℓ,              0 ≤ μ_i ≤ 1.

Here μ_i is the fraction of ones on the return in row i. If f is zero, ℓ = 1. Otherwise gcd(f,ℓ) = 1 and 2fA ≤ ℓ. We have reversed the grid if necessary. Set z_i = a_i/D.

As in G §§1–2,7, use a rational factor of the monic polynomial q^(fφ(m)) Φ_m(X^ℓ/q^f) reducing to zero at the finite-field grid multiplier. A complex root α = q^(f/ℓ) exp(2π i k/D) has gcd(k,m) = 1. For every conjugate of α the matrix

    [α^(a_i t) q^C_i(t)]    (0 ≤ i < 8, 0 ≤ t < d)

must be singular in the sense of row rank below eight. Here q is now rational and C_i(t) counts ones in the first t steps. Otherwise G §7, scaling each selected column by 9^d and taking the norm of one nonzero minor, gives p ≤ (8! · 9^(8d))^D ≤ T₈. This contradicts p > 2n. A different minor may work for each rational factor.

In the ordinary case all rotations k coprime to D occur by G §2. The only exception is ℓ even and m ≡ 4 modulo 8. Then all rotations coprime to m on a specified side χ(k) occur, where χ(±1) = +1 and χ(±3) = −1 modulo 8.

## 2. A stronger necessary cost for singularity

Scale the complex columns as in G §3. Row i is a carrier exp(2π i k z_i t) times a positive periodic function w_i(t) = q^(C_i(t)−μ_i t). Test against the eight negative carrier frequencies and divide each row by its weight sum. This square matrix has diagonal one. If singular, a unit right null vector with coordinate magnitudes v_i gives

    1 ≤ 2 Σ_{i<j} h_ij v_i v_j,

where h_ij is any upper bound on the arithmetic mean of the magnitudes of the two directed off-diagonal entries. This follows by taking the quadratic form against the null vector and applying the triangle inequality. No symmetry of the test matrix is assumed.

Put P = 17/10 and P' = 17/7. By Hölder,

    Σ h_ij^P ≥ min_{2≤r≤8} binom(r,2)/(r−1)^P ≥ 1/1.084.

To justify the first inequality, maximize Σ_{i<j}(u_i u_j)^a on the unit simplex for a = P'/2 > 1, with u_i = v_i². All positive coordinates at a maximum must be equal. Indeed hold the sum of two positive coordinates x ≥ y fixed, varying them as x = c+t, y = c−t. The variable part is (xy)^a + B(x^a+y^a), B the sum of the other a-th powers. For t > 0 the derivative divided by a(x−y)(xy)^(a−1) is

    −1 + B [ y^(1−a) − x^(1−a) ]/(x−y).

The quotient is the average of the strictly convex function (a−1)u^(−a) on the symmetric interval. It increases as the interval expands. Thus no unequal interior pair can be a maximum, including when B = 0. Substitution of r equal coordinates into Hölder gives the stated minimum. The last comparison is checked by tenth powers in ker.py.

Assign cost min(28, 28 · 1.084 · h_ij^P) to each unordered pair. At every singular rotation the sum is at least 28. Clipping a single term to 28 suffices by itself. This normalization sets the required mean per pair at one.

## 3. Bounding the two directed coefficients together

Write x = ‖k(z_i−z_j)‖ for distance to the nearest integer and γ = log(9/8). Take K = 0.058892 > γ/2 and ε = 0.000326. For an ordinary orbit put δ = 0. For an exceptional orbit put δ = m|z_i−z_j| ≤ 1/2. At x = 0 assign cost 28. Otherwise the bound used for h_ij is

    y = K/(2πx),    F(y) = y² coth(πy/2)/(1+y²),
    h_ij ≤ (πx/sin(πx))² · [F(y)(1 − δ²/(1+y²)) + ε].

Here is a derivation. Interpolate w_i exponentially between samples. The log slopes are −γ(1−μ_i) and γμ_i. Fold onto one frequency cycle and apply the superlevel rearrangement argument of G §3. The folded function preserves the slope inequalities since it is a sum of translates. Its normalized harmonic is bounded by F evaluated at 2γμ_i(1−μ_i)/(2πx). Constant rows have zero nonzero harmonic.

The discrete harmonic times the squared sinc is the harmonic of the linear interpolant under the same normalization. The linear interpolant dominates the exponential one. On a unit segment with bit e, the integral difference is at most γ²(e−μ_i)² times the maximum endpoint divided by 12, by the linear interpolation error bound. That endpoint is at most 9/8 times the exponential integral on the segment. Under the exponential mass the bit has mean μ_i, since the integral of the derivative over a period is zero. The total error relative to the linear mass is therefore at most

    (9/8) γ² μ_i(1−μ_i)/12 ≤ (9/8) γ²/48 < ε.

Finally d log F / d log y = 2/(1+y²) − πy/sinh(πy) ≥ 1/(1+y²), by the cubic term of sinh. Integrating from λy to y and using the concave power tangent at one gives

    F(λy) ≤ F(y) [1 − (1−λ)/(1+y²)]     for 0 ≤ λ ≤ 1.

Take λ = 4μ_i(1−μ_i) and use γ/2 ≤ K. Average the two bounds. The mean of (2μ_i−1)² and (2μ_j−1)² is at least (μ_i−μ_j)², which is at least δ² because f ≥ 1 in the exceptional case. This proves the formula.

### Rational envelope

ker.py uses 20,000 cells of width 1/40000 and 32 rows indexed by j = floor(32δ), replacing δ by j/32. The bracket uses the left endpoint because both factors of the model increase with y. The reciprocal sinc loss uses the right endpoint. Use G's π interval (3.14159,3.14160), the alternating sinc series through degree six and a 12-term positive lower Taylor sum for exp(πy)−1, where πy = K/(2x). The first cell is capped. Each row is made nonincreasing in x by taking backward maxima. The function is also nonincreasing in j.

The output E_j is in millionths of the new cost. The floating estimate in the generator only proposes an integer. A tenth-power inequality certifies each uncapped output, and replay8.py separately verifies all cells using rational arithmetic. The two-sided integral of E₀ in real units is less than 0.752.

## 4. Ordinary rotations and the algebraic degree filter

Average over units k modulo D. A gap u/N in lowest terms gives the uniform primitive distribution modulo N. As in G §4 the mean is at most 0.752 + 28·2^ν(N)/φ(N), where ν counts distinct prime factors. For each centered arc the ordinary inclusion-exclusion error is at most one per squarefree divisor. Integrate this discrepancy against the decreasing envelope. If φ(N) ≥ 240·2^ν(N) the bound is below 0.9. Otherwise N ≤ 80080 by the same first-primes argument as in G, with 240 replacing 200.

The largest upper mean found by ordinary.py is 1.028050 at order 210. A triangle of total at least three therefore needs all three edges above 0.9. As in G §5, any two edge orders must have the same lcm as all three, and the three 2-adic valuations cannot all be equal and positive. The largest upper sum after these tests is 2.897594 at (180,210,252). Averaging over all triangles contradicts a total of at least 28.

In the exceptional case, use the determinant of the first eight columns before any Fourier test. Its unique extreme exponent terms are nonzero by strict rearrangement. The degree after dividing by the lowest power is strictly less than 16A, since the difference of the two assignments is bounded by (7+5+3+1)A with strictness from the distinct inner offsets. The degree of α over the rationals is at least φ(m)ℓ/2. Indeed α generates a primitive m-th root via α^ℓ/q^f, and even over the enlarged cyclotomic field the radical has degree ℓ/2 by G §2. Since 16A ≤ 8ℓ/f, a vanishing determinant requires φ(m) < 16/f. For m = 4 times an odd number this leaves only 4,12,20,28,36. The odd factor must have totient below eight, hence can only be 1,3,5,7,9 by the prime-power formula.

## 5. Exceptional rotation search

All points lie in an interval of width 1/(2m). For each case use one distribution for the entire configuration. We may average over a multiple of D including all auxiliary moduli, then reduce modulo D. The chosen k must be coprime to m and have the prescribed character. A component chooses k uniformly in a congruence class a modulo b, excluding multiples of the listed integers. Weights are relative and normalized within each row of the table. For b = 8 take a = 1 on the positive side and a = 3 on the negative side.

| m | side | b | components in order | weights |
|---|---|---:|---|---|
| 4 | both | 8 | exclude (5,11,13,17), (9,11,19,23), (9,13,17,29), (9,7,19,31) respectively | 2,2,1,1 |
| 12 | + | 24 | a = 1,7 | 9,11 |
| 12 | − | 24 | a = 5,11 | 1,1 |
| 20 | both | 8 | exclude 5 | 1 |
| 28 | both | 8 | exclude 7 | 1 |
| 36 | + | 24 | a = 1,7 | 1,3 |
| 36 | − | 24 | a = 5,11 | 1,1 |

These weights are choices found by exploration. In particular exclusion of multiples of 9 still permits multiples of 3 that are not multiples of 9.

### Marginals and tails

For a reduced distance u/N let g = gcd(N,b). The phase numerator ku modulo N is uniform on au modulo g before exclusions. An exclusion p is inactive if gcd(p,N) = 1. If p divides N the corresponding multiples are removed. The only other active case is p = 9 with 3 ∥ N. Give multiples of 3 weight 2/3, all other residues weight one. These rules follow by counting lifts, with independent restrictions since the exclusion moduli within one component are pairwise coprime and coprime to b.

If the active list is B, the normalized centered-arc error is at most

    (g/N) ∏_{p in B} 2p/(p−1).

Expand the exclusions by inclusion-exclusion. Each term restricts to one progression with a coefficient of magnitude at most one. In the partial case the subtracted coefficient is 1/3 on multiples of 3. The retained fraction is ∏(1−1/p).

Use τ = 0.759 and L = 4000 when m = 12, and τ = 0.810 and L = 500 otherwise. If every component satisfies N > Lg ∏ 2p/(p−1), its mean single cost is below τ by 0.752 + 28/L. Taking the full lists and g ≤ b bounds all required orders by 120000. In the tail use tτ for a gap of multiplicity t. Within range, group numerators by residue modulo g and use monotonicity in j to find every gap with upper cost above τ. Use upward rounding in millionths on component and mixture means.

### Why small configurations suffice

For a subset A use the score

    S(A) = average_k min(28, Σ_{i<j in A} E_{j(i,j)}(‖k(z_i−z_j)‖)),

where the envelope is expressed in real units and its row index is floor(32m|z_i−z_j|). If all conjugates are singular, the full score is 28. For a uniform r-subset of k points the expected uncapped sum at each rotation is the original sum times binom(r,2)/binom(k,2). Since a subset sum is no larger than the whole sum, capping preserves that lower bound relative to the capped whole. Repeated deletion gives a nested chain with S(A_r) ≥ binom(r,2) at every size r. This uses the original distribution throughout.

To upper-bound the score we may cap each group of t equal gaps at 28 separately and add its expected cost. For m = 12, if the lcm of 24 and all point denominators is at most 120000, the programs additionally sum the fully capped expression over that period. Simultaneous peaks of distinct gaps matter in this case. The score increase upon adding a point is bounded by the sum of the new individual pair costs.

Begin with all gaps of upper mean at least one. From a surviving set of k−1 points with upper score V, require a new sum at least binom(k,2)−V. At each level the programs verify that this exceeds (k−1)τ. Thus one new gap has upper mean at least (binom(k,2)−V)/(k−1) > τ. Enumerate each such gap from each old point in both directions, test width and distinctness, then the new edge sum and finally the grouped or joint bound. Translation and reflection preserve all costs. The deletion proof concerns true scores. The rounded quantities are used only as upper bounds.

## 6. Certificate outcomes

Counts up to translation and reflection are shown below. Dashes mean an earlier size was already empty.

| m | side | gaps above τ | pairs | triples | four | five | six |
|---:|:---:|---:|---:|---:|---:|---:|---:|
| 4 | + | 430 | 56 | 111 | 79 | 15 | 0 |
| 4 | − | 432 | 53 | 66 | 16 | 0 | — |
| 12 | + | 532 | 44 | 489 | 131 | 0 | — |
| 12 | − | 520 | 32 | 179 | 0 | — | — |
| 20 | + | 122 | 15 | 45 | 80 | 14 | 0 |
| 20 | − | 96 | 5 | 2 | 0 | — | — |
| 28 | + | 63 | 9 | 2 | 0 | — | — |
| 28 | − | 55 | 0 | — | — | — | — |
| 36 | + | 86 | 6 | 3 | 0 | — | — |
| 36 | − | 62 | 2 | 0 | — | — | — |

The smallest extension margin is 0.007809 in the positive m = 12 case on extending triples to four points. For example, the largest retained triple upper bound there is 3.715191, and 6 − 3.715191 − 3·0.759 = 0.007809. This is a margin in the finite enumeration, not an estimate of matrix conditioning.

No chain reaches six, so none can reach eight. Together with §4 this contradicts singularity on every conjugate. Section 1 then excludes the original exact eight-term relation. Smaller supports are covered by H.

## 7. Replay and limitations

Use Python 3.10 or later with assertions on, a GNU C++17 compiler supporting 128-bit integers, and NumPy for the second verifier. Run from a working directory that holds the retained programs and inputs.

    python -B state8.py
    python -B ker.py
    python -B ordinary.py
    g++ -std=c++17 -O3 eight.cpp -o eight
    ./eight
    python -B replay8.py

The generated table costs.txt is rebuilt by ker.py. The retained evidence includes the logs and the earlier C–H package contents. The C++ program was also run with undefined-behavior checks and standard library assertions. Its output matched the optimized build. The Python verifier tests the same mathematical bounds with separate arithmetic, including divisor sums in place of direct filtering and integer-coordinate extensions in place of pairwise rational additions. It retains both reflections and reconciles counts using the fixed points of reflection. It checks the common kernel table by exact rational inequalities. The two programs share the underlying argument and earlier hypotheses. These tests cannot rule out a mathematical error in them.

At nine rows the same power estimate requires a mean below 28/36. Even the ordinary triangle bound in §4 is too large for that step. Nothing in this certificate establishes the nine-row result or proves L11447 in full.
